"""Decode heemskerck1683.txt with the final key and measure it against a word list of old Dutch prose
(lang/corpora nl-1600-prose; folder as argument), with 1000 shuffled keys as control."""
import re,random,sys,os,collections
H=os.path.dirname(os.path.abspath(__file__))
B='a6-7 b8-9 c10-11 d12-13 e14-17 f18-21 g22-25 h26-29 i30-33 k34-37 l38-41 m42-45 n46-49 o50-53 p54-56 q57-59 r60-62 s63-65 t66-67 u68-71 w72-75 x76-79 y80-83 z84-85'
K={n:b[0] for b in B.split() for n in range(int(b[1:].split('-')[0]),int(b.split('-')[1])+1)}
t='\n'.join(l for l in open(H+'/heemskerck1683.txt',encoding='utf8').read().split('\n') if not l.startswith('#'))
t=re.sub(r'\.?/\n',lambda m:'.' if m.group(0)[0]=='.' else ',',re.sub(r'\{([^}]*)\}',lambda m:',{'+m.group(1).replace(',',';')+'},',t))
W=[]; out=[]
for w in t.split(','):
    w=w.strip()
    if '{' in w: out.append('['+w.strip('{}').strip()+']'); continue
    n=[int(x) for x in re.findall(r'\d+',w)]
    if n: W.append(n); out.append(''.join(K[x] for x in n))
print(' '.join(out)); print('numbers',sum(map(len,W)),'words',len(W))
c=re.sub(r'[^a-z]+',' ',open(sys.argv[1]+'/nl-1600-prose.txt',encoding='utf8').read().lower().replace('j','i').replace('v','u').replace('ÿ','y')).split()
V={w for w,n in collections.Counter(c).items() if n>1 and len(w)>1}
L=[w for w in W if len(w)>=4]
def hit(k): return sum(''.join(k[x] for x in w) in V for w in L)/len(L)
print('words of 4+ letters',len(L),'in list',round(hit(K),3))
print('not in list:',' '.join(''.join(K[x] for x in w) for w in L if ''.join(K[x] for x in w) not in V))
r=random.Random(1); S=sorted(K); R=[]
for _ in range(1000):
    v=[K[s] for s in S]; r.shuffle(v); R.append(hit(dict(zip(S,v))))
print('shuffled keys mean',round(sum(R)/1000,4),'best',round(max(R),4))
