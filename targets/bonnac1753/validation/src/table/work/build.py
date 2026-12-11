import re,unicodedata,difflib,collections,sys
from lib import *
DISP=['N59','N60','N62']
m={k:v for k,v in loadmap().items() if '?' not in k}
NUL=set('643 72 140 94 108 1001 589 1008 163 182 283 838 1037 574 18 227'.split())
for k in NUL: m[k]=''
FLAG=set('588 463 997 920 1122 248 190 487 1061 1090 856 835 444'.split())
ZONES={'N59':[(0,6),(1805,9999)],'N60':[(401,9999)],'N62':[(0,4),(491,9999)]}
PUNCT={'.'}
def norm(s):
    s=unicodedata.normalize('NFD',s.lower())
    return ''.join(c for c in s if 'a'<=c<='z')
def clair(n):
    ws=[]
    for l in open(f'{D}/CLAIR-{n}.txt',encoding='utf8'):
        l=l.strip()
        if not l or l.startswith('#'): continue
        l=l.replace('S: M: T: Chr:','Sa Majesté').replace('Sa Majesté T: Chr:','Sa Majesté')
        l=re.sub(r'Mons\.r|M\.r','Monsr',l); l=l.replace('S.r','Sieur').replace('1717.','mil sept cent dix sept')
        l=l.replace('[?','').replace(']','')
        ws+=l.split()
    # rejoin hyphenated
    out=[]
    for w in ws:
        if out and out[-1].endswith('='): out[-1]=out[-1][:-1]+w
        else: out.append(w)
    return out
fixes=collections.defaultdict(dict)
for l in open('fix.txt',encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    a=l.split(None,4); fixes[a[0]][(a[2])]=fixes[a[0]].get(a[2],[])+[(int(a[1]),a[3],a[4].strip())]
def load(n):
    T=toks(n); res=[]
    used=set()
    fx={}
    for lu,lst in fixes[n].items():
        for (i,corr,why) in lst:
            cand=[j for j in range(max(0,i-4),min(len(T),i+5)) if T[j][0]==lu and j not in fx]
            j=min(cand,key=lambda j:abs(j-i)); fx[j]=(corr,why)
    for i,(t,li) in enumerate(T):
        zone=any(a<=i<=b for a,b in ZONES[n])
        corr,why=fx.get(i,(None,None))
        eff=corr if corr and corr not in('?','RECLAME') else t
        val=None
        if zone: kind='zone'
        elif corr=='RECLAME': kind='reclame'
        elif corr=='?':
            kind='fixq'; val=re.search(r'valeur (\w+)',why).group(1)
        elif eff in m:
            val=m[eff]; kind='nul' if eff in NUL else ('fix' if corr else 'ok')
        else: kind='unk'
        res.append(dict(i=i,t=t,li=li,eff=eff,val=val,kind=kind,why=why))
    return res
def align(n,R):
    W=clair(n)
    cs='';cw=[]
    for wi,w in enumerate(W):
        x=norm(w); cs+=x; cw+=[wi]*len(x)
    ds='';spans=[]
    for r in R:
        x=norm(r['val']) if r['val'] and r['kind'] in('ok','fix','fixq') else ''
        spans.append((len(ds),len(ds)+len(x))); ds+=x
    sm=difflib.SequenceMatcher(None,ds,cs,autojunk=False)
    mp=[None]*len(ds)
    for a,b,k in sm.get_matching_blocks():
        for j in range(k): mp[a+j]=b+j
    # interpolation for unmatched
    last=0; est=[0]*len(ds)
    nxt=[None]*len(ds); p=None
    for j in range(len(ds)-1,-1,-1):
        if mp[j] is not None: p=mp[j]
        nxt[j]=p
    for j in range(len(ds)):
        if mp[j] is not None: last=mp[j]; est[j]=last
        else: est[j]=last
    for r,(a,b) in zip(R,spans):
        if b>a:
            hit=[mp[j] for j in range(a,b) if mp[j] is not None]
            r['match']=len(hit)/(b-a)
            pos=hit if hit else [est[a]]
            ws=sorted(set(cw[min(p,len(cw)-1)] for p in pos))
            r['words']=' '.join(W[w] for w in range(ws[0],ws[-1]+1)) if ws[-1]-ws[0]<4 else W[ws[0]]
        else:
            r['match']=None; r['words']=''
    tot=sum(1 for x in mp if x is not None)
    return tot/len(ds), tot/len(cs)
ALL={}
for n in DISP:
    R=load(n); ALL[n]=(R,align(n,R))
if __name__=='__main__':
    for n in DISP:
        R,(a,b)=ALL[n]; print(n,len(R),'lettres décodées retrouvées dans le clair %.3f ; lettres du clair couvertes %.3f'%(a,b))
    # low match per code
    st=collections.defaultdict(list)
    for n in DISP:
        for r in ALL[n][0]:
            if r['match'] is not None: st[r['eff']].append((r['match'],n,r['i'],r['words']))
    for k,v in sorted(st.items(),key=lambda kv:sum(x[0] for x in kv[1])/len(kv[1])):
        avg=sum(x[0] for x in v)/len(v)
        if avg<0.67: print(k,repr(m[k]),len(v),'%.2f'%avg,[(n,i,w) for mm,n,i,w in v if mm<0.6][:5])
