#!/usr/bin/env python3
"""Mechanical decryption with table 1. Usage: python3 -I -B decode.py transcription.txt > decryption.txt"""
import pathlib, re, sys
IROHA = "イロハニホヘトチリヌルヲワカヨタレソツネナラムウノクヤマケフコエテアサキユメミシヒモセス"
SEQ4 = "ヘホニハロイスセモヒシミメユキサアテエコフケマヤクノウムラナネツソレタヨカワヲルヌリチト"
dec = {SEQ4[(i + 6) % 44]: IROHA[i] for i in range(44)}
print("# Unedited output of table no. 1 on the CIPHER line of transcription.txt, first choice of doubtful signs. Voicing marks carried over.")
print("# CLEAR lines are copied as they stand on the form.")
for l in pathlib.Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
    if l.startswith("CIPHER"):
        print("CIPHER\t" + "".join(dec.get(c, c) for c in re.sub(r"\(\?[^)]*\)", "", l.split("\t")[1])))
    elif l.startswith("CLEAR"):
        print(l)
