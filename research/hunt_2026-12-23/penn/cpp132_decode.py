"""Shift of one in a 23-letter Latin alphabet (a..i k..u x y z): each cipher letter is the next letter. Run: python cpp132_decode.py"""
from pathlib import Path
A='abcdefghiklmnopqrstuxyz'; D={A[(i+1)%23]:A[i] for i in range(23)}; D['j']='h'
for l in (Path(__file__).parent/'cpp132_f76_cipher.txt').read_text(encoding='utf8').splitlines():
    if l.startswith('#'): continue
    n,t=l.split(' ',1); print(n,' '.join(w if w in('xj','iiij','iij','xxviij','vij','fx') and n!='76r.3' or w in('iiij',) else ''.join(D.get(c,c) for c in w.lower()) for w in t.split()))
