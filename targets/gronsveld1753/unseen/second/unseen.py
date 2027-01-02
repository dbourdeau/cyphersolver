"""Frozen reader and scorer, second freeze: table D stands until the first switch sign. ~ is read as ^. KEY=file in the environment takes another key.
python3 unseen.py read  COPY             what KEY.tsv gives, the table chosen where no switch stands, language score against 500 shuffles
python3 unseen.py score COPY CLEAR       placed agreement with the clear text, letter signs only, against 500 shuffled keys
Copy notation as in gronsveld1753/transcription.txt: 'label: signs'; "..." clear text; | end of a stretch; commas or spaces divide signs.
"""
import csv,os,re,sys,random,math,pathlib,collections,unicodedata
import numpy as np
H=pathlib.Path(__file__).resolve().parent
SW={'824^':'A',"348'":'B',"821'''":'C',"857''":'C'}
KEY=collections.defaultdict(dict)
for r in csv.DictReader(open(os.environ.get('KEY') or H/'KEY.tsv'),delimiter='\t'): KEY[r['table']][r['code']]=r['value']
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if c.isalpha() and ord(c)<128)
    return s.replace('ij','y').replace('j','i').replace('v','u')
LM=collections.Counter(); L2=collections.Counter()
_t=norm(re.sub(r'(?m)^#.*$','',(H/'corpus.txt').read_text()))
for i in range(len(_t)-2): LM[_t[i:i+3]]+=1; L2[_t[i:i+2]]+=1
def lm(s): return [math.log((LM[s[i:i+3]]+.1)/(L2[s[i:i+2]]+2.6)) for i in range(len(s)-2)]
def signs(f):
    """[(label, code, block)]; block grows at a switch and at a change between clear text and cipher"""
    out=[];b=0
    for l in open(f):
        l=l.replace('~','^'); m=re.match(r'(\S+): (.*)$',l)
        if not m or l[0]=='#': continue
        for t in re.findall(r'"[^"]*"|[^\s,<>]+',m[2]):
            if t[0]=='"' or t=='|': b+=1
            else: out.append((m[1],t,b))
    return out
def isletter(c): return c.isdigit() and int(c)<230
def runs(S,tab,K):
    """strings of neighbouring letter signs that have a value"""
    r=[];cur='';pb=None
    for (_,c,b),t in zip(S,tab):
        v=K[t].get(c) if isletter(c) and t in K else None
        if v is None or b!=pb:
            if cur: r.append(cur)
            cur=''
        if v is not None: cur+=norm(v)
        pb=b
    return r+[cur] if cur else r
def lang(S,tab,K):
    x=[p for s in runs(S,tab,K) for p in lm(s)]; return sum(x)/len(x) if x else -9
def shuffled(seed):
    rng=random.Random(seed);K={}
    for t in 'ABCD':
        v=list(KEY[t].items()); n=[(c,x) for c,x in v]; val=[x for _,x in n]; rng.shuffle(val); K[t]=dict(zip([c for c,_ in n],val))
    return K
def tables(S,K):
    """after a switch its table; before the first switch the one of A, B, C with the best language score"""
    tab=[];cur=None
    for _,c,_ in S: cur=SW.get(c,cur); tab.append(cur)
    n=sum(t is None for t in tab)
    tab=[t or 'D' for t in tab]
    return tab,n
def place(S,tab,K,text):
    """most letter signs that can stand on their value in order; a sign without agreement may take 0 to 4 letters, a word 0 to 16;
    where the letter itself has clear words between two stretches, any number of letters may be passed over"""
    m=len(text); f=np.zeros(m+1); cov=0; pb=None
    for (_,c,b),t in zip(S,tab):
        if b!=pb: f=np.maximum.accumulate(f); pb=b    # clear words of the letter lie between: any distance
        if c in SW: continue
        v=norm(K[t][c]) if isletter(c) and c in K.get(t,{}) else None
        w=4 if isletter(c) else 16
        g=f.copy()
        for d in range(1,w+1): g[d:]=np.maximum(g[d:],f[:-d])
        if v:
            cov+=1; k=len(v); hit=np.array([text.startswith(v,i) for i in range(m+1-k)])
            h=np.where(hit,f[:m+1-k]+1,-9); g[k:]=np.maximum(g[k:],h)
        f=g
    return int(f.max()),cov
def main():
    mode,S=sys.argv[1],signs(sys.argv[2])
    K0=dict(KEY); tab,head=tables(S,K0)
    let=[(c,t) for (_,c,_),t in zip(S,tab) if isletter(c)]; wd=[c for _,c,_ in S if not isletter(c) and c not in SW]
    print(f'{len(S)} signs, {len(set(c for _,c,_ in S))} different; letter signs {len(let)}, with a value in the table in force {sum(c in KEY[t] for c,t in let)}; '
          f'word signs {len(wd)}, with a value {sum(c in KEY["W"] for c in wd)}; switches {[c for _,c,_ in S if c in SW]}; signs before the first switch {head}, table chosen {tab[0] if head else "-"}')
    if mode=='read':
        for t in 'ABCD': print(f'  all letter signs in table {t}: {sum(c in KEY[t] for c,_ in let)} have a value, language {lang(S,[t]*len(S),K0):.3f}')
        r=lang(S,tab,K0); null=[]
        for s in range(500): K=shuffled(s); null.append(lang(S,tables(S,K)[0],K))
        print(f'language score {r:.3f}; 500 shuffled keys: mean {np.mean(null):.3f}, best {max(null):.3f}, at or above {sum(x>=r for x in null)}')
        last=None;o=[]
        for (l,c,_),t in zip(S,tab):
            if l!=last: o.append(f'\n{l}:'); last=l
            o.append('<'+SW[c]+'>' if c in SW else (KEY[t].get(c) if isletter(c) else '['+KEY['W'].get(c,c)+']') or f'({c})')
        print(' '.join(o))
    else:
        text=norm(re.sub(r'(?m)^#.*$','',open(sys.argv[3]).read()))
        for name,sel in [('all',None)]+[(t,t) for t in 'ABCD' if any(x==t for _,x in let)]:
            Kx=K0 if sel is None else {sel:KEY[sel]}
            a,c=place(S,tab,Kx,text); null=[]
            for s in range(500):
                K=shuffled(s); null.append(place(S,tab if not head else tables(S,K)[0] if sel is None else tab,K if sel is None else {sel:K[sel]},text)[0])
            print(f'table {name}: {a} of {c} letter signs placed; 500 shuffled keys: mean {np.mean(null):.1f}, most {max(null)}, at or above {sum(x>=a for x in null)}')
if __name__=='__main__': main()
