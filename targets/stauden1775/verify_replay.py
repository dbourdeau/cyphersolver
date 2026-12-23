#!/usr/bin/env python3
"""Deterministic replay for targets/stauden1775 (Abraham von Stauden, Meknes, 18 July 1775).

Verifies:
  1. Full key replay (key_stauden1775.tsv, 223 entries) across all 4 cipher blocks B1-B4
     against the contemporary 1775 Stockholm interlinear decipherment (809 cipher tokens).
  2. Strict disjoint internal held-out replay: key_stauden1775_train.tsv (trained exclusively
     on B1 + B2 + B4, zero contact with B3) evaluated on held-out B3 (66 tokens) against
     200 shuffled-key controls (seed 1775).
"""

from __future__ import annotations

import csv
import pathlib
import random
import re
import statistics
import sys
from difflib import SequenceMatcher

HERE = pathlib.Path(__file__).resolve().parent
TR_PATH = HERE / "transcription.txt"
KEY_FULL = HERE / "key_stauden1775.tsv"
KEY_TRAIN = HERE / "key_stauden1775_train.tsv"
OUT_DEC = HERE / "decryption.txt"


def norm(s: str) -> str:
    return re.sub(r"[^a-zåäö]", "", s.lower())


def load_key(path: pathlib.Path) -> dict[str, str]:
    out: dict[str, str] = {}
    with path.open(encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            out[row["code"]] = row["value"]
    return out


def parse_blocks(path: pathlib.Path) -> dict[str, tuple[list[str], str, str]]:
    blocks: dict[str, tuple[list[str], list[str]]] = {}
    cur = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.startswith("#"):
            continue
        if raw.startswith("== ") and raw.endswith(" =="):
            cur = raw[3:-3].strip()
            blocks[cur] = ([], [])
            continue
        if cur is None:
            continue
        parts = raw.split("\t")
        toks = re.findall(r"\d{3}", parts[1] if len(parts) > 1 else "")
        gloss = parts[2].strip() if len(parts) > 2 else ""
        blocks[cur][0].extend(toks)
        if gloss:
            blocks[cur][1].append(gloss)
    return {k: (cs, norm(" ".join(gs)), " ".join(gs)) for k, (cs, gs) in blocks.items()}


def main() -> int:
    write_mode = "--write" in sys.argv[1:]
    blocks = parse_blocks(TR_PATH)
    k_full = load_key(KEY_FULL)
    k_train = load_key(KEY_TRAIN)

    tot_toks = sum(len(v[0]) for v in blocks.values())
    uniq_toks = len({c for v in blocks.values() for c in v[0]})
    assert tot_toks == 809, f"expected 809 tokens, got {tot_toks}"
    assert uniq_toks == 223, f"expected 223 distinct codes, got {uniq_toks}"

    lines = [
        "# Mechanical Replay — Abraham von Stauden (Meknes, 18 July 1775, Riksarkivet R0003619 00076-00079)",
        f"# Full key: key_stauden1775.tsv ({len(k_full)} entries) | Disjoint train key (B1+B2+B4 -> B3): key_stauden1775_train.tsv ({len(k_train)} entries)",
        "",
    ]

    for b in ("B1", "B2", "B3", "B4"):
        cs, ref_n, ref_raw = blocks[b]
        tok_dec = " ".join(f"{c}={k_full.get(c, '?')}" for c in cs)
        joined = "".join(k_full.get(c, "") for c in cs)
        sm = SequenceMatcher(None, joined, ref_n, autojunk=False).ratio()
        print(f"Full key {b} ({len(cs):3d} codes): SM={sm:.4f}")
        lines.append(f"== {b} ({len(cs)} codes, SM={sm:.4f}) ==")
        lines.append(f"tokens: {tok_dec}")
        lines.append(f"decode: {joined}")
        lines.append(f"gloss:  {ref_raw}")
        lines.append("")

    # Disjoint held-out test on B3
    b3_c, b3_ref, _ = blocks["B3"]
    cov = sum(1 for c in b3_c if c in k_train) / len(b3_c)
    b3_dec = "".join(k_train.get(c, "") for c in b3_c)
    b3_sm = SequenceMatcher(None, b3_dec, b3_ref, autojunk=False).ratio()

    rng = random.Random(1775)
    ks = sorted(k_train.keys(), key=int)
    vs = [k_train[k] for k in ks]
    ctrls = []
    for _ in range(200):
        rng.shuffle(vs)
        km = dict(zip(ks, vs))
        ctrls.append(SequenceMatcher(None, "".join(km.get(c, "") for c in b3_c), b3_ref, autojunk=False).ratio())
    mu = statistics.mean(ctrls)
    sd = statistics.stdev(ctrls)
    mx = max(ctrls)
    z = (b3_sm - mu) / (sd + 1e-12)
    above = sum(1 for x in ctrls if x >= b3_sm)

    print(
        f"Disjoint held-out B3 ({len(b3_c)} codes): cov={cov:.4f}, SM={b3_sm:.4f} "
        f"vs 200 controls mean={mu:.4f} best={mx:.4f} z={z:+.2f} ({above}/200)"
    )
    lines.append("== DISJOINT HELD-OUT B3 (key_stauden1775_train.tsv, trained strictly on B1+B2+B4) ==")
    lines.append(f"coverage: {cov:.4f} ({sum(1 for c in b3_c if c in k_train)}/{len(b3_c)})")
    lines.append(f"SM: {b3_sm:.4f} | 200 controls mean={mu:.4f}, best={mx:.4f}, z={z:+.2f}, at_or_above={above}/200")
    lines.append(f"decode: {b3_dec}")
    lines.append(f"ref:    {b3_ref}")
    lines.append("")

    out_text = "\n".join(lines)
    if write_mode:
        OUT_DEC.write_text(out_text, encoding="utf-8")
        print("Wrote decryption.txt.")
    else:
        assert OUT_DEC.read_text(encoding="utf-8") == out_text, "decryption.txt drift!"
        print("Replay matches decryption.txt byte-for-byte.")

    assert b3_sm >= 0.70 and z >= 9.0 and above == 0, "Held-out B3 test below bar!"
    print("OK.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
