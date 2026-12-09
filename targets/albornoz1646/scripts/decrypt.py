"""Mechanical decryption: key.tsv applied sign by sign to ciphertext.txt, nothing corrected.
Usage (from the target folder): python3 scripts/decrypt.py key.tsv ciphertext.txt > decryption.txt
A sign with no value is written <sign>; a doubtful-sign mark "?" is kept and the bare sign looked up."""
import sys
key = {}
for l in open(sys.argv[1], encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    p = l.rstrip('\n').split('\t')
    if len(p) >= 2:
        key.setdefault(p[0], p[1])
out = []
for l in open(sys.argv[2], encoding='utf-8'):
    if l.startswith('#'):
        continue
    row = []
    for t in l.split():
        if t == '.':
            continue
        b = t.rstrip('?')
        row.append(key.get(t) or key.get(b) or '<' + t + '>')
        if t.endswith('?') and (t in key or b in key):
            row[-1] += '?'
    out.append(' '.join(row))
print('\n'.join(out))
