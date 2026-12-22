"""Décode une transcription (format T-9925.txt) avec une clé TSV. usage: dec.py KEY TRANS [section...]"""
import sys,re
def load_key(p):
    k={}
    for l in open(p,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        n,v=l.rstrip('\n').split('\t')[:2]; k[n]=v
    return k
def load_trans(p):
    secs={};cur=None
    for l in open(p,encoding='utf-8'):
        l=l.split('#')[0].rstrip()
        if l.startswith('@'): cur=l[1:].split()[0]; secs[cur]=[]; continue
        if cur and l.strip(): secs[cur].append(l.split())
    return secs
def dec_tok(t,k):
    if t.startswith('{'): return ' '+t.strip('{}').upper()+' '
    if t.startswith('[') : return ''
    if t in ('=',): return ' / '
    if t.startswith('('): return ''
    n=t.rstrip('?')
    return k.get(n,'‹'+t+'›')
if __name__=='__main__':
    k=load_key(sys.argv[1]); s=load_trans(sys.argv[2])
    for name in (sys.argv[3:] or s):
        print('==',name)
        for line in s[name]: print(''.join(dec_tok(t,k) for t in line))
