#!/usr/bin/env python3
"""Mechanical decoder for koniukhy1951 (HDA SBU f. 13, spr. 372, t. 26, ff. 154-156; avr.org.ua 22227).

Applies key.tsv (homophonic line/character fractions) and the -748 additive offset
(for '#NNNN' numerals) verbatim to transcription.txt without editorial emendation.
Redacted personal-name placeholders ('[name: N signs]') are passed through verbatim.
Run with --check to verify that decryption.txt matches mechanical output verbatim.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NUM_OFFSET = 748
REDACT_RE = re.compile(r"^\[name:\s*(\d+)\s+signs\]$")

# The recruits' villages are masked in the output (maintainers, 31 December 2026). The cipher signs stay in transcription.txt.
# line id -> {index of the word group in the line: positions in the group where the clerk wrote a wrong sign}
MASKED_VILLAGES = {
    "F154_E4_L2": {3: [2]},
    "F154_E5_L2": {5: []}, "F154_E5_L3": {0: []},
    "F155_E6_L2": {3: [2]}, "F155_E6_L3": {3: []}, "F155_E6_L4": {0: []},
    "F155_E7_L3": {0: [], 1: []},
    "F156_E1_L2": {5: []}, "F156_E2_L2": {4: []},
    "F156_E3_L2": {5: []}, "F156_E3_L3": {3: []}, "F156_E3_L4": {0: []},
}


def load_key():
    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#") or s.startswith("sign\t"):
                continue
            parts = s.split("\t")
            key[parts[0]] = None if parts[1] == "?" else parts[1]
    return key


def render(key):
    out = [
        "# Mechanical decryption of koniukhy1951 — avr.org.ua record 22227 (HDA SBU f. 13, spr. 372, t. 26, ff. 154-156)",
        "# Produced verbatim by decode.py from transcription.txt + key.tsv (open signs shown as [line/col]; numerals shifted by -748; personal names redacted as [name: N signs], villages as [village masked]).",
        "",
    ]
    total_frac = 0
    valued_frac = 0
    total_num = 0
    redacted_signs = 0
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            sid, fol, eref, raw = s.split("\t")
            words_out = []
            for gi, grp in enumerate(raw.split("|")):
                g = grp.strip()
                m = REDACT_RE.match(g)
                if m:
                    redacted_signs += int(m.group(1))
                    words_out.append("[name]")
                    continue
                toks = g.split()
                w = []
                for t in toks:
                    if t.startswith("#"):
                        total_num += 1
                        w.append(str(int(t[1:]) - NUM_OFFSET))
                    elif t.startswith("@"):
                        w.append(t[1:])
                    else:
                        total_frac += 1
                        v = key.get(t)
                        if v is None:
                            w.append(f"[{t}]")
                        else:
                            valued_frac += 1
                            w.append(v)
                words_out.append("[village masked]" if gi in MASKED_VILLAGES.get(sid, {}) else "".join(w))
            out.append(f"{sid}\t{fol}\t{eref}\t{'  '.join(words_out)}")
    out.append("")
    out.append(
        f"# Total: {total_frac} unredacted fraction tokens ({valued_frac} valued = {valued_frac/total_frac:.2%}, "
        f"{total_frac - valued_frac} open) + {redacted_signs} redacted name signs "
        f"({total_frac + redacted_signs} total on scan) + {total_num} shifted numerals (-748)."
    )
    return "\n".join(out) + "\n"


def main():
    key = load_key()
    rendered = render(key)
    dec_path = os.path.join(HERE, "decryption.txt")
    if "--check" in sys.argv:
        with open(dec_path, encoding="utf-8") as fh:
            if fh.read() != rendered:
                sys.exit("MISMATCH: decryption.txt differs from decode.py output")
        print("OK: decryption.txt matches decode.py verbatim.")
    else:
        with open(dec_path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(rendered)
        print(f"Wrote {dec_path}")


if __name__ == "__main__":
    main()
