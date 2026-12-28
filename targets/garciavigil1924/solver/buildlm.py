"""Spanish paragraphs of lang/corpora/es-gutenberg.txt (fetched by lang/corpora.py) -> es_clean.txt (letters a-z) and a
raw 4-gram table es4j.bin (not used by homo3); buildcond.py then makes the smoothed model es4i.bin that homo3 reads."""
import unicodedata, re, math, struct, sys
from array import array
import pathlib
src=pathlib.Path(__file__).resolve().parents[3]/'lang'/'corpora'/'es-gutenberg.txt'
t=open(src,encoding='utf-8',errors='ignore').read()
paras=re.split(r'\n\s*\n',t)
es=set('que de la el en y los las del se por con una para como pero mas su sus le lo al no es'.split())
en=set('the and of to that was his with he it you not for this which have'.split())
keep=[]
for p in paras:
    w=re.findall(r'[a-záéíóúñü]+',p.lower())
    if len(w)<8: continue
    a=sum(x in es for x in w); b=sum(x in en for x in w)
    if a>0.15*len(w) and b<0.02*len(w): keep.append(p)
txt=' '.join(keep)
txt=unicodedata.normalize('NFD',txt.lower()); txt=''.join(c for c in txt if 'a'<=c<='z')
open('es_clean.txt','w').write(txt)
print('chars',len(txt))
N=26**4; cnt=[0]*N
x=[ord(c)-97 for c in txt]
for i in range(len(x)-3): cnt[((x[i]*26+x[i+1])*26+x[i+2])*26+x[i+3]]+=1
tot=len(x)-3
# joint log prob with floor
arr=array('f',[math.log((c+0.01)/tot) if c>0 else math.log(0.5/tot)-2 for c in cnt])
open('es4j.bin','wb').write(arr.tobytes())
