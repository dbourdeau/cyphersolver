"""Do the values that key.tsv had before this folder fall in place in the clear leaves of ff. 40 and 13? Alignment group -> segment, 200 shuffled tables.
Run from the repository root: python3 targets/anover1610/contributor_dudout_bne8695/score.py f40   (or f13). Standard library only."""
import pathlib,re,random,sys,unicodedata
H=pathlib.Path(__file__).resolve().parent; F=sys.argv[1]
def norm(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ñ','n')) if not unicodedata.combining(c))
    s=re.sub(r'[^a-z]','',s).replace('v','u').replace('b','u').replace('y','i').replace('j','i').replace('z','c').replace('x','j').replace('h','')
    return re.sub(r'(.)\1',r'\1',s)
key={}
for l in open(H.parent/'key.tsv',encoding='utf8'):
    if l.startswith('# Added 23 Dec 2026'): break
    if l.startswith('#') or l.startswith('group'): continue
    p=l.rstrip('\n').split('\t'); key[p[0]]=(p[1],p[2])
alias={'d':'δ','je':'je','ji':'ji','ju':'ju','ja':'ja'}
C={};cur=None
for l in open(H/(F+'_cipher.txt'),encoding='utf8'):
    if l[0]=='#': continue
    l=re.sub('<[^>]*>','',l); p=l.split(); C.setdefault(p[0][0],[]).extend(t for t in p[1:] if t!='...')
P={l[0]:norm(l[2:]) for l in open(H/(F+'_clear.txt'),encoding='utf8') if l[0]!='#'}
marked=lambda t: t[-1] in '~_#' or t.endswith('+')
def val(t,tab):
    t=alias.get(t,t)
    if t in tab and tab[t][0] not in('∅ (nula)',): return norm(tab[t][0])
    return None
def align(gs,pt,tab):
    # states: position in pt. known group: match exactly (1), or miss (0, takes 0..4 letters); unknown: 0..14 letters, tiny penalty by length
    INF=-1e9;n=len(pt);S=[INF]*(n+1);S[0]=0;bk=[]
    for g in gs:
        v=val(g,tab);T=[INF]*(n+1);b=[None]*(n+1)
        for i in range(n+1):
            if S[i]==INF: continue
            if v is not None:
                if v=='':
                    if S[i]>T[i]:T[i]=S[i];b[i]=(i,None)
                    continue
                if pt.startswith(v,i) or (i and v[0]==pt[i-1] and pt.startswith(v[1:],i)):
                    L=len(v) if pt.startswith(v,i) else len(v)-1
                    if S[i]+1>T[i+L]:T[i+L]=S[i]+1;b[i+L]=(i,True)
                for L in range(0,5):
                    if i+L<=n and S[i]-.02*L-.05>T[i+L]:T[i+L]=S[i]-.02*L-.05;b[i+L]=(i,False)
            else:
                for L in range(0,15):
                    if i+L<=n and S[i]-.01*L>T[i+L]:T[i+L]=S[i]-.01*L;b[i+L]=(i,None)
        S=T;bk.append(b)
    j=n;out=[]
    for g,b in zip(reversed(gs),reversed(bk)):
        i,ok=b[j];out.append((g,pt[i:j],ok));j=i
    return out[::-1]
def run(tab,show=False):
    h=t=u=0
    for k in C:
        a=align(C[k],P[k],tab)
        if show: print(k,' '.join(f"{g}={s or '0'}{'' if ok else ('!' if ok is False else '?')}" for g,s,ok in a))
        h+=sum(x[2] is True for x in a);t+=sum(x[2] is not None for x in a);u+=sum(x[2] is None for x in a)
    return h,t,u
if __name__=='__main__':
    h,t,u=run(key,True);print('hits',h,'of',t,'valued groups =',round(h/t,3),'; groups without value',u)
    random.seed(1610);ks=list(key);best=0
    for _ in range(200):
        vs=[key[k] for k in ks];random.shuffle(vs);a,b,_x=run(dict(zip(ks,vs)));best=max(best,a/b)
    print('best of 200 shuffled',round(best,3))
