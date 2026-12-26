#!/usr/bin/env python3
"""Mechanical decryption. Usage: python3 -I -B decode.py TRANSCRIPTION > decryption.txt"""
import pathlib, re, sys
IROHA = "イロハニホヘトチリヌルヲワカヨタレソツネナラムウノクヤマケフコエテアサキユメミシヒモセス"
SEQ4 = "ヘホニハロイスセモヒシミメユキサアテエコフケマヤクノウムラナネツソレタヨカワヲルヌリチト"
TABLE = {"A": 1, "B": 9, "C": 2}
print("# Unedited output of the table on transcription.txt, one line per written column. Doubtful signs: first choice only.")
print("# ゛ and 。 are carried over from the cipher. ヱ is read as エ.")
dec = {}
for l in pathlib.Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
    if l.startswith("=="):
        k = l.split()[1]; n = TABLE[k]
        dec = {SEQ4[(i + 8 - 2 * n) % 44]: IROHA[i] for i in range(44)}
        dec["ヱ"] = dec["エ"]
        print(f"{l} - table no. {n}")
    elif l and not l.startswith("#"):
        l = re.sub(r"\(\?[^)]*\)", "", l)
        print("".join(dec.get(c, c) for c in l))
