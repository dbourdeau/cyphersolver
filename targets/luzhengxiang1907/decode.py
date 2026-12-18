"""Reproduces decryption.txt: python3 decode.py transcription.txt key.tsv
and the other telegrams: python3 decode.py transcription-8570.txt key.tsv (same for 8567-8569, 8571, 8573, 8574).
key.tsv is the key of 17 Dec 2026 (issue #2596); the decryptions of 14 Dec 2026 used key_k0plus.tsv (kept unchanged).
Codes not in key.tsv print '?'; proposals.tsv is not read by this script.
Lines starting with '#' are comments; a line starting with '=' holds groups that are not decoded (marker and clear word of 8574).
The figure stream is cut into four-figure codes from the first figure (the '5 -> 4' layout of overseas Hong telegrams);
a figure left over at the end is padding."""
import sys
lines = [l for l in open(sys.argv[1], encoding='utf-8') if l.strip() and not l.startswith(('#', '='))]
s = ''.join(''.join(lines).split())
key = {}
for l in open(sys.argv[2], encoding='utf-8'):
    p = l.rstrip('\n').split('\t')
    if p[0].isdigit(): key[p[0]] = (p[1], p[2])
codes = [s[i:i + 4] for i in range(0, len(s), 4)]
for c in codes:
    v, g = key.get(c, ('?', ''))
    print(c, v if len(c) == 4 else '(padding)', g, sep='\t')
