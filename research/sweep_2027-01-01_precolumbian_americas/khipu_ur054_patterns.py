"""Which rows repeat on UR054, and do habits explain it? usage: khipu_ur054_patterns.py <db> <spanish>"""
import sys
sys.argv=sys.argv[:3]+['UR054']; __file__=__file__.replace('khipu_ur054_patterns','khipu_clean_test')
exec(open(__file__,encoding='utf8').read().split('def test(')[0])  # data, copied records dropped, and the M shuffle
obs=Counter(tuple(s) for s in S if len(s)>=3); ex=Counter(); sh=Counter(); n=1500
def shape(t): return ''.join('=' if a==b else '<' if a<b else '>' for a,b in zip(t,t[1:]))
def flat(s): return len(set(s))==1
z1=[];z2=[];z3=[]
for _ in range(n):
    x=Counter(tuple(s) for s in M(S,30*len(S)) if len(s)>=3)
    for t,v in x.items(): ex[t]+=v/n; sh[shape(t)]+=v/n
    z1.append(sum(v*(v-1)//2 for t,v in x.items() if not flat(t))); z2.append(sum(v for t,v in x.items() if flat(t))); z3.append(len(x))
o1=sum(v*(v-1)//2 for t,v in obs.items() if not flat(t)); o2=sum(v for t,v in obs.items() if flat(t))
print('rows of 3+:',sum(obs.values()),'distinct',len(obs),'null distinct',round(np.mean(z3),1),'p(low)',round(p(len(obs),z3,'lo'),4))
print('repeats leaving out flat rows (5,5,5 etc.):',o1,'null',round(np.mean(z1),1),'p',round(p(o1,z1,'hi'),4)); print('flat rows:',o2,'null',round(np.mean(z2),1),'p',round(p(o2,z2,'hi'),4))
for t,v in obs.most_common(12): print(t,'seen',v,'expected',round(ex[t],1))
os=Counter()
for t,v in obs.items(): os[shape(t)]+=v
print('shapes seen/expected',{k:(os[k],round(sh[k],1)) for k in sorted(set(os)|set(sh),key=lambda k:-os[k]) if os[k]>2 or sh[k]>2})
Pk=[P[i] for i in keep]; idx=defaultdict(list)
for i,s in enumerate(S):
    if len(s)==3: idx[tuple(s)].append(i)
def gap(a,b): return np.abs(np.array(Pk[a])-np.array(Pk[b])).mean()
same=[gap(a,b) for v in idx.values() for x,a in enumerate(v) for b in v[x+1:]]; al=[i for v in idx.values() for i in v]; rnd=[gap(a,b) for x,a in enumerate(al) for b in al[x+1:]]
print('mean knot-position gap, repeated rows',round(np.mean(same),2),'cm; any two 3-knot rows',round(np.mean(rnd),2),'cm; gaps under 1 cm:',sum(g<1 for g in same),'of',len(same),'vs',round(np.mean(np.array(rnd)<1)*len(same),1),'expected')
