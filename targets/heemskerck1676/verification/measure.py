import json,random
K=json.load(open('key_v2_frozen.json'));k={int(a):b for d in K.values() for a,b in d.items()}
W=[]
for l in open('test_0045R.txt'):
    if l[0]=='#':continue
    a,b=l.strip().split(' = ');W.append(([int(x) for x in a.split()],b))
def score(k,show=False):
    ok=tot=cov=0
    for a,b in W:
        tot+=len(a);cov+=sum(x in k for x in a);d=''.join(k.get(x,'?') for x in a)
        if len(a)==len(b): ok+=sum(p==q for p,q in zip(d,b))
        if show and d!=b: print('  differs: key',d,'| gloss',b)
    return ok,tot,cov
r=score(k,True);print('groups ok/total/covered',r,'%.4f'%(r[0]/r[1]),'coverage %.4f'%(r[2]/r[1]))
random.seed(1676);m=[]
for _ in range(200):
    v=list(k.values());random.shuffle(v);s=score(dict(zip(k,v)));m.append(s[0]/s[1])
print('controls max %.4f mean %.4f'%(max(m),sum(m)/200))
print('words exact',sum(''.join(k.get(x,'?') for x in a)==b for a,b in W),'/',len(W))
used={x for a,b in W if len(a)==len(b) for x,y in zip(a,b) if k.get(x)==y}
print('inferred codes confirmed',sorted(int(x) for x in K['inferred_from_blocks_of_three'] if int(x) in used))
