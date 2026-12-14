# Construit LEXIQUE.txt : mots (≥2 lettres, fréquence ≥2) de Douais 1897 (OCR archive.org) + clair du recto de Chauni.
import re,sys,unicodedata,collections
def n(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if c.isalpha() and ord(c)<128)
    return re.sub(r'([a-z])\1+',r'\1',s.replace('v','u').replace('j','i').replace('y','i'))
c=collections.Counter(n(w) for w in re.split(r"[\s'’\-]+",open(sys.argv[1],errors='ignore').read()))
rec=[]
for l in open(sys.argv[2]):
    if l.startswith('R'): rec+=re.findall(r'\{([^}]*)\}',l)
for w in re.split(r"[\s'’\-.]+",' '.join(rec)): c[n(w)]+=2
L=sorted(w for w,k in c.items() if len(w)>=2 and k>=2)
open('LEXIQUE.txt','w').write('\n'.join(L)+'\n'); print(len(L))
