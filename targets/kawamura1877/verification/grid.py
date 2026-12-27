#!/usr/bin/env python3
"""Kana grid of Kawamura's telegram of March 1877: label タレソツネナラムウノ + figure 1-9 = one syllable.
Usage: python3 -I -B grid.py TRANSCRIPTION   (prints the unedited output, word groups in <>)"""
import pathlib, sys

LABELS = "タレソツネナラムウノ"
WORDS = "イロハニホヘトチリヌルヲワカヨ"
DIG = "一二三四五六七八九"
SYL = ("アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤイユエヨラリルレロワヰウヱヲ"
       "ダヂヅデドガギグゲゴザジズゼゾバビブベボパピプペポン")
SEQ = [None] * 13 + list(SYL) + [None]          # タ1 ... ノ9
assert len(SEQ) == 90
CELL = {LABELS[i // 9] + DIG[i % 9]: i for i in range(90)}


def tokens(text):
    """-> list of ('g', cell index) | ('w', word group) | ('k', plain kana) | ('x', break)"""
    s = [c for c in text.replace("子", "ネ") if c not in " \n、。|"]
    out, i = [], 0
    while i < len(s):
        c, d = s[i], s[i + 1] if i + 1 < len(s) else ""
        if d and d in DIG and c in LABELS:
            out.append(("g", CELL[c + d])); i += 2
        elif d and d in DIG and c in WORDS:
            out.append(("w", c + d)); i += 2
        elif "ァ" <= c <= "ヶ":
            out.append(("k", c)); i += 1
        else:
            out.append(("x", c)); i += 1
    return out


def sections(path):
    cur, d = None, {}
    for l in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        if l.startswith("=="):
            cur = l[2:].strip(); d[cur] = ""
        elif l and not l.startswith("#"):
            d[cur] += l
    return d


if __name__ == "__main__":
    for name, t in sections(sys.argv[1]).items():
        print("==", name)
        print("".join((SEQ[v] or "[%s%s]" % (LABELS[v // 9], DIG[v % 9])) if k == "g" else "<%s>" % v if k == "w" else v
                      for k, v in tokens(t)))
