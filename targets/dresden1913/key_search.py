"""Rank all 1000 Schieber I settings for the Dresden telegram of 10 April 1913.

Input: a JSON file {"VB": {group: meaning}} of Verkehrsbuch groups attested in the decrypted
messages of ww1ciphers.com (built in the session of 13 Dec 2026 from 432 message pages; the
compiled dictionary is not committed, the harvest and parse scripts are described in NOTES.md).

For each setting it counts how many of the eight groups land on an attested entry, and lists the
settings where groups 4 and 6 (same stem, ends 07 and 08, so two consecutive VB entries) both do.

    python key_search.py <vb.json>
"""
import collections
import json
import sys

STRIPS = ("4709263581", "6273508194", "9083465271")
# figures after the Stamm/End table (group 3: CNIPS 238; the ww1ciphers transcription has ONIPS)
GROUPS = [["62006"], ["21555"], ["23850"], ["11807"], ["54533"], ["11808"], ["35115"], ["63412"]]


def deslide(group, key):
    out = list(group)
    for i, (strip, k) in enumerate(zip(STRIPS, key), start=1):
        out[i] = str((strip.index(group[i]) - strip.index(k)) % 10)
    return "".join(out)


def main(path):
    vb = json.load(open(path, encoding="utf-8"))["VB"]
    scores, pairs = [], []
    for n in range(1000):
        key = f"{n:03d}"
        dec = [[deslide(g, key) for g in opts] for opts in GROUPS]
        hits = sum(any(d in vb for d in opts) for opts in dec)
        scores.append((hits, key))
        if dec[3][0] in vb and dec[5][0] in vb:
            pairs.append((key, hits, [(d, vb.get(d)) for opts in dec for d in opts]))
    print("attested VB entries in", len(vb), "groups")
    print("settings by number of the 8 groups on an attested entry:",
          dict(sorted(collections.Counter(h for h, _ in scores).items())))
    print("settings with groups 4 and 6 both attested:")
    for key, hits, dec in pairs:
        print(" ", key, hits, "; ".join(f"{d}={m}" for d, m in dec if m))


if __name__ == "__main__":
    main(sys.argv[1])
