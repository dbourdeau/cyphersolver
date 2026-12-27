#!/usr/bin/env python3
"""Apply key.tsv to transcription.txt. Clear text in [ ] is kept; '?' = sign not legible; a sign with no value prints '?'.
python3 decode.py          -> prints the decryption
python3 decode.py --check  -> compares with decryption.txt, exit 1 on any difference"""
import sys, re, os
H = os.path.dirname(os.path.abspath(__file__))
K = {}
for l in open(os.path.join(H, 'key.tsv')).read().splitlines()[1:]:
    s, v, _ = l.split('\t'); K[s] = v.rstrip('?') if v.endswith('?') and len(v) > 1 else v
out = []
for line in open(os.path.join(H, 'transcription.txt')):
    if line.startswith('#') or not line.strip(): continue
    tag, body = line.split(':', 1)
    parts = re.split(r'(\[[^\]]*\])', body)
    res = []
    for p in parts:
        if p.startswith('['): res.append(p); continue
        words = [w.split() for w in p.split('/')]
        res.append(' / '.join(''.join(K.get(t, '?') for t in w) for w in words if w))
    out.append(tag + ': ' + ' '.join(r.strip() for r in res if r.strip()))
text = '\n'.join(out) + '\n'
if '--check' in sys.argv:
    ok = open(os.path.join(H, 'decryption.txt')).read() == text
    print('decode.py --check:', 'identical' if ok else 'DIFFERENT'); sys.exit(0 if ok else 1)
sys.stdout.write(text)
