#!/usr/bin/env python3
"""Standalone zero-leakage replay verifier for Catalogue #6339 (swet1921no659, Order 052, w=24).

Requires only Python 3 standard library + numpy, plus the strictly external frozen assets
in cyphersolver_repo:
  - targets/swet1921/{decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz, pool.tsv, catalogue.tsv}
  - targets/swet1921_latin/{key.tsv, extended_key.tsv, orders.tsv}
  - lang/cache/de-modern.o4.ns.npy

Exits with status 0 iff:
  1. Order 052 is confirmed absent from targets/swet1921/pool.tsv, targets/swet1921/catalogue.tsv,
     and targets/swet1921_latin/orders.tsv.
  2. Indicators decode cleanly to a = b = 052, c = e = 634 (317 dinomes; 1 fill zero in 25290).
  3. Bilingual mid-message decode matches decryption.txt byte-for-byte:
     - pairs 1..245 (0-based 0..244) via frozen targets/swet1921/key.tsv (ending in "понемецки")
     - pairs 246..317 (0-based 245..316) via frozen targets/swet1921_latin/key.tsv
       (and identical output via extended_key.tsv).
  4. External Russian DVP 4-gram + contact scores and German 4-gram tail score match verified values.
"""
import gzip
import os
import re
import sys
from pathlib import Path
import numpy as np

ABC_RU = "абвгдежзиклмнопрстуфхцчшщыьэюя"
ORDER_052 = [1, 9, 15, 19, 22, 21, 3, 0, 13, 16, 4, 10, 20, 5, 11, 14, 23, 17, 6, 2, 18, 12, 7, 8]
RU_PAIRS = 245  # 1-based pairs 1..245 Russian; 246..317 German
COUNTERS = {"00025", "00050", "00075", "00100", "00125"}


def find_repo_dir() -> Path:
    here = Path(__file__).resolve().parent
    cands = [
        here.parent.parent,
        here.parent,
        Path(r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo"),
    ]
    if len(sys.argv) > 1:
        arg = Path(sys.argv[1]).resolve()
        cands.insert(0, arg)
        cands.insert(1, arg.parent.parent)
    for c in cands:
        if (
            (c / "targets" / "swet1921" / "dvp.u32.gz").is_file()
            and (c / "targets" / "swet1921_latin" / "key.tsv").is_file()
            and (c / "lang" / "cache" / "de-modern.o4.ns.npy").is_file()
        ):
            return c
    raise FileNotFoundError(
        "Could not locate cyphersolver_repo (need targets/swet1921, targets/swet1921_latin, "
        "and lang/cache/de-modern.o4.ns.npy); pass its path as argv[1]."
    )


def load_key_tsv(path: Path) -> dict[str, str]:
    tbl = {}
    for ln in path.read_text(encoding="utf-8").splitlines()[1:]:
        p = ln.split("\t")
        if len(p) >= 2 and len(p[0].strip()) == 2 and p[0].strip().isdigit():
            tbl[p[0].strip()] = p[1].strip()
    return tbl


def build_dvp_tensor(swet_dir: Path, key_map: dict[str, str], pair_counts: dict[str, int], bi_counts: np.ndarray):
    raw_lm = np.frombuffer(gzip.decompress((swet_dir / "dvp.u32.gz").read_bytes()), dtype="<u4")
    h, start = raw_lm[:30].astype(float), 30
    prob = [None, (h + 50 / 30) / (h.sum() + 50)]
    for j, weight in ((2, 50), (3, 25), (4, 12)):
        old = h
        h = raw_lm[start : start + 30**j].astype(float)
        prob.append((h + weight * np.tile(prob[-1], 30)) / np.repeat(old + weight, 30))
        start += len(h)

    counts = np.array([pair_counts.get(f"{i:02d}", 0) + 1.0 for i in range(100)], dtype=float)
    hh = counts.reshape(10, 10)
    digits = (hh.sum(0) + hh.sum(1)) / (2 * counts.sum())
    p = counts / counts.sum()
    base_s = np.log(p / np.outer(digits, digits).ravel())
    for i in range(100):
        if key_map.get(f"{i:02d}", "?") == "?":
            base_s[i] = min(base_s[i], -2.5)
    contact = np.log((bi_counts + 28 * p) / (bi_counts.sum(1, keepdims=True) + 28) / p)
    pair_tb = np.zeros((101, 101))
    pair_tb[:100, :100] = base_s + 0.66 * contact
    pair_tb[100, :100] = base_s

    def fold(v):
        if not v or v in ("?", ".", '"'):
            return ""
        return "".join(
            {"ё": "е", "й": "и", "ъ": "ь"}.get(ch, ch)
            for ch in v.lower()
            if {"ё": "е", "й": "и", "ъ": "ь"}.get(ch, ch) in ABC_RU
        )

    letters = [fold(key_map.get(f"{i:02d}", "")) for i in range(100)] + [""]
    contexts = [(x + y if y else "")[-3:] for x in letters for y in letters]
    prefixes = np.array(
        [sum(ABC_RU.index(ch) * 30**i for i, ch in enumerate(reversed(s))) for s in contexts],
        dtype=np.int64,
    )
    sizes = np.array(list(map(len, contexts)), dtype=np.int64)
    gain = np.zeros((101, 101, 101), dtype=float)
    for i, text in enumerate(letters[:100]):
        a2, size, value = prefixes.copy(), sizes.copy(), np.zeros(len(contexts))
        for ch in text:
            a2 = a2 * 30 + ABC_RU.index(ch)
            for j in range(4):
                mask = size == j
                value[mask] += np.log(prob[j + 1][a2[mask]])
            a2, size = a2 % 27000, np.minimum(size + 1, 3)
        gain[:, :, i] = np.clip(value - value[-1], -4.0, 3.5).reshape(101, 101)
    return (0.72 * pair_tb[None, :, :] + 0.97 * gain).astype(np.float32)


def score_ru_pairs(pairs: list[str], tb: np.ndarray) -> float:
    a_prev, b_prev, tot = 100, 100, 0.0
    for pr in pairs:
        if not pr.isdigit():
            a_prev, b_prev = 100, 100
            continue
        sg = int(pr)
        tot += float(tb[a_prev, b_prev, sg])
        a_prev, b_prev = b_prev, sg
    return tot / len(pairs)


def score_de_pairs(pairs: list[str], tbl: dict[str, str], lp: np.ndarray) -> float:
    tot, n_win = 0.0, 0
    c0 = c1 = c2 = -1
    run = 0
    for pr in pairs:
        if not pr.isdigit():
            run = 0
            continue
        v = tbl.get(pr, "?")
        if not v.isalpha():
            run = 0
            continue
        for ch in v.lower():
            ci = ord(ch) - 97
            if run >= 3:
                tot += float(lp[((c0 * 26 + c1) * 26 + c2) * 26 + ci])
                n_win += 1
            c0, c1, c2 = c1, c2, ci
            run += 1
    assert n_win > 0, "No 4-gram windows scored on German tail"
    return tot / n_win


def main():
    here = Path(__file__).resolve().parent
    repo = find_repo_dir()
    swet_ru = repo / "targets" / "swet1921"
    swet_la = repo / "targets" / "swet1921_latin"

    # 1. Assert Order 052 is absent from pool.tsv, catalogue.tsv, and orders.tsv
    pool_codes = {
        ln.split("\t")[0].strip()
        for ln in (swet_ru / "pool.tsv").read_text(encoding="utf-8").splitlines()[1:]
        if ln.strip()
    }
    assert "052" not in pool_codes, "Order 052 unexpectedly found in targets/swet1921/pool.tsv"

    cat_path = swet_ru / "catalogue.tsv"
    if cat_path.is_file():
        cat_txt = cat_path.read_text(encoding="utf-8")
        assert not re.search(r"(^|\t)052(\t|$)", cat_txt, re.M), "Order 052 found in swet1921/catalogue.tsv"

    ord_path = swet_la / "orders.tsv"
    if ord_path.is_file():
        la_codes = {
            ln.split("\t")[0].strip()
            for ln in ord_path.read_text(encoding="utf-8").splitlines()[1:]
            if ln.strip()
        }
        assert "052" not in la_codes, "Order 052 unexpectedly found in targets/swet1921_latin/orders.tsv"

    # 2. Load frozen external tables & language models
    dec = {
        t: str(r)
        for r, ln in enumerate((swet_ru / "decimal.txt").read_text(encoding="utf-8").splitlines())
        for t in ln.strip().split()
    }
    key_ru, pair_counts = {}, {}
    for line in (swet_ru / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        p = line.split("\t")
        if len(p) >= 2 and len(p[0]) == 2 and p[0].isdigit():
            key_ru[p[0]] = p[1]
            if len(p) >= 3 and p[2].isdigit():
                pair_counts[p[0]] = int(p[2])
    bi_counts = np.zeros((100, 100), dtype=float)
    for line in (swet_ru / "contacts.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        p = line.split("\t")
        if len(p) >= 3 and p[0].isdigit() and p[1].isdigit():
            bi_counts[int(p[0]), int(p[1])] = float(p[2])
    if sum(pair_counts.values()) == 0:
        row_s = bi_counts.sum(1)
        for i in range(100):
            pair_counts[f"{i:02d}"] = int(row_s[i])

    key_de80 = load_key_tsv(swet_la / "key.tsv")
    key_de90 = load_key_tsv(swet_la / "extended_key.tsv")
    lp_de = np.load(repo / "lang" / "cache" / "de-modern.o4.ns.npy").astype(np.float64)

    # 3. Parse scan-direct transcription & verify indicators
    tr = (here / "transcription.txt").read_text(encoding="utf-8")
    sec = tr.split("Verbatim Scan-Direct Ciphertext (CAW-WBH I.301.8.660/2 p. 15):")[1]
    toks = [
        t.rstrip(".-")
        for ln in sec.splitlines()
        if re.match(r"^L\d+:", ln)
        for t in ln.split(":", 1)[1].strip().split()
    ]
    assert len(toks) == 137, f"Expected 137 typed tokens (132 clean + 5 counters), got {len(toks)}"
    clean = [g for g in toks if g not in COUNTERS]
    assert len(clean) == 132 and clean[0] == "42168"

    bg = clean[1:]
    early = "".join(g[2] for g in bg[:10])
    late = "".join(bg[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, c, e, b = lbl(early[:5]), lbl(early[5:]), lbl(late[:5]), lbl(late[5:])
    assert a == b == "052" and c == e == "634", f"Indicator mismatch: a={a}, b={b}, c={c}, e={e}"

    raw_digits = "".join(
        (g[:2] + g[3:]) if i < 10 else g
        for i, g in enumerate(bg)
        if i not in (len(bg) - 3, len(bg) - 2)
    )
    assert len(raw_digits) == 635 and raw_digits.endswith("0")
    payload = raw_digits[:634]

    # 4. Undo 24-column Order 052 transposition and perform bilingual decode
    w = 24
    base, rem = divmod(len(payload), w)
    cols = [""] * w
    pos = 0
    for col in ORDER_052:
        L = base + (1 if col < rem else 0)
        cols[col] = payload[pos : pos + L]
        pos += L
    s = "".join(cols[c][r] for r in range(base + 1) for c in range(w) if r < len(cols[c]))
    pairs = [s[i : i + 2] for i in range(0, 634, 2)]
    assert len(pairs) == 317

    ru_pairs = pairs[:RU_PAIRS]
    de_pairs = pairs[RU_PAIRS:]
    pt_ru = "".join(key_ru.get(p, f"[{p}]") for p in ru_pairs)
    pt_de80 = "".join(key_de80.get(p, f"[{p}]") for p in de_pairs)
    pt_de90 = "".join(key_de90.get(p, f"[{p}]") for p in de_pairs)
    assert pt_de80 == pt_de90, "German tail differs between key.tsv and extended_key.tsv"
    assert pt_ru.endswith("мировпонемецки"), "Russian body does not end with explicit cue 'мировпонемецки'"
    assert pt_de80.startswith("anlosowski.internationaler") and pt_de80.endswith("delegationsenden.rusch.")

    expected_dec = (
        "[RU pairs 1-245 via targets/swet1921/key.tsv]\n"
        f"{pt_ru}\n\n"
        "[DE pairs 246-317 via targets/swet1921_latin/key.tsv]\n"
        f"{pt_de80}\n"
    )
    dec_file = (here / "decryption.txt").read_text(encoding="utf-8")
    assert dec_file == expected_dec, "decryption.txt does not match mechanical bilingual decode"

    unm_ru = sum(1 for p in ru_pairs if key_ru.get(p, "?") == "?")
    unm_de = sum(1 for p in de_pairs if key_de80.get(p, "?") == "?")
    assert unm_ru == 3 and unm_de == 1

    # 5. External scores (Russian DVP + German 4-gram)
    tb = build_dvp_tensor(swet_ru, key_ru, pair_counts, bi_counts)
    sc_full_ru = score_ru_pairs(pairs, tb)
    sc_ru_body = score_ru_pairs(ru_pairs, tb)
    sc_tail_as_ru = score_ru_pairs(de_pairs, tb)
    sc_de_tail = score_de_pairs(de_pairs, key_de80, lp_de)

    assert abs(sc_full_ru - 0.468334) < 1e-4, f"Full RU DVP drift: {sc_full_ru}"
    assert abs(sc_ru_body - 1.329563) < 1e-4, f"RU body DVP drift: {sc_ru_body}"
    assert abs(sc_de_tail - (-2.540328)) < 1e-4, f"DE tail 4-gram drift: {sc_de_tail}"

    print("REPLAY VERIFICATION PASSED (Catalogue #6339 · SWET Nr 659 · Bilingual RU->DE · Order 052 · w=24)")
    print("  Novelty   : Order 052 confirmed absent from pool.tsv, catalogue.tsv, and swet1921_latin/orders.tsv")
    print(f"  Indicators: early={early} (a={a}, c={c}) | late={late} (e={e}, b={b}) | fill=1")
    print(f"  Switch    : pairs 1..245 RU (unmapped={unm_ru}) -> pairs 246..317 DE (unmapped={unm_de}, 80=90 cells)")
    print(f"  RU DVP    : full={sc_full_ru:+.6f} | RU body (1..245)={sc_ru_body:+.6f} | tail-as-RU={sc_tail_as_ru:+.6f}")
    print(f"  DE 4-gram : tail (246..317)={sc_de_tail:+.6f}")
    print(f"  RU excerpt: {pt_ru[:75]} ... {pt_ru[-35:]}")
    print(f"  DE tail   : {pt_de80}")


if __name__ == "__main__":
    main()
