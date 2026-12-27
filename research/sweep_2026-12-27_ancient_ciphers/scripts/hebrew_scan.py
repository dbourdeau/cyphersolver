"""Atbash, albam, shifts and reversed writing on the Hebrew and Aramaic texts of the IIP corpus, by a word list from the corpus and the Hebrew Bible.
usage: python -X utf8 -I hebrew_scan.py iip-texts_dir [lexicon_or_text_file ...]"""
import os,re,html,random,sys
from collections import Counter
A='אבגדהוזחטיכלמנסעפצקרשת'; F=str.maketrans('ךםןףץ','כמנפצ'); T=[]
for d,_,fs in os.walk(sys.argv[1]):
    for f in fs:
        if not f.endswith('.xml'): continue
        s=open(os.path.join(d,f),encoding='utf8',errors='replace').read()
        m=re.search(r'type="edition"[^>]*>(.*?)</div>',s,re.S)
        if not m: continue
        t=re.sub(r'<gap[^>]*>',' # ',m.group(1)); t=re.sub(r'<lb[^>]*break="no"[^>]*>','',t); t=html.unescape(re.sub('<[^>]+>','',re.sub('<lb[^>]*>',' ',t))).translate(F)
        w=re.findall('[א-ת]+',t)
        if sum(map(len,w))>=5: T.append((f,w))
C=Counter(w for f,ws in T for w in set(ws)); W={w for w,c in C.items() if c>=2 and len(w)>=3}; X=Counter()
for p in sys.argv[2:]: X.update(re.findall('[א-ת]+',re.sub('[\u0591-\u05c7]','',open(p,encoding='utf8',errors='replace').read()).translate(F)))
W|={w for w,c in X.items() if c>=5 and len(w)>=3}
print('texts',len(T),'words',len(W))
def rec(p): return str.maketrans({**{a:b for a,b in p},**{b:a for a,b in p}})
SY={'atbash':rec([A[i]+A[21-i] for i in range(11)]),'albam':rec([A[i]+A[i+11] for i in range(11)]),'reversed':None}
for k in(1,-1,2,-2,3,-3): SY['shift%+d'%k]=str.maketrans({c:A[(i+k)%22] for i,c in enumerate(A)})
random.seed(1)
for j in range(6):
    p=list(A);random.shuffle(p);SY['control%d'%j]=rec([p[2*i]+p[2*i+1] for i in range(11)])
def sc(ws): return sum(len(w)-2 for w in ws if w in W)/max(1,sum(len(w)-2 for w in ws))
H=[];cnt=Counter();ok=n0=0
for f,ws in T:
    un=[w for w in ws if len(w)>=3]
    if sum(map(len,un))<7: continue
    b=sc(un); n0+=1; e=[w.translate(SY['atbash']) for w in un]; ok+=b-sc(e)>=.5
    for n,m in SY.items():
        d=[(w[::-1] if m is None else w.translate(m)) for w in un]
        if sc(d)-b>=.5: H.append((round(sc(d)-b,2),n,f,' '.join(un)[:90],' '.join(d)[:90])); cnt[n]+=1
print('tested',n0,'hits',cnt,'| control: put in atbash and recovered',ok,'of',n0); H.sort(reverse=True)
for h in H[:60]: print(h)
