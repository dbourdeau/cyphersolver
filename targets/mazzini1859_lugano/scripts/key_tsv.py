#!/usr/bin/env python3
"""Write key.tsv: every (line, position) cell of the key, key v1.0 (figure of record) and v1.1 (secondary), with the
evidence for the key text and the cipher tokens that use each cell. Standard library only.
Usage: python3 -I scripts/key_tsv.py decode.py key_v1_0_gutenberg1012.txt key_v1_1_emended_secondary.txt \
          transcription_v65p216.txt heldout/transcription_v65p192.tsv <gutenberg1012 text file or ->"""
import sys, importlib.util, unicodedata
spec = importlib.util.spec_from_file_location('dec', sys.argv[1]); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
raw10 = [l.rstrip('\n') for l in open(sys.argv[2], encoding='utf-8') if l.strip()]
k10, k11 = d.load_key(sys.argv[2]), d.load_key(sys.argv[3])
gl = {}
if sys.argv[6] != '-':
    G = [l.strip() for l in open(sys.argv[6], encoding='utf-8')]
    for i, r in enumerate(raw10):
        gl[i + 1] = next((n + 1 for n, g in enumerate(G) if g == r.strip()), 'not found')
use = {}
ct = ' '.join(l for l in open(sys.argv[4], encoding='utf-8') if not l.startswith('#'))
n = 0
for w in d.parse(ct):
    for c in w:
        n += 1; use.setdefault(c, []).append(f'p216#{n}')
for l in open(sys.argv[5], encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    f = l.rstrip('\n').split('\t')
    for w in d.parse(f[1]):
        for c in w: use.setdefault(c, []).append(f'p192w{f[0]}' + ('(keybuild)' if len(f) > 3 else ''))
print('line\tpos\tletter_v1_0\tletter_v1_1\tinferno_I_verse\tgutenberg1012_file_line\tused_by\tevidence')
for li in range(1, 14):
    for p in range(1, max(len(k10[li - 1]), len(k11[li - 1])) + 1):
        a = k10[li - 1][p - 1] if p <= len(k10[li - 1]) else ''
        b = k11[li - 1][p - 1] if p <= len(k11[li - 1]) else ''
        ev = 'Inferno I.%d as printed in Project Gutenberg ebook 1012 (letters only, accents stripped)' % li
        if li in (5, 7): ev += '; v1.1 emended (I.5 "questa", I.7 "Tanto"): emendations_v1_1.md'
        print(f'{li}\t{p}\t{a}\t{b}\t{li}\t{gl.get(li, "")}\t{",".join(use.get((li, p), []))}\t{ev}')
