"""Word counts of readers A, B and of their consensus (certain only if certain for both and same word). Rates truncated."""
import re,pathlib,difflib,unicodedata
H=pathlib.Path(__file__).resolve().parent.parent
W=re.compile(r'§?(?:‹[^›]*›|\{[^}]*\}|\[[^\]]*\])\S*|\S+')
def words(f):
    o=[]
    for l in open(f,encoding='utf-8'):
        if '\t' not in l: continue
        b=re.sub(r'<[^>]*>','',l.rstrip('\n').split('\t',1)[1])
        for w in W.findall(b):
            n=unicodedata.normalize('NFD',re.sub(r'[§{}\[\]‹›?.,;:/]','',w).lower()); n=''.join(c for c in n if c.isalnum()).replace('v','u').replace('y','i').replace('j','i')
            if not n and '‹' not in w: continue
            g='N' if '‹' in w else 'R' if '[' in w else 'P' if '{' in w or w.startswith('§') else 'S'
            o.append((g,w.startswith('§'),n or w))
    return o
R={'S':0,'P':1,'R':2,'N':3}
def cons(a,b):
    sm=difflib.SequenceMatcher(None,[x[2] for x in a],[x[2] for x in b],False); mt={}; out=[]
    for i,j,n in sm.get_matching_blocks():
        for k in range(n): mt[i+k]=j+k
    for i,x in enumerate(a):
        if i in mt: y=b[mt[i]]; g=max(x[0],y[0],key=R.get)
        else: g='P' if x[0]=='S' else x[0]
        out.append((g,x[1],x[2]))
    return out,sm.ratio()
T=lambda a,b:f'{int(1000*a/max(1,b))/10} %'
def fmt(ws):
    c={k:sum(x[0]==k for x in ws) for k in 'SPRN'}; n=len(ws); nc=[x for x in ws if not x[1]]; s=sum(x[0]=='S' for x in nc)
    return f"words {n}: certain {c['S']} ({T(c['S'],n)}) probable {c['P']} restored {c['R']} not read {c['N']} | code words {n-len(nc)} | without code words {s}/{len(nc)} ({T(s,len(nc))})"
G={'1418,9 whole (images 1-5)':['9-1','9-2','9-3','9-4','9-5'],'1418,9 held-out images 2-5':['9-2','9-3','9-4','9-5'],'1418,10 whole (images 1-2)':['10-1','10-2'],'1418,10 held-out image 2':['10-2'],'1418,14 cipher part = held-out images 2-3':['14-2','14-3']}
for nm,ps in (G.items() if __name__=="__main__" else ()):
    A=[w for p in ps for w in words(H/f'reading/A/{p}.txt')]; B=[w for p in ps for w in words(H/f'reading/B/{p}.txt')]; C,r=cons(A,B)
    print(nm); print('  A        ',fmt(A)); print('  B        ',fmt(B)); print(f'  consensus (alignment {r:.2f})',fmt(C))
