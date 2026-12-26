"""Mechanical decode: python3 decode.py KEY_3r-4r.tsv transcription_3r-4r.txt
First value of each label; nulls ('-') print as a middle dot; #14 prints 14; [x] and labels not in the key stay in brackets."""
import sys
K={}
for l in open(sys.argv[1],encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    f=l.rstrip('\n').split('\t'); K[f[0]]=f[1].split('|')[0]
def val(t):
    b=t if t in ('n_?',) else t.rstrip('?')
    if b.startswith('#'): return b[1:]
    if b in K: return '·' if K[b]=='-' else K[b]
    return '['+b.strip('[]')+']'
for l in open(sys.argv[2],encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    lab,_,t=l.partition(':'); print(lab+': '+' '.join(val(x) for x in t.split()))
