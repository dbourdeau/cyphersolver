# Italian character n-gram model from period-ish corpora (Guicciardini letters; Miscellanea di storia italiana 2)
import re,math,collections,unicodedata,pickle,os
from pathlib import Path
R=Path(__file__).resolve().parents[3]
# The two corpora are Internet Archive plain-text files, held outside this repository:
#   opereineditedif03guicgoog (Guicciardini, Opere inedite, vol. 9) and the 1863 Miscellanea di storia italiana, vol. 2.
# Set FILES to your local copies; R below is the root those paths are relative to.
FILES=['sources/raw/gonzaga1537_2026-11-16/round2/corpus/guicciardini_opere_inedite_vol9_opereineditedif03guicgoog_djvu.txt',
       'sources/raw/moronus_2026-11-23/print/miscellanea_storia_italiana_2_1863_djvu.txt']
def norm(txt):
    txt=unicodedata.normalize('NFD',txt.lower()); txt=''.join(c for c in txt if not unicodedata.combining(c))
    txt=txt.replace('j','i').replace('v','u').replace('k','c').replace('w','u').replace('y','i')
    txt=re.sub(r'-\s*\n\s*','',txt); txt=re.sub(r'[^a-z]+',' ',txt)
    return txt
def build(N=5):
    txt=' '.join(norm(open(R/f,errors='ignore').read()) for f in FILES)
    ng=[collections.Counter() for _ in range(N+1)]
    for n in range(1,N+1):
        for i in range(len(txt)-n+1): ng[n][txt[i:i+n]]+=1
    words=collections.Counter(txt.split())
    return txt,ng,words
class LM:
    def __init__(s,N=5):
        cache=Path(__file__).parent/f'lm{N}.pkl'
        if cache.exists(): s.ng,s.words,s.V=pickle.load(open(cache,'rb'))
        else:
            txt,s.ng,s.words=build(N); s.V=len(txt); pickle.dump((s.ng,s.words,s.V),open(cache,'wb'))
        s.N=N; s.c={}
    def lp(s,g):  # log P(last char | previous), g up to N chars
        r=s.c.get(g)
        if r is not None: return r
        p=1/27
        for n in range(1,len(g)+1):
            h=g[-n:]; ctx=h[:-1]; c=s.ng[n][h]; d=s.ng[n-1][ctx] if n>1 else s.V
            if d==0: break
            lam=d/(d+3.0)
            p=(1-lam)*p+lam*c/d
        r=math.log(p); s.c[g]=r; return r
    def score(s,text):  # text with spaces
        t=' '+text+' '; tot=0
        for i in range(1,len(t)):
            tot+=s.lp(t[max(0,i-s.N+1):i+1])
        return tot
