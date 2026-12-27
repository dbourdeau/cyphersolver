import sys,re
sys.path.insert(0,__file__.rsplit('/',1)[0])
from common import *
K=key(sys.argv[1]); d=load(sys.argv[2])
X={'48':'rr','52':'n','72':'y'}            # values of PR #3826 (Daniel Bourdeau)
W={};c=None
for l in open(sys.argv[3],encoding='utf8'):
    l=l.strip(); m=re.match(r'\[([\d.]+)\]$',l)
    if m: c=m.group(1); W[c]=[]; continue
    if l and l[0]!='#': W[c].append(l.split())
T=[0,0,0]; bad=0
for c in W:
    runs=[];r=''
    for k,t in d[c]+[('T','')]:
        if k=='T':
            if r: runs.append(r); r=''
        else: r+=K.get(t,f'<{t}>') if not t.endswith('?') else f'<{t}>'
    if len(runs)!=len(W[c]): print('RUNS',c,len(runs),len(W[c])); bad+=1
    n=ok=ok2=0; prev=False; holes=[]
    for a,b in zip(runs,W[c]):
        s=''.join(w.split('=')[0].strip('~').lstrip('@') for w in b)
        if s!=a: print('MISMATCH',c,'\n  ',a,'\n  ',s); bad+=1
        for i,w in enumerate(b):
            if w[0]=='@': prev=False; continue
            cont=w[0]=='~' and prev and i==0
            prev=w.endswith('~')
            if cont: continue
            n+=1
            if '=' not in w and '<' not in w: ok+=1; ok2+=1
            else:
                raw,want=w.strip('~').split('=')
                for g,v in X.items(): raw=raw.replace(f'<{g}>',v)
                if raw==want: ok2+=1; holes.append(w+'(*)')
                else: holes.append(w)
    f=lambda x:f'{int(1000*x/n)/1000:.3f}'
    print(c,f'{ok}/{n} {f(ok)} | with 48,52,72: {ok2}/{n} {f(ok2)} | holes:',' '.join(holes)); T[0]+=ok;T[1]+=n;T[2]+=ok2
print('all',T[0],T[1],int(1000*T[0]/T[1])/1000,'| with 48,52,72:',T[2],int(1000*T[2]/T[1])/1000,'| errors',bad)
