"""Latin sister of short_cipher_scan.py: Caesar shifts, atbash, reversed writing, next-letter vowels, on short inscriptions.
usage: python -X utf8 -I short_cipher_scan_latin.py out.txt xml_root...   (EpiDoc) or led.json of the Aeneas release"""
import sys,os,re,math,random,html,unicodedata
from collections import Counter
outp,*roots=sys.argv[1:]
A='abcdefghiklmnopqrstuxyz'
def low(t):
    t=unicodedata.normalize('NFD',t.lower().replace('j','i').replace('v','u').replace('w','u'))
    return ''.join(c for c in t if not unicodedata.combining(c))
T=[];seen=set()
for r in roots:
    if r.endswith('led.json'):   # Latin set of the Aeneas release (EDR, EDH and EDCS; CC BY and CC BY-SA)
        import json
        for j in json.load(open(r,encoding='utf8')):
            t=j['text']; w=low(re.sub(r'[\[\]()<>{}]','',re.sub('[-#]+',' # ',t)))
            c=re.sub(r'\([^()]*\)','',t); c=re.sub(r'\[[^\]]*\]|[-#]+','#',c); c=re.sub(r'[^a-z#]','',low(c)); k=re.sub(r'[^a-z]','',w)
            if len(k)<6 or k in seen: continue
            seen.add(k); T.append(('led/%s %s'%(j['id'],(j.get('metadata') or j.get('region_sub') or '')[:80]),re.findall('[a-z]+',w),[p for p in c.split('#') if p]))
    for d,_,fs in os.walk(r):
        for f in fs:
            if not f.endswith('.xml'): continue
            b=open(os.path.join(d,f),encoding='utf8',errors='replace').read()
            m=re.search(r'<div[^>]*type="edition"[^>]*>(.*?)</div>\s*(?=<div[^>]*type="(?:app|trans|comm|bibl)|</body)',b,re.S)
            if not m: continue
            e=re.sub(r'<(reg|corr|rdg|note)\b.*?</\1>|<!--.*?-->|<desc>.*?</desc>','',m.group(1),flags=re.S)
            w=re.sub(r'<gap[^>]*>',' # ',e); w=re.sub(r'<lb[^>]*break="no"[^>]*>','',w); w=re.sub(r'<lb[^>]*>',' ',w); w=low(html.unescape(re.sub(r'<[^>]+>','',w)))
            if len(re.findall('[a-z]',w))<6: continue
            c=re.sub(r'<ex\b.*?</ex>','',e,flags=re.S); c=re.sub(r'<gap[^>]*>|<supplied.*?</supplied>','#',c,flags=re.S); c=low(html.unescape(re.sub(r'<[^>]+>','',c)))
            c=re.sub(r'[^a-z#]','',c); k=re.sub(r'[^a-z]','',w)
            if k in seen: continue
            seen.add(k); T.append((os.path.basename(r)+'/'+f,re.findall('[a-z]+',w),[p for p in c.split('#') if p]))
print('texts',len(T),Counter(t[0].split('/')[0] for t in T),flush=True)
C=Counter(w for t in T for w in set(t[1])); L=Counter(len(w) for w,c in C.items() if len(w)>=4 and c>=2)
W={w:len(w)*1.2-math.log10(L[len(w)]) for w,c in C.items() if 4<=len(w)<=14 and c>=2}
c3=Counter();c2=Counter()
for t in T:
    s=''.join(t[1])
    for k in range(len(s)-2): c3[s[k:k+3]]+=1;c2[s[k:k+2]]+=1
def lm(s): return sum(math.log((c3[s[k:k+3]]+.05)/(c2[s[k:k+2]]+1.2)) for k in range(len(s)-2))/max(1,len(s)-2)
def dp(s):
    n=len(s);best=[0]*(n+1);bk=[None]*(n+1)
    for i in range(1,n+1):
        best[i]=best[i-1]
        for k in range(4,min(14,i)+1):
            v=W.get(s[i-k:i])
            if v and best[i-k]+v>best[i]: best[i]=best[i-k]+v;bk[i]=k
    i=n;sp=[]
    while i>0:
        if bk[i]: sp.append((i-bk[i],i));i-=bk[i]
        else: i-=1
    return best[n],sp[::-1]
def rec(p): return str.maketrans({**{a:b for a,b in p},**{b:a for a,b in p}})
SY={'reversed':None,'atbash':rec([A[i]+A[22-i] for i in range(11)]),'next-letter vowels':str.maketrans('bfkpx','aeiou')}
for k in (1,2,3,4,-1,-2,-3,-4): SY['shift%+d'%k]=str.maketrans({c:A[(i+k)%23] for i,c in enumerate(A)})
random.seed(5)
for j in range(6):
    p=list(A);random.shuffle(p);SY['control%d'%j]=rec([p[2*i]+p[2*i+1] for i in range(11)])
def good(u,v,y,sc,sp):
    if sc-v>=3 and sum(b-a for a,b in sp)>=.35*len(u): return True
    return len(u)>=9 and sc-v>=1 and lm(y)>-2.45 and lm(y)-lm(u)>1.2
hits=[];nu=0
for i,_,ps in T:
    U=[]
    for p in ps:
        if len(p)<7: continue
        v,sp=dp(p)
        if sum(b-a for a,b in sp)<.5*len(p): U.append((p,v))
        last=0
        for a,b in sp+[(len(p),len(p))]:
            if a-last>=8 and (last,a)!=(0,len(p)): U.append((p[last:a],0))
            last=b
    for u,v in U:
        nu+=1
        for n,m in SY.items():
            y=u[::-1] if m is None else u.translate(m); sc,sp=dp(y)
            if good(u,v,y,sc,sp): hits.append((sc-v,sum(b-a for a,b in sp)/len(u),n,i,u,y,' '.join(y[a:b] for a,b in sp)))
hits.sort(reverse=True); print('units',nu,'hits',Counter(h[2] for h in hits))
with open(outp,'w',encoding='utf8') as fo:
    for h in hits: fo.write('%.1f\t%.2f\t'%h[:2]+'\t'.join(h[2:])+'\n')
pool=[p for t in T for p in t[2] if 12<=len(p)<=24]; ok=0; enc=SY['shift+3'];de=SY['shift-3']
for _ in range(500):
    p=random.choice(pool);c=p.translate(enc);y=c.translate(de);ok+=good(c,dp(c)[0],y,*dp(y))
print('real texts of 12-24 letters put in a Caesar shift and recovered:',ok,'of 500')
