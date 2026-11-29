#!/usr/bin/env python3
"""Offline, deterministic verification of targets/stomoniakov1921/ and targets/voikov1921b/:
  1. Verifies byte-for-byte reproducibility of all 5 mechanical decryption files from the published keys and ciphertexts.
  2. Loads the frozen, SHA-256-pinned Russian Wikipedia extract corpus (ru_wiki_corpus.txt.gz, CC BY-SA 4.0; zero 1921
     telegram plaintexts and zero boilerplate), splits it into non-overlapping Stage-2 Solver (first 60%, 90,516 Latin
     chars) and Evaluation (remaining 40%, 56,647 Latin chars) halves, and asserts:
     (a) Exact 4-gram evaluation scores and 2,000-random-key z-scores across all 5 messages, plus a 200-random-key
         joint gap-optimized (max over g=0..200, >=80 intact windows) control on voikov1921b (z = 12.0).
     (b) With --full-shuf, compiles BOTH soviet_col_solver.c and soviet_shuf_ctrl.c, asserts that the Stage-2
         Wikipedia-only solver independently recovers the exact posted permutations of m0505, m0516, and m0616
         at their geometries, reports m0426's competing Stage-2 solver alignment (??yvopaltru??, LLR5=+0.8351,
         LP4=-3.9287, z=6.23) alongside the tentative posted 4+5 block alignment (yvpo??altru??, LLR5=+0.8576,
         LP4=-3.2293, z=4.7), and verifies the 100-shuffled-ciphertext full-SA+polish z-scores.
"""
import argparse
import gzip
import hashlib
import json
import math
import random
import re
import subprocess
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
VOIKB = HERE.parent / "voikov1921b"
VOIKA = HERE.parent / "voikov1921"

EXPECTED_WIKI_SHA256 = "6eb50ffca5338956769716719f87ed0cdd0297298ee50953a905aa0dab162c9d"

BASE_TR = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "e",
    "ж": "j", "з": "z", "и": "i", "й": "i", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "ч": "ch", "ш": "sh", "ъ": "q", "ь": "q", "ы": "y", "э": "e",
    "ю": "iu", "я": "ia",
}


def load_frozen_wikipedia() -> str:
    gz_path = HERE / "ru_wiki_corpus.txt.gz"
    txt = gzip.open(gz_path, "rt", encoding="utf-8").read()
    sha = hashlib.sha256(txt.encode("utf-8")).hexdigest()
    assert sha == EXPECTED_WIKI_SHA256, f"SHA-256 mismatch on ru_wiki_corpus.txt.gz: {sha}"
    return txt


def translit_1921(txt: str, seed: int, with_punct: bool = True) -> str:
    rng = random.Random(seed)
    out = []
    for ch in txt.lower():
        if ch in BASE_TR:
            out.append(BASE_TR[ch])
        elif ch == "х":
            out.append("ch" if rng.random() < 0.70 else "kh")
        elif ch == "ц":
            out.append("z" if rng.random() < 0.85 else "c")
        elif ch == "щ":
            out.append("sch" if rng.random() < 0.75 else "sz")
        elif with_punct and ch == ",":
            if rng.random() < 0.40:
                out.append("zpt")
        elif with_punct and ch == ".":
            r = rng.random()
            if r < 0.25:
                out.append("stop")
            elif r < 0.45:
                out.append("tchk")
        elif with_punct and ch == ":":
            if rng.random() < 0.60:
                out.append("dvoetochie")
    return "".join(out)


def build_kn_probs(tr_str: str, max_order: int):
    arr = np.frombuffer(tr_str.encode("ascii"), dtype=np.uint8) - 97
    arr = arr[(arr >= 0) & (arr < 26)]
    A = 26
    c1 = np.bincount(arr, minlength=A).astype(np.float64)
    p1 = (c1 + 1.0) / (c1.sum() + A)
    probs = {1: p1}
    p_prev = p1
    for order in range(2, max_order + 1):
        K = A**order
        K_ctx = A ** (order - 1)
        idx = arr[: len(arr) - order + 1].astype(np.int64)
        for s in range(1, order):
            idx = idx * A + arr[s : len(arr) - order + 1 + s]
        counts = np.bincount(idx, minlength=K).reshape(K_ctx, A).astype(np.float64)
        totals = counts.sum(axis=1, keepdims=True)
        D = 0.75
        disc = np.maximum(counts - D, 0.0)
        n_pos = (counts > 0).sum(axis=1, keepdims=True).astype(np.float64)
        backoff = p_prev[None, :] if order == 2 else p_prev[np.arange(K_ctx) % (A ** (order - 2)), :]
        p_cur = np.where(totals > 0, (disc + D * n_pos * backoff) / np.maximum(totals, 1.0), backoff)
        probs[order] = p_cur
        p_prev = p_cur
    return arr, probs


def dec_col(s: str, order: list[int]) -> str:
    n = len(s)
    w = len(order)
    h, r = divmod(n, w)
    lens = [h + (1 if c < r else 0) for c in range(w)]
    cols = [""] * w
    pos = 0
    for k in order:
        cols[k] = s[pos : pos + lens[k]]
        pos += lens[k]
    return "".join(cols[c][row] for row in range(h + (1 if r > 0 else 0)) for c in range(w) if row < len(cols[c]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--full-shuf", action="store_true", help="Compile both C solvers and assert blind rerun + 100-shuffle controls")
    args = ap.parse_args()

    # 1. Byte-for-byte check of decryption_*.txt (including decryption_m0616_raw490.txt)
    import decrypt_stomoniakov as ds
    for fn, expected in ds.decode_all().items():
        actual = (HERE / fn).read_text(encoding="utf-8")
        assert actual == expected, f"Mismatch in {fn}"
    print("[OK] All 5 stomoniakov1921 decryption files (incl. decryption_m0616_raw490.txt) match decrypt_stomoniakov.py byte for byte.")

    if (VOIKB / "decrypt_voikov1921b.py").exists():
        subprocess.run([sys.executable if "sys" in globals() else "python3", str(VOIKB / "decrypt_voikov1921b.py"), "--check"], check=True)
        print("[OK] voikov1921b decryption.txt matches decrypt_voikov1921b.py byte for byte.")

    # 2. Frozen Wikipedia 40% evaluation split vs 2,000 random keys + joint gap-optimized control
    pure_wiki = load_frozen_wikipedia()
    split_pt = int(len(pure_wiki) * 0.6)
    wiki_solver, wiki_eval = pure_wiki[:split_pt], pure_wiki[split_pt:]
    arr_e, probs_e = build_kn_probs(translit_1921(wiki_eval, 2026, False), 4)
    assert len(arr_e) == 56647, f"Unexpected eval char count: {len(arr_e)}"
    lp4 = np.log(np.maximum(probs_e[4], 1e-12)).ravel()

    def score_lp4(txt: str, min_win: int = 20):
        xs = [ord(c) - 97 if "a" <= c <= "z" else -1 for c in txt]
        tot, cnt = 0.0, 0
        for i in range(len(xs) - 3):
            w = xs[i : i + 4]
            if all(v >= 0 for v in w):
                tot += float(lp4[((w[0] * 26 + w[1]) * 26 + w[2]) * 26 + w[3]])
                cnt += 1
        if cnt < min_win:
            return -99.0, cnt
        return tot / cnt, cnt

    s0505 = re.sub(r"\s+", "", (HERE / "m0505.txt").read_text()).lower()
    k0505 = json.loads((HERE / "m0505.key.json").read_text())
    s0516 = re.sub(r"\s+", "", (HERE / "m0516.txt").read_text()).lower()
    k0516 = json.loads((HERE / "m0516.key.json").read_text())
    raw0616 = (HERE / "m0616.txt").read_text()
    k0616 = json.loads((HERE / "m0616.key.json").read_text())
    s0616_mask = re.sub(r"\s+", "", raw0616.replace("LOZQKA", "?????", 1)).lower() + "?" * k0616["tail_lost"]
    s0616_lz = re.sub(r"\s+", "", raw0616.replace("LOZQKA", "LZQKA", 1)).lower() + "?" * k0616["tail_lost"]
    s0426 = "?" * 96 + re.sub(r"\s+", "", (HERE / "m0426.txt").read_text()).lower()
    k0426 = json.loads((HERE / "m0426.key.json").read_text())["order_in_13col_model"]

    cases = [
        ("m0505 (W=23, N=208)", s0505, k0505, None, (-3.1373, 205, 16.0)),
        ("m0516 (W=19, N=157)", s0516, k0516, None, (-3.4021, 154, 10.2)),
        ("m0616 (W=20, LOZQKA masked)", s0616_mask, k0616["order"], None, (-2.6149, 311, 18.5)),
        ("m0616 (W=20, LOZQKA->LZQKA)", s0616_lz, k0616["order"], None, (-2.6149, 331, 19.2)),
        ("m0426 (9 surviving cols)", s0426, k0426, 4, (-3.2293, 76, 4.7)),
    ]

    if (VOIKB / "msgB1.txt").exists() and (VOIKA / "keyA3.json").exists():
        b1 = re.sub(r"\s+", "", (VOIKB / "msgB1.txt").read_text()).lower()
        b2 = re.sub(r"\s+", "", (VOIKB / "msgB2.txt").read_text()).lower()
        ka3 = json.loads((VOIKA / "keyA3.json").read_text())
        cases.append(("voikov1921b (keyA3, fixed gap=130)", b1 + "?" * 130 + b2, ka3, None, (-2.8623, 161, 8.4)))

        best_0_120 = max((score_lp4(dec_col(b1 + "?" * g + b2, ka3), min_win=80)[0], g) for g in range(121))
        best_0_200 = max((score_lp4(dec_col(b1 + "?" * g + b2, ka3), min_win=80)[0], g) for g in range(201))
        assert round(best_0_120[0], 4) == -4.6615 and best_0_120[1] == 116
        assert round(best_0_200[0], 4) == -2.8623 and best_0_200[1] == 130
        joint_rand = []
        for idx in range(200):
            p = ka3[:]
            random.Random(idx).shuffle(p)
            joint_rand.append(max(score_lp4(dec_col(b1 + "?" * g + b2, p), min_win=80)[0] for g in range(201)))
        mu_j, sd_j, mx_j = float(np.mean(joint_rand)), float(np.std(joint_rand)), float(np.max(joint_rand))
        z_j = round((best_0_200[0] - mu_j) / sd_j, 1)
        assert z_j == 12.0, f"Expected joint z=12.0, got {z_j}"
        print(f"  voikov1921b gap scan 0..120 best    : LP4={best_0_120[0]:.4f} at gap={best_0_120[1]} | 0..200 best: LP4={best_0_200[0]:.4f} at gap={best_0_200[1]}")
        print(f"  voikov1921b joint max_g 0..200 ctrl : mean={mu_j:.4f} max={mx_j:.4f} z={z_j:.1f} (200 random keys, >=80 windows)")

    for label, ct_s, order, fixed_prefix_cols, (exp_lp4, exp_win, exp_z) in cases:
        real_sc, nw = score_lp4(dec_col(ct_s, order))
        r_scores = []
        for idx in range(2000):
            if fixed_prefix_cols:
                act = order[fixed_prefix_cols:]
                random.Random(idx).shuffle(act)
                p = order[:fixed_prefix_cols] + act
            else:
                p = order[:]
                random.Random(idx).shuffle(p)
            r_scores.append(score_lp4(dec_col(ct_s, p))[0])
        mu, sd, mx = float(np.mean(r_scores)), float(np.std(r_scores)), float(np.max(r_scores))
        z = round((real_sc - mu) / sd, 1)
        assert round(real_sc, 4) == exp_lp4 and nw == exp_win and z == exp_z, (
            f"Mismatch on {label}: got {(round(real_sc,4), nw, z)}, expected {(exp_lp4, exp_win, exp_z)}"
        )
        print(f"  {label:35s}: LP4={real_sc:.4f} ({nw:3d} win) | 2000 rand mean={mu:.4f} max={mx:.4f} z={z:.1f}")

    if args.full_shuf:
        with tempfile.TemporaryDirectory(prefix="soviet1921_") as td:
            work = Path(td)
            arr_s, probs_s = build_kn_probs(translit_1921(wiki_solver, 1921, True), 5)
            assert len(arr_s) == 90516, f"Unexpected solver char count: {len(arr_s)}"
            shuf = arr_s.copy()
            np.random.default_rng(42).shuffle(shuf)
            llr_tables = {}
            llr_p = work / "pure_wiki_llr.bin"
            with open(llr_p, "wb") as f:
                for order in range(1, 6):
                    lp = np.log(np.maximum(probs_s[order], 1e-12)).astype(np.float32).ravel()
                    lim = min(200000, len(shuf))
                    s_idx = shuf[: lim - order + 1].astype(np.int64)
                    for s in range(1, order):
                        s_idx = s_idx * 26 + shuf[s : lim - order + 1 + s]
                    tbl = (lp - float(lp[s_idx].mean())).astype(np.float32)
                    llr_tables[order] = tbl
                    f.write(tbl.tobytes())

            def eval_llr5(ct_s: str, order: list[int]) -> float:
                pt = dec_col(ct_s, order)
                tot, known, clen, ctx = 0.0, 0, 0, 0
                for ch in pt:
                    if not ("a" <= ch <= "z"):
                        clen, ctx = 0, 0
                    else:
                        v = ord(ch) - 97
                        clen = min(clen + 1, 5)
                        ctx = v if clen == 1 else (ctx % (26 ** (clen - 1))) * 26 + v
                        tot += float(llr_tables[clen][ctx])
                        known += 1
                return tot / known

            solver_bin = work / "soviet_col_solver"
            shuf_bin = work / "soviet_shuf_ctrl"
            subprocess.run(["cc", "-O3", "-pthread", str(HERE / "soviet_col_solver.c"), "-lm", "-o", str(solver_bin)], check=True)
            subprocess.run(["cc", "-O3", "-pthread", str(HERE / "soviet_shuf_ctrl.c"), "-lm", "-o", str(shuf_bin)], check=True)

            m0616_mask_f = work / "m0616_mask.txt"
            m0616_mask_f.write_text(raw0616.replace("LOZQKA", "?????", 1), encoding="utf-8")
            m0616_lz_f = work / "m0616_lz.txt"
            m0616_lz_f.write_text(raw0616.replace("LOZQKA", "LZQKA", 1), encoding="utf-8")

            for tag, fp, w, pre, tail, exp_order, exp_z in [
                ("m0505", HERE / "m0505.txt", 23, 0, 0, k0505, 16.01),
                ("m0516", HERE / "m0516.txt", 19, 0, 0, k0516, 9.49),
                ("m0616_mask", m0616_mask_f, 20, 0, 34, k0616["order"], 35.98),
                ("m0616_lzqka", m0616_lz_f, 20, 0, 34, k0616["order"], 42.27),
                ("m0426", HERE / "m0426.txt", 13, 96, 0, None, 6.23),
            ]:
                out_s = subprocess.run(
                    [str(solver_bin), str(llr_p), str(fp), str(w), str(w), str(pre), str(pre), "1", str(tail), str(tail), "1", "1", "100000", "10", "8"],
                    capture_output=True, text=True, check=True,
                ).stdout
                rec_order = json.loads([ln for ln in out_s.splitlines() if ln.startswith("ORDER:")][0].split("ORDER:", 1)[1].strip())
                if exp_order is not None:
                    assert rec_order == exp_order, f"{tag}: solver recovered {rec_order} != posted {exp_order}"
                out_c = subprocess.run([str(shuf_bin), str(llr_p), str(fp), str(w), str(pre), str(tail), "100"], capture_output=True, text=True, check=True).stdout.strip()
                z_val = float(re.search(r"z=([0-9.]+)", out_c).group(1))
                assert round(z_val, 2) == exp_z, f"{tag}: shuffle z={z_val} != expected {exp_z}"
                if tag == "m0426":
                    doc_stage2_order = [1, 0, 11, 12, 6, 7, 10, 5, 4, 8, 3, 9, 2]
                    assert dec_col(s0426, rec_order) == dec_col(s0426, doc_stage2_order), f"m0426 Stage-2 grid mismatch: {rec_order}"
                    assert dec_col(s0426, rec_order)[:13] == "??yvopaltru??" and dec_col(s0426, k0426)[:13] == "yvpo??altru??"
                    posted_llr = round(eval_llr5(s0426, k0426), 4)
                    solver_llr = round(eval_llr5(s0426, rec_order), 4)
                    solver_lp4, solver_nw = score_lp4(dec_col(s0426, rec_order), min_win=20)
                    assert posted_llr == 0.8576 and solver_llr == 0.8351
                    assert round(solver_lp4, 4) == -3.9287 and solver_nw == 149
                    print(
                        f"  [{tag}] {out_c} (competing Stage-2 abutted order={rec_order} LLR5={solver_llr:+.4f} LP4={solver_lp4:.4f}/{solver_nw}w; "
                        f"tentative posted m0426.key.json LLR5={posted_llr:+.4f} LP4=-3.2293/76w)"
                    )
                else:
                    print(f"  [{tag}] exact permutation recovered; {out_c}")


if __name__ == "__main__":
    import sys
    main()
