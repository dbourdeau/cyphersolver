"""Mechanical preparation of the frozen cipher copies for measure3.py and the decoder: ij-shaped y (written with two dots) becomes y,
the marginal letters a) b) c) d) that point to the clear are dropped. Nothing else changes.
usage: python3 prepare_cipher.py in.txt out.txt"""
import re,sys,unicodedata
o=[]
for l in unicodedata.normalize('NFC',open(sys.argv[1],encoding='utf8').read()).split('\n'):
    if not l.startswith('##'): l=re.sub(r'^\s*[a-z]\)\s*','',l); l=re.sub(r'\{[^}]*\}|[^{]+',lambda m:m[0] if m[0][0]=='{' else m[0].replace('ÿ','y'),l)
    o.append(l)
open(sys.argv[2],'w',encoding='utf8').write('\n'.join(o))
