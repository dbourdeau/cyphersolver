# usage: measure.py TABLE.tsv held_cipher.txt held_gloss.txt   (one run)
import sys,re,random,unicodedata
T={l.split('\t')[0]:l.split('\t')[1] for l in open(sys.argv[1]).read().splitlines()[1:]}
rows=[l.split('|',1)[1].split() for l in open(sys.argv[2]) if '|' in l and l[0]!='#']
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if c.isalpha() or c=='?')
    s=s.replace('j','i').replace('y','i').replace('v','u')
    return re.sub(r'(.)\1+',r'\1',s)
G=[norm(l.split('|',1)[1]) for l in open(sys.argv[3]) if '|' in l and l[0]!='#']
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def dec(t): return [norm(''.join('' if t.get(s)=='0' else t.get(s,'?') for s in r)) for r in rows]
def score(t):
    e=n=0
    for a,b in zip(dec(t),G): e+=lev(a,b); n+=max(len(a),len(b))
    return 1-e/n
assert len(rows)==len(G)
s=score(T); random.seed(20261222); ks=list(T); w=[]
for _ in range(200):
    v=[T[k] for k in ks]; random.shuffle(v); w.append(score(dict(zip(ks,v))))
print('score %.3f max control %.3f mean %.3f gap %.3f'%(s,max(w),sum(w)/200,s-max(w)))
print('VALIDATED' if s>=.85 and s-max(w)>=.30 else 'NOT VALIDATED')
print('unknown signs',sorted({x for r in rows for x in r if x not in T}))
for r in rows: print(' '.join(T.get(x,'?'+x) if T.get(x)!='0' else '.' for x in r))
