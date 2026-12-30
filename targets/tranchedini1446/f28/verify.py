#!/usr/bin/env python3
"""Independent verification for BnF ital. 1585 f. 28 (19 Feb 1448) decipherment."""

import math
import random
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as dec  # noqa: E402

F27_CLEAR = {
    "R1": "Cosimo et l'altri",
    "R2": "Cosimo et disse che li Venetiani",
    "R3": "Francesco Piccinino e loro soldato, et che in pochissimi di li Fiorentini sentiriano",
    "R4": "li Collegati che mai sentissero, et dice Cosimo, che scrivono in modo che gli ne pare essere certo, et forte se dolia",
    "R5": "del Sig. Sigismondo, et de Troylo",
    "R6": "botta che mai havesse havuta la V.S., se gia nol faccia contra voglia de Milanesi",
    "R7": "Cosimo et nui tuti ve habiate",
    "R8": "a la persona, essendo in tuto situato fra cordiali o capitali inimici come sete, a tanto almanco che a la S.V. vengha facto qualche altro bel tracto",
}


def nz(s: str) -> str:
    out = ""
    for c in s.lower():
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
    key = dec.load_key(dec.find_key())
    expected = (HERE / "decryption.txt").read_text(encoding="utf-8")
    actual = dec.decode_file(HERE / "transcription.txt", key)
    assert actual == expected, "MISMATCH between decode.py output and decryption.txt!"
    print("[PASS] Deterministic byte-for-byte replay of f28/decryption.txt")

    runs = parse_runs(HERE / "transcription.txt")
    total_signs = sum(len(v) for v in runs.values())
    nulls = sum(1 for v in runs.values() for t in v if key[t][1] == "NULL")
    unknowns = sum(1 for v in runs.values() for t in v if key[t][1] == "??")
    print(f"[STATS] Runs: {len(runs)} | Total signs: {total_signs} | Valued (R5318): {total_signs - unknowns}/{total_signs} ({100*(total_signs-unknowns)/total_signs:.2f}%) | NULLs: {nulls} | Unknown: {unknowns}")

    sure_w, tot_w, hole_list = count_cipher_words(HERE / "reading_f28.md")
    print(f"[WORDS] Strict cipher-only word count: {sure_w}/{tot_w} ({100*sure_w/tot_w:.2f}% sure) | Holes ({len(hole_list)}): {hole_list}")
    assert sure_w / tot_w >= 0.95, "Below 95% read threshold!"

    ref = {r: nz(v) for r, v in F27_CLEAR.items()}

    def score_key(kmap: dict[str, tuple[str, str]]) -> tuple[float, dict[str, float]]:
        tot_d = tot_n = 0
        per = {}
        for r in sorted(runs, key=lambda x: int(x[1:])):
            s = nz("".join("" if kmap[t][1] in ("NULL", "??") else kmap[t][1].split("/")[0] for t in runs[r]))
            d = ed(s, ref[r])
            tot_d += d
            tot_n += len(ref[r])
            per[r] = round(1 - d / len(ref[r]), 4)
        return 1 - tot_d / tot_n, per

    real_score, per = score_key(key)
    print(f"[AGREEMENT vs f. 27 copy (strict first-branch; not a blind test)] Overall: {real_score:.4f}")
    for r, sc in per.items():
        print(f"   {r}: {sc:.4f} ({len(runs[r])} signs)")

    rng = random.Random(20261230)
    by_sec: dict[str, list[str]] = {}
    used = sorted({t for v in runs.values() for t in v})
    for g in used:
        sec, _ = key[g]
        if sec in ("alpha", "syl", "misc", "nom"):
            by_sec.setdefault(sec, []).append(g)

    shufs = []
    for _ in range(200):
        k2 = dict(key)
        for sec, gids in by_sec.items():
            vals = [key[g] for g in gids]
            rng.shuffle(vals)
            for g, v in zip(gids, vals):
                k2[g] = v
        sc, _ = score_key(k2)
        shufs.append(sc)

    mean = sum(shufs) / len(shufs)
    sd = math.sqrt(sum((x - mean) ** 2 for x in shufs) / len(shufs))
    z = (real_score - mean) / sd if sd > 0 else float("inf")
    print(f"[CONTROL: 200 within-class shuffles] Real: {real_score:.4f} | Shuffled mean: {mean:.4f} ± {sd:.4f} | Best shuffle: {max(shufs):.4f} | Z = +{z:.2f} sigma")


if __name__ == "__main__":
    main()
