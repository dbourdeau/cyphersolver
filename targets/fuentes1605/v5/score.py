"""python3 score.py V5 : key.tsv applied to transcriptions/V5_cipher.txt against V5_clear.txt; 200 shuffled keys."""
import re,random,sys
def norm(s):
    s=s.lower()
    for a,b in(('ñ','n'),('ç','z')): s=s.replace(a,b)
    s=s.replace('v','u').replace('b','u').replace('y','i').replace('j','i').replace('h','')
    s=re.sub(r'c(?=[ei])','z',s); s=re.sub(r'[^a-z0-9]','',s)
    return re.sub(r'(.)\1',r'\1',s)
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        c=[i]
        for j,y in enumerate(b,1): c.append(min(p[j]+1,c[-1]+1,p[j-1]+(x!=y)))
        p=c
    return p[-1]
def sim(a,b): return 1-lev(a,b)/max(len(a),len(b),1)
key={l.split('\t')[0]:l.split('\t')[1] for l in open('key.tsv') if not l.startswith('group')}
def look(t,k): return k.get(t) or (k.get(t[:-1]) if t.endswith(':') else None)
def dec(toks,k): return ''.join(look(t,k) or '' for t in toks)
n=sys.argv[1]
toks=[t for t in open(f'transcriptions/{n}_cipher.txt').read().split() if t not in('/','?') and t[-1] not in '^@']
ref=norm(open(f'transcriptions/{n}_clear.txt').read())
s=sim(norm(dec(toks,key)),ref); cov=sum(look(t,key) is not None for t in toks)/len(toks)
rnd=random.Random(20261223); w=[]
ks=list(key)
for _ in range(200):
    v=[key[k] for k in ks]; rnd.shuffle(v); w.append(sim(norm(dec(toks,dict(zip(ks,v)))),ref))
w.sort()
print(n,'groups',len(toks),'coverage %.3f'%cov,'similarity %.3f'%s,'shuffled: median %.3f best %.3f'%(w[100],w[-1]))
print('PASS' if cov>=.90 and s>=.80 and s>=w[-1]+.20 else 'FAIL')
print('without value:',[t for t in toks if look(t,key) is None])
print(' '.join(look(t,key) or '['+t+']' for t in toks))
