#!/usr/bin/env python3
"""Mechanical decryption. Usage: python3 -I -B decode.py TRANSCRIPTION NO9_PAIRS > decryption.txt"""
import pathlib, re, sys
IROHA = "イロハニホヘトチリヌルヲワカヨタレソツネナラムウノクヤマケフコエテアサキユメミシヒモセス"
SEQ4 = "ヘホニハロイスセモヒシミメユキサアテエコフケマヤクノウムラナネツソレタヨカワヲルヌリチト"
TABLE = {"T18-P1": 18, "T18-P2": 18, "T5": 5}
table = lambda n: {SEQ4[(i + 8 - 2 * n) % 44]: IROHA[i] for i in range(44)}
run = lambda d, s: "".join(d.get(c, c) for c in re.sub(r"\(\?[^)]*\)", "", s))
print("# Unedited output of the tables on transcription.txt and no9_pairs.txt, one line per written column. Doubtful signs: first choice only.")
print("# ゛ ゜ 。 # are carried over from the cipher.")
d = {}
for l in pathlib.Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
    if l.startswith("=="):
        n = TABLE[l.split()[1]]; d = table(n)
        print(f"{l} - table no. {n}")
    elif l and not l.startswith("#"):
        print(run(d, l))
print("== T9 C09082601200 - table no. 9 (first copy; the last column too)")
for l in pathlib.Path(sys.argv[2]).read_text(encoding="utf-8").splitlines():
    if l.startswith(("FIRST", "LAST")):
        print(run(table(9), l.split("\t")[2]))
