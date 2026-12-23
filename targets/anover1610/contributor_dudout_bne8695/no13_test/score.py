"""python3 score.py KEY.tsv CIPHER.txt CLEAR.txt : one letter against its clear leaf.
IN PLACE = share of valued groups whose value falls in place in the clear leaf (aligner of contributor_dudout_bne8695/score.py, unchanged).
COVERAGE = share of groups with a value. SIMILARITY = 1 - Levenshtein/longest on the normalised strings. 200 shuffled keys, seed 1609."""
import re,random,sys,unicodedata
def norm(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ñ','n')) if not unicodedata.combining(c))
    s=re.sub(r'[^a-z]','',s).replace('v','u').replace('b','u').replace('y','i').replace('j','i').replace('z','c').replace('x','j').replace('h','')
    return re.sub(r'(.)\1',r'\1',s)
def load_key(f):
    k={}
    for l in open(f,encoding='utf8'):
        if l.startswith('#') or l.startswith('group'): continue
        p=l.rstrip('\n').split('\t'); k[p[0]]=norm(p[1]) if 'nula' not in p[1] else ''
    return k
alias={'d':'δ'}
def groups(f):
    g=[]
    for l in open(f,encoding='utf8'):
        if l[0]=='#': continue
        l=re.sub('<[^>]*>','',l)
        g+=[t for t in l.split()[1:] if t not in('...','/','.',',')]
    return [t for t in g if t[-1] not in '~_?']      # loops, T marks, underlines = nulls (folder README); ? = not read
def val(t,tab): return tab.get(alias.get(t,t))
def align(gs,pt,tab):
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
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        c=[i]
        for j,y in enumerate(b,1): c.append(min(p[j]+1,c[-1]+1,p[j-1]+(x!=y)))
        p=c
    return p[-1]
def dec(gs,tab): return re.sub(r'(.)\1',r'\1',''.join(val(t,tab) or '' for t in gs))
def sim(a,b): return 1-lev(a,b)/max(len(a),len(b),1)
def inplace(gs,pt,tab):
    a=align(gs,pt,tab); h=sum(x[2] is True for x in a); t=sum(x[2] is not None for x in a); return h,t,a
if __name__=='__main__':
    key=load_key(sys.argv[1]); gs=groups(sys.argv[2])
    pt=norm(re.sub(r'\[\.\.\.\]|<[^>]*>','',''.join(l for l in open(sys.argv[3],encoding='utf8') if l[0]!='#')))
    h,t,a=inplace(gs,pt,key); cov=sum(val(g,key) is not None for g in gs)/len(gs); s=sim(dec(gs,key),pt)
    rnd=random.Random(1609); ks=list(key); bi=bs=0
    for _ in range(200):
        v=[key[k] for k in ks]; rnd.shuffle(v); tab=dict(zip(ks,v))
        x,y,_a=inplace(gs,pt,tab); bi=max(bi,x/y); bs=max(bs,sim(dec(gs,tab),pt))
    print('groups',len(gs),'coverage %.3f'%cov,'in place %d of %d = %.3f'%(h,t,h/t),'similarity %.3f'%s,'; best of 200 shuffled: in place %.3f, similarity %.3f'%(bi,bs))
    print('PASS' if cov>=.85 and h/t>=.90 and s>=.70 and h/t>=bi+.20 and s>=bs+.20 else 'FAIL')
    print(' '.join(f"{g}={x or '0'}{'' if ok else ('!' if ok is False else '?')}" for g,x,ok in a))
