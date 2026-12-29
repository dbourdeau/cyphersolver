"""Continue the blind run 'seed 24' of control.py from its own final key (read off its output). The proposed key is
only used at the end, to count agreements.   usage: RS=<seed> python polish.py Lexique383.tsv 0 0.01"""
import os; from control import *
c=dict(I='l',HOOKL='d',HOOKR='t',HOOKRBAR='pR',LOOPR='p',LOOPL='b',LOOPLBAR='m',LOOPLTHRU='pl',MIDL='f',MIDR='tR',ARMR='Z',UP='R',SLASH='k',J='s',C='n')
v={'.':'°','CURVE':'a','CURVEN':'@','VEE':'y','VEEN':'o','LOOP':'i','LOOPN':'§','PEAK':'u','FLAT':'E','FLATUP':'yi','ACUTE':'e','ACUTELOOP':'ua'}
eq=lambda c,v:sum(c[k]==tc[k] for k in tc)+sum(v[k]==tv[k] for k in tv)
s=score(c,v); print('start',round(s,1),eq(c,v)); R.seed(int(os.environ['RS'])); best=(s,c,v); end=time.time()+42
stage=1
while True:
    if time.time()>=end:
        if stage==2: break
        print('RS',os.environ['RS'],'stage 1',round(best[0],1),eq(*best[1:]),'/ 27',show(*best[1:]))
        # stage 2: same rules for every key: add the two diocese names, and allow -sion/-zion said without the i
        for p in list(W):
            if p[-3:] in('si§','zi§'): W.setdefault(p[:-2]+'§',W[p])
        for p in('tyl','limoZ'): W[p]=math.log(20/tot)
        best=(score(*best[1:]),)+best[1:]; print('  extended list: blind key',round(best[0],1),'proposed',round(score(tc,tv),1))
        R.seed(int(os.environ.get('RT','1'))); stage=2; end=time.time()+62
    c,v=dict(best[1]),dict(best[2]); s=best[0]; T0=R.choice([3,5,7]); N=5000
    for it in range(N):
        if time.time()>end: break
        tp=T0*(1-it/N)+.3; d,A=(c,ON) if R.random()<.55 else (v,VO)
        k=R.choice(list(d)); new=R.choice(A); old=d[k]
        if new==old: continue
        o=next((q for q in d if d[q]==new),None); d[k]=new
        if o: d[o]=old
        z=score(c,v)
        if z>=s or R.random()<math.exp((z-s)/tp):
            s=z
            if s>best[0]: best=(s,dict(c),dict(v))
        else:
            d[k]=old
            if o: d[o]=new
print('RS',os.environ['RS'],'end',round(best[0],1),'equal',eq(*best[1:]),'/ 27',show(*best[1:]))
