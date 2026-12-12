#!/usr/bin/env python3
"""Standalone, portable Layer-2 statistical & matched-control verifier for Catalogue No. 2028 (`sophie1644`).
Runs with relative paths only (auto-discovers repo `lang/` or accepts `--lang-root`).
Prints JSON to stdout by default; never writes into the repository tree unless `--out-json` is passed."""
from __future__ import annotations

import argparse
import collections
import gzip
import json
import math
import pathlib
import random
import re
import statistics
import sys

sys.dont_write_bytecode = True

HERE = pathlib.Path(__file__).resolve().parent
ALPHA24 = list("enisratdhulcgmobwfkzpyqx")


def extract_layer2_words(tok_path: pathlib.Path) -> list[str]:
    words = []
    for ln in tok_path.read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if not s or s.startswith(("#", "==")):
            continue
        for t in s.split():
            t2 = t.strip(".,;:")
            if t2 and not re.fullmatch(r"SYM_\d{2}", t2):
                words.append(t2.lower())
    return words


def structural_permutation_test(words: list[str], n_perm: int = 1000, seed: int = 2028) -> dict:
    """1,000 shuffled-ciphertext permutation controls testing word-final 'k' concentration."""
    multi = [w for w in words if len(w) >= 2]
    stream = "".join(multi)
    freq = collections.Counter(stream)
    ic = sum(v * (v - 1) for v in freq.values()) / (len(stream) * (len(stream) - 1))
    real_k_end = sum(1 for w in multi if w.endswith("k"))
    real_gg = sum(w.count("gg") for w in multi)

    rng = random.Random(seed)
    chars = list(stream)
    perm_k_ends = []
    for _ in range(n_perm):
        rng.shuffle(chars)
        pos = 0
        ke = 0
        for w in multi:
            if chars[pos + len(w) - 1] == "k":
                ke += 1
            pos += len(w)
        perm_k_ends.append(ke)

    mean_ke = statistics.mean(perm_k_ends)
    sd_ke = statistics.stdev(perm_k_ends) if len(perm_k_ends) > 1 else 1e-6
    z_ke = (real_k_end - mean_ke) / max(sd_ke, 1e-6)
    p_ke = sum(1 for x in perm_k_ends if x >= real_k_end) / n_perm
    return {
        "multi_char_words": len(multi),
        "total_chars": len(stream),
        "distinct_symbols": len(freq),
        "ic": round(ic, 5),
        "real_k_final_words": real_k_end,
        "real_gg_doubles": real_gg,
        "perm_n": n_perm,
        "perm_k_final_mean": round(mean_ke, 3),
        "perm_k_final_sd": round(sd_ke, 3),
        "perm_k_final_max": max(perm_k_ends),
        "z_k_final": round(z_ke, 2),
        "p_k_final": round(p_ke, 4),
    }


def solve_word_bijective(wlist: list[str], pool: list[str], model, vocab: dict[str, int],
                         restarts: int, steps: int, seed: int) -> tuple[float, int, float, list[str]]:
    slist = sorted({c for w in wlist for c in w})
    keys = slist + [f"_p{i}" for i in range(max(0, len(pool) - len(slist)))]
    rng = random.Random(seed)
    best = (-1e9, 0, -9.0, [])
    for _ in range(restarts):
        p = pool[:]
        rng.shuffle(p)
        key = dict(zip(keys, p[:len(keys)]))

        def eval_k(k):
            dec = ["".join(k[c] for c in w) for w in wlist]
            wsc = 0.0
            hits = 0
            for dw in dec:
                if len(dw) < 2:
                    continue
                cnt = vocab.get(dw, 0)
                if cnt:
                    hits += 1
                    wsc += (len(dw) ** 1.4) * (1.0 + 0.15 * math.log1p(cnt))
            s = "".join(dec)
            idx = model.encode(s)
            lms = model.score_idx(idx) / max(1, len(idx) - 3)
            return lms + 0.05 * wsc, hits, lms, dec

        cur, ch, clm, cdec = eval_k(key)
        for st in range(steps):
            T = 0.35 * (1.0 - st / steps) + 0.005
            a, b = rng.sample(keys, 2)
            if a.startswith("_p") and b.startswith("_p"):
                continue
            key[a], key[b] = key[b], key[a]
            ns, nh, nlm, ndec = eval_k(key)
            if ns >= cur or rng.random() < math.exp((ns - cur) / T):
                cur, ch, clm, cdec = ns, nh, nlm, ndec
                if cur > best[0]:
                    best = (cur, ch, clm, ndec)
            else:
                key[a], key[b] = key[b], key[a]
    return best


def find_lang_root(explicit: str | None) -> pathlib.Path | None:
    if explicit:
        p = pathlib.Path(explicit)
        return p if p.is_dir() else None
    for cand in (HERE.parent.parent / "lang", HERE.parent / "lang"):
        if (cand / "lm.py").is_file():
            return cand
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--verify", action="store_true", help="Fast structural + 1,000-permutation verification (default).")
    ap.add_argument("--full", action="store_true", help="Run full de-1640s SA + matched synthetic & shuffled controls.")
    ap.add_argument("--lang-root", default=None, help="Optional path to cyphersolver lang/ directory.")
    ap.add_argument("--out-json", default=None, help="Optional output JSON path.")
    args = ap.parse_args()

    words = extract_layer2_words(HERE / "cipher_tokens.txt")
    res: dict = {"target": "sophie1644", "structural": structural_permutation_test(words, n_perm=1000, seed=2028)}

    if args.full:
        lroot = find_lang_root(args.lang_root)
        if lroot is None:
            raise RuntimeError("Could not locate lang/ directory; pass --lang-root PATH.")
        sys.path.insert(0, str(lroot.parent))
        from lang import lm  # noqa: E402

        m_de = lm.load("de-1640s", order=4, spaces=False)
        lex = json.load(gzip.open(lroot / "lexicons" / "de.json.gz", "rt", encoding="utf-8"))
        vocab = {w: c for w, c in lex.items() if w.isalpha() and w.isascii() and (c >= 5 or len(w) <= 3)}
        multi = [w for w in words if len(w) >= 2]

        # 1. Real 34 multi-char words under 24 + (e, n, i) pool
        mono_pool = ALPHA24[:] + ["e", "n", "i"]
        r_tot, r_hits, r_lm, r_dec = solve_word_bijective(multi, mono_pool, m_de, vocab, restarts=30, steps=4500, seed=10)

        # 2. 8 shuffled negative controls
        stream = "".join(multi)
        rng = random.Random(77)
        sh_tots, sh_lms = [], []
        for i in range(8):
            ch = list(stream)
            rng.shuffle(ch)
            pos = 0
            sw = []
            for w in multi:
                sw.append("".join(ch[pos:pos + len(w)]))
                pos += len(w)
            st, _, slm, _ = solve_word_bijective(sw, mono_pool, m_de, vocab, restarts=12, steps=3000, seed=200 + i)
            sh_tots.append(st)
            sh_lms.append(slm)

        # 3. 4 length-matched synthetic 1-to-1 German controls
        by_len = collections.defaultdict(list)
        for w, c in vocab.items():
            if c >= 40:
                by_len[len(w)].append(w)
        syn_mono = []
        for i in range(4):
            pt = [rng.choice(by_len[len(w)] or ["a" * len(w)]) for w in multi]
            u = sorted({c for w in pt for c in w})
            enc = dict(zip(u, ALPHA24[:len(u)]))
            ct = ["".join(enc[c] for c in w) for w in pt]
            st, sh, slm, sdec = solve_word_bijective(ct, mono_pool, m_de, vocab, restarts=15, steps=3500, seed=300 + i)
            acc = sum(a == b for a, b in zip("".join(pt), "".join(sdec))) / len("".join(pt))
            syn_mono.append({"tot": round(st, 2), "hits": sh, "lm": round(slm, 3), "char_acc": round(acc, 3)})

        # 4. 4 length-matched synthetic 6-homophone German controls vs real
        hom_pool = ALPHA24[:] + ["e", "n", "i", "r", "s", "a"]
        rh_tot, rh_hits, rh_lm, _ = solve_word_bijective(multi, hom_pool, m_de, vocab, restarts=20, steps=4000, seed=55)
        syn_hom = []
        for i in range(4):
            pt = [rng.choice(by_len[len(w)] or ["a" * len(w)]) for w in multi]
            hom_map = {ch: [ch] for ch in ALPHA24}
            for ch in ["e", "n", "i", "r", "s", "a"]:
                hom_map[ch].append(ch.upper())
            ct = ["".join(rng.choice(hom_map[c]) for c in w) for w in pt]
            st, sh, slm, sdec = solve_word_bijective(ct, hom_pool, m_de, vocab, restarts=15, steps=3500, seed=400 + i)
            acc = sum(a == b for a, b in zip("".join(pt), "".join(sdec))) / len("".join(pt))
            syn_hom.append({"tot": round(st, 2), "hits": sh, "lm": round(slm, 3), "char_acc": round(acc, 3)})

        res["full_controls"] = {
            "real_mono_27": {"tot": round(r_tot, 3), "hits": r_hits, "lm": round(r_lm, 4)},
            "shuffled_n8": {
                "tot_mean": round(statistics.mean(sh_tots), 3),
                "tot_sd": round(statistics.stdev(sh_tots), 3),
                "tot_max": round(max(sh_tots), 3),
                "z_tot": round((r_tot - statistics.mean(sh_tots)) / max(statistics.stdev(sh_tots), 1e-6), 2),
                "lm_mean": round(statistics.mean(sh_lms), 4),
            },
            "synthetic_mono_1to1": syn_mono,
            "real_homophonic_30": {"tot": round(rh_tot, 3), "hits": rh_hits, "lm": round(rh_lm, 4)},
            "synthetic_homophonic_6": syn_hom,
        }

    out_s = json.dumps(res, indent=2, ensure_ascii=False)
    print(out_s)
    if args.out_json:
        pathlib.Path(args.out_json).write_text(out_s + "\n", encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
