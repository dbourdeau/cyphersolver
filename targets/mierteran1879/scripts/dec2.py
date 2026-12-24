"""Decode transcription_v2.txt with a key (v2 notation: nn^ = group crossed by a pencil stroke, decoded;
[nn] = struck on the original, skipped; nn? = doubtful, decoded). usage: dec2.py KEY TRANS [section...]
Written 24 Dec 2026 for the escalation pass; dec.py (frozen with K1) is unchanged."""
import sys
from dec import load_key, load_trans
def dec_tok(t, k):
    if t.startswith('{'): return ' ' + t.strip('{}').upper() + ' '
    if t.startswith('[') or t.startswith('('): return ''
    if t == '=': return ' / '
    n = t.rstrip('^').rstrip('?')
    return k.get(n, '‹' + t + '›')
if __name__ == '__main__':
    k = load_key(sys.argv[1]); s = load_trans(sys.argv[2])
    for name in (sys.argv[3:] or s):
        print('==', name)
        for line in s[name]: print(''.join(dec_tok(t, k) for t in line))
