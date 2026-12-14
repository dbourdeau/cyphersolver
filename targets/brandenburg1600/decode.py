#!/usr/bin/env python3
"""Decode a sign transcription of LAV NRW Juelich-Berg II 4978 (Joachim Friedrich of Brandenburg, c. 1598/1603) with key.tsv.
Usage: python decode.py texts/ps4978_signs.txt > texts/ps4978_decryption.txt
Output, one line per manuscript line: letters run together; word signs and codes as [word]; a sign with two values as (a|b);
a sign with no value as <code>; marks and nulls as a middle dot. The output is the unedited result of the key."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
def load_key(path=os.path.join(HERE, 'key.tsv')):
    key = {}
    for ln in open(path, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln or ln.startswith('# ') or ln.startswith('code\t'): continue
        f = ln.split('\t'); key[f[0]] = (f[1], f[2])
    return key
def decode_line(codes, key):
    out = []
    for c in codes.split():
        kind, val = key.get(c, ('letter', '?'))
        if kind == 'mark': out.append('·')
        elif val == '?': out.append('<%s>' % c)
        elif kind in ('word', 'code'): out.append(' [%s] ' % val)
        elif '|' in val: out.append('(%s)' % val)
        else: out.append(val)
    return ' '.join(''.join(out).split())
if __name__ == '__main__':
    key = load_key()
    for ln in open(sys.argv[1], encoding='utf-8'):
        if not ln.strip() or ln.startswith('#'): continue
        lid, codes = ln.rstrip('\n').split('\t')
        print('%s\t%s' % (lid, decode_line(codes, key)))
