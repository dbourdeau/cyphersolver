import re,sys,itertools,random,io,contextlib
# reuse the model and helpers of the first script, without its output
src=open('../measure.py').read().split("for copy in('image'")[0]
exec(src)
W=[(r[0],r[3]) for r in rows if r[2]=='image']
ALT={'A':['Bimc3cq','Buinc3cq'],'E2':['f2qsg6c8','f2qsg5c8','s2qsg6c8','s2qsg5c8'],'G':['o1q3r','olq3r'],
 'H':['Bg1L35Gf1qc','Bg1L35Gs1qc'],'I2':['Bq13q7','Bg13q7','Bd13q7']}
def variants(i,f):
    out=[]
    for v in ALT.get(i,[f]):
        for c in itertools.product(*[('q','9') if ch=='q' else (ch,) for ch in v]): out.append(''.join(c))
    return out
def decG(f,dm,lm,g): return ''.join(g if c=='G' else dec(c,dm,lm) for c in f)
rnd=random.Random(3052);keys=[(d,l,rnd.choice(A)) for d,l in ctr]
def s1(k): return [decG(f,*k) for _,f in W]
def s2(k): return [max((decG(v,*k) for v in variants(i,f)),key=lambda x:score([x])) for i,f in W]
real=(base,shift(1),'l')
for name,fn in(('S1',s1),('S2',s2)):
    o=fn(real);cs=[fn(k) for k in keys];sc=[score(x) for x in cs]
    hit=lambda o:sum(x.replace('h','') in names for x in o)
    print(name,'score %.3f | random max %.3f median %.3f | >=real %d/200 | lexicon hits %d, random max %d'%(score(o),max(sc),sorted(sc)[100],sum(x>=score(o) for x in sc),hit(o),max(map(hit,cs))))
    for (i,f),d in zip(W,o): print('  ',i,f,'->',d,'(in volume)' if d.replace('h','') in names else '')
