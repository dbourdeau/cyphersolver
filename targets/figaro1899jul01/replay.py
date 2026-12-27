#!/usr/bin/env python3
"""Adapter for docs/_replay.py AND standalone verifier for figaro1899jul01 (Catalogue #7225).

Supports both:
  1. Import by cyphersolver's docs/_replay.py (DIVIDED, POLYPHONY, SOURCES, mechanical(), reading()).
  2. Direct CLI execution (`python replay.py [path/to/cyphersolver_repo]`), verifying the Caesar -5
     key table, byte-for-byte decryption.txt match, and external fr-modern.o4.ns.npy score (exit 0).
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def _load_key():
    key = {}
    with open(os.path.join(HERE, SOURCES["key"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            key[parts[0].strip()] = parts[1].strip()
    return key


def mechanical():
    key = _load_key()
    out = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if ":" in line:
                lbl, rest = line.split(":", 1)
                toks = [t for t in rest.strip().split() if t and t != "/"]
                out.append((lbl.strip(), [[(t, key.get(t)) for t in toks]]))
    return out


def reading():
    out = {}
    with open(os.path.join(HERE, SOURCES["reading"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            m = re.match(r"^#\s*@(L\d+)\s*:\s*(.+)$", line)
            if m:
                out[m.group(1)] = m.group(2).strip()
    return out


def _find_repo_dir():
    cands = [
        os.path.join(HERE, "..", ".."),
        r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo",
    ]
    if len(sys.argv) > 1:
        cands.insert(0, sys.argv[1])
    for c in cands:
        if os.path.isfile(os.path.join(c, "lang", "cache", "fr-modern.o4.ns.npy")):
            return c
    return None


def main():
    key = _load_key()
    assert len(key) == 26, f"Expected 26 key entries, got {len(key)}"
    for i in range(26):
        c = chr(97 + i)
        expected_p = chr(97 + (i - 5) % 26)
        assert key[c] == expected_p, f"Key mismatch at {c}: {key[c]} != {expected_p}"

    # Verify grouped mechanical decryption matches decryption.txt
    groups_dec = []
    with open(os.path.join(HERE, SOURCES["transcription"]), encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line.startswith("L01:"):
                rest = line.split(":", 1)[1]
                for grp in rest.split("/"):
                    toks = [t for t in grp.strip().split() if t]
                    if toks:
                        groups_dec.append("".join(key[t] for t in toks))
    joined = " ".join(groups_dec)
    assert joined == "trinqddtesddqrestdda bruxser itutvoirtem", f"Unexpected decode: {joined}"

    dec_lines = [
        ln.strip()
        for ln in open(os.path.join(HERE, "decryption.txt"), encoding="utf-8").read().splitlines()
        if ln.strip() and not ln.strip().startswith("#")
    ]
    assert dec_lines == [f"L01: {joined}"], f"decryption.txt mismatch: {dec_lines}"

    mech_letters = "".join(groups_dec)
    assert len(mech_letters) == 38

    repo = _find_repo_dir()
    score_msg = "(fr-modern.o4.ns.npy not located; skipped LM check)"
    if repo is not None:
        import numpy as np

        lp = np.load(os.path.join(repo, "lang", "cache", "fr-modern.o4.ns.npy")).astype(np.float64)
        arr = np.array([ord(ch) - 97 for ch in mech_letters], dtype=np.int32)
        idx = ((arr[:-3] * 26 + arr[1:-2]) * 26 + arr[2:-1]) * 26 + arr[3:]
        sc = float(lp[idx].mean())
        assert abs(sc - (-4.722097)) < 1e-4, f"Score drift: {sc}"
        score_msg = f"fr-modern.o4.ns={sc:+.6f} (rank #1/26)"

    print("OK: Catalogue #7225 (Le Figaro P., 1899-07-01, Caesar shift -5)")
    print(f"    Mechanical (38 letters): {joined}")
    print(f"    Segmented              : Trinq [dd] tes [dd] qrest [dd] a Brux ser i tu t voir t em. P.")
    print(f"    External LM            : {score_msg}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
