#!/usr/bin/env python3
"""Independent verification for BnF ital. 1585 f. 30 (22 Feb 1448) decipherment."""

import math
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as dec  # noqa: E402

F29_REF = HERE.parent / "dudout1448" / "texts" / "f29_reference.txt"
F139_KEY = HERE.parent / "f139" / "key.tsv"


def nz(s: str) -> str:
    out = ""
    for c in s.lower().replace("[—]", ""):
        c = {"v": "u", "y": "i", "j": "i"}.get(c, c)
        if c.isascii() and c.isalpha() and c != "h" and (not out or out[-1] != c):
            out += c
    return out


def ed(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        curr = [i]
        for j, cb in enumerate(b, 1):
            curr.append(min(prev[j] + 1, curr[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = curr
    return prev[-1]


def parse_runs(trans_path: Path) -> dict[str, list[str]]:
    runs: dict[str, list[str]] = {}
    for raw in trans_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"^(R\d+)_[^:]+:(.*)$", line)
        if not m:
            continue
        r = m.group(1)
        runs.setdefault(r, [])
        for idx, chunk in enumerate(m.group(2).split("|")):
            if idx % 2 == 1:
                runs[r].extend(chunk.strip().split())
    return runs


def count_cipher_words(reading_path: Path) -> tuple[int, int, list[str]]:
    raw = reading_path.read_text(encoding="utf-8")
    m = re.search(r"## Reading\s*\n(.*)", raw, re.S)
    body = m.group(1) if m else raw
    c_only = re.sub(r"\*[^*]+\*", " ", body)
    toks = re.findall(r"\[\?\]|\[\.\.\.\][A-Za-zÀ-ÿ]*|S\.V\.|[A-Za-zÀ-ÿ]+(?:'[A-Za-zÀ-ÿ]+)?", c_only)
    holes = [t for t in toks if t.startswith("[")]
    return len(toks) - len(holes), len(toks), holes


def main() -> None:
    key = dec.load_key(HERE / "key_1448.tsv")

    # 1. Exact byte-for-byte deterministic replay
    expected = (HERE / "decryption.txt").read_text(encoding="utf-8")
    actual = dec.decode_file(HERE / "transcription.txt", key)
    assert actual == expected, "MISMATCH between decode.py output and decryption.txt!"
    print("[PASS] Deterministic byte-for-byte replay of f30/decryption.txt")

    # 2. Exact key consistency check against f139/key.tsv (1446 state)
    if F139_KEY.exists():
        k46 = dec.load_key(F139_KEY)
        diffs = {g: (k46.get(g), key.get(g)) for g in set(k46) | set(key) if k46.get(g) != key.get(g)}
        expected_diffs = {
            "bar_o_bar_o": (("nom", "Duca"), ("nom", "Venetiani")),
            "H_2loops": (None, ("reserve", "??")),
            "L_dot": (None, ("reserve", "??")),
        }
        assert diffs == expected_diffs, f"Unexpected key diff vs f139/key.tsv: {diffs}"
        print(f"[PASS] Key consistency vs f139/key.tsv: identical on all {len(k46) - 1} unchanged glyphs; only documented 1448 diff (bar_o_bar_o=Venetiani) + 2 reserve signs (H_2loops, L_dot)")

    # 3. Token & strict cipher-only word counts
    runs = parse_runs(HERE / "transcription.txt")
    total_signs = sum(len(v) for v in runs.values())
    null_signs = sum(1 for v in runs.values() for t in v if key[t][1] == "NULL")
    unknown_signs = sum(1 for v in runs.values() for t in v if key[t][1] == "??")
    poly_signs = sum(1 for v in runs.values() for t in v if "/" in key[t][1])
    valued_signs = total_signs - unknown_signs
    print(f"[STATS] Runs: {len(runs)} | Total signs: {total_signs} | Valued (R5318): {valued_signs}/{total_signs} ({100*valued_signs/total_signs:.2f}%) | NULLs: {null_signs} | Polyphones: {poly_signs} | Reserve/Unknown: {unknown_signs}")

    sure_w, tot_w, hole_list = count_cipher_words(HERE / "reading_f30.md")
    print(f"[WORDS] Strict cipher-only word count: {sure_w}/{tot_w} ({100*sure_w/tot_w:.2f}% sure) | Holes ({len(hole_list)}): {hole_list}")
    assert sure_w / tot_w >= 0.95, "Below 95% read threshold!"

    # 4. Character agreement vs unmodified f29_reference.txt + 200 within-class shuffles
    if F29_REF.exists():
        ref = {}
        for ln in F29_REF.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^(R\d+):\s*(.*)$", ln)
            if m:
                ref[m.group(1)] = nz(m.group(2))

        def score_key(kmap: dict[str, tuple[str, str]]) -> tuple[float, dict[str, float]]:
            tot_d = tot_n = 0
            per_run = {}
            for r in sorted(runs, key=lambda x: int(x[1:])):
                s = nz("".join("" if kmap[t][1] in ("NULL", "??") else kmap[t][1].split("/")[0] for t in runs[r]))
                d = ed(s, ref[r])
                tot_d += d
                tot_n += len(ref[r])
                per_run[r] = round(1 - d / len(ref[r]), 4)
            return 1 - tot_d / tot_n, per_run

        real_score, per_run = score_key(key)
        print(f"[AGREEMENT vs f29_reference.txt (strict first-branch; not a blind test)] Overall: {real_score:.4f}")
        for r, sc in per_run.items():
            print(f"   {r}: {sc:.4f} ({len(runs[r])} signs)")

        rng = random.Random(20261230)
        by_sec: dict[str, list[str]] = {}
        used_gids = sorted({t for v in runs.values() for t in v})
        for g in used_gids:
            sec, _ = key[g]
            if sec in ("alpha", "syl", "misc", "nom"):
                by_sec.setdefault(sec, []).append(g)

        shuf_scores = []
        for _ in range(200):
            k2 = dict(key)
            for sec, gids in by_sec.items():
                vals = [key[g] for g in gids]
                rng.shuffle(vals)
                for g, v in zip(gids, vals):
                    k2[g] = v
            sc, _ = score_key(k2)
            shuf_scores.append(sc)

        mean = sum(shuf_scores) / len(shuf_scores)
        sd = math.sqrt(sum((x - mean) ** 2 for x in shuf_scores) / len(shuf_scores))
        z = (real_score - mean) / sd if sd > 0 else float("inf")
        print(f"[CONTROL: 200 within-class shuffles] Real: {real_score:.4f} | Shuffled mean: {mean:.4f} ± {sd:.4f} | Best shuffle: {max(shuf_scores):.4f} | Z = +{z:.2f} sigma")


if __name__ == "__main__":
    main()
