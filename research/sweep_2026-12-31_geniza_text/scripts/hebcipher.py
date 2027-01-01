#!/usr/bin/env python3
"""Look for simple letter ciphers in Hebrew-letter text, by program.
hebcipher.py TEXTDIR [--control]
Every run of >=MINL letters inside a line is scored (letters-with-spaces 4-gram model trained on the corpus itself) as written and
after each decoding. A hit = decoded text scores like real text and much better than the text as written."""
import sys,re,glob,math,random,collections,json,os
ABC='אבגדהוזחטיכלמנסעפצקרשת'; FIN=str.maketrans('ךםןףץ','כמנפצ'); N=22
def sw(pairs):
    d={}
    for a,b in pairs: d[a]=b; d[b]=a
    return {c:d.get(c,c) for c in ABC}
SYS={'atbash':dict(zip(ABC,ABC[::-1])),'albam':{c:ABC[(i+11)%22] for i,c in enumerate(ABC)},
 'atbah':sw(['אט','בח','גז','דו','יצ','כפ','לע','מס','קת','רש','הנ']),
 'aikbekar_next':None}
AY=['איק','בכר','גלש','דמת','הנ','וס','זע','חפ','טצ']
SYS['aikbekar_next']={g[i]:g[(i+1)%len(g)] for g in AY for i in range(len(g))}
SYS['aikbekar_prev']={g[(i+1)%len(g)]:g[i] for g in AY for i in range(len(g))}
SYS['ahas_beta']={**{c:'אבגדהוזחטיכלמנסעפצקרשת'['אבגדהוז'.find(c)+7] if c in 'אבגדהוז' else c for c in ABC}}
SYS['ahas_beta']=dict(zip(ABC,[ABC[i+7] if i<14 else (ABC[i-14] if i<21 else ABC[i]) for i in range(22)]))
SYS['ahas_beta_inv']={v:k for k,v in SYS['ahas_beta'].items()}
for k in (1,2,3,-1,-2,-3): SYS['shift%+d'%k]={c:ABC[(i+k)%22] for i,c in enumerate(ABC)}
def dec(s,name):
    if name=='rev_words': return ' '.join(w[::-1] for w in s.split())
    if name=='atbash_rev': return dec(dec(s,'atbash'),'rev_words')
    m=SYS[name]; return ''.join(m.get(c,c) for c in s)
NAMES=list(SYS)+['rev_words','atbash_rev']
INV={'atbash':'atbash','albam':'albam','atbah':'atbah','aikbekar_next':'aikbekar_prev','aikbekar_prev':'aikbekar_next','ahas_beta':'ahas_beta_inv','ahas_beta_inv':'ahas_beta','rev_words':'rev_words','atbash_rev':'atbash_rev'}
for k in (1,2,3): INV['shift%+d'%k]='shift%+d'%-k; INV['shift%+d'%-k]='shift%+d'%k
class LM:
    def __init__(s): s.c=[collections.Counter() for _ in range(5)]
    def add(s,t,w=1):
        t='  '+t+' '
        for n in range(1,5):
            for i in range(len(t)-n+1): s.c[n][t[i:i+n]]+=w
        s.c[0]['']+=w*len(t)
    def lp(s,t):
        t='  '+t+' '; r=0
        for i in range(3,len(t)):
            p=1/25
            for n in range(1,5):
                h=t[i-n+1:i]; d=s.c[n-1][h] if n>1 else s.c[0]['']
                if d>0: p=(s.c[n][h+t[i]]+4*p)/(d+4)
            r+=math.log(p)
        return r/max(1,len(t)-3)
def clean(l):
    l=re.sub(r'\([^)]*\)',' ',l.translate(FIN)); l=re.sub(r'[\[\]⟦⟧<>{}?!"״׳\'`|]','',l); l=re.sub('[֑-ׇ]','',l)
    return l
def load(d):
    out=[]
    for f in sorted(glob.glob(d+'/**/*.txt',recursive=True)):
        for n,l in enumerate(open(f,encoding='utf-8',errors='replace')):
            for seg in re.split(r'[^א-ת ]+',clean(l)):
                seg=' '.join(seg.split())
                if len(seg.replace(' ',''))>=6: out.append((f,n+1,seg))
    return out
def windows(seg,k=4):
    w=seg.split()
    if len(w)<=k: yield seg; return
    for i in range(0,len(w)-k+1): yield ' '.join(w[i:i+k])
if __name__=='__main__':
    D=load(sys.argv[1]); lm=LM(); seen=set()
    for f,n,s in D: 
        if s not in seen: lm.add(s); seen.add(s)
    print('segments',len(D),'letters',sum(len(s) for _,_,s in D),file=sys.stderr)
    if '--control' in sys.argv:
        random.seed(1); S=[w for _,_,s in random.sample(D,3000) for w in list(windows(s))[:1] if 8<=len(w.replace(' ',''))<=22][:1200]; ok=collections.Counter(); tot=collections.Counter()
        for i,s in enumerate(S):
            nm=NAMES[i%len(NAMES)]; e=dec(s,INV[nm]); 
            a=lm.lp(e); b=lm.lp(dec(e,nm)); tot[nm]+=1; ok[nm]+= (b-a>1.0 and b>-2.6)
        print({k:f'{ok[k]}/{tot[k]}' for k in NAMES}); sys.exit()
    H=[]
    for f,n,s in D:
        for w in windows(s):
            L=len(w.replace(' ',''))
            if L<6: continue
            a=lm.lp(w)
            if a>-2.7: continue
            for nm in NAMES:
                b=lm.lp(dec(w,nm))
                if b-a>1.0 and b>-2.6: H.append((round((b-a)*L,1),L,nm,round(a,2),round(b,2),f,n,w,dec(w,nm)))
    H.sort(reverse=True); best={}
    for h in H: best.setdefault((h[5],h[6]),h)
    for h in best.values(): print(*h,sep='\t')
