"""Single run on the held-out pages (PROTOCOL.md). python3 -I -B measure.py dev/quijote.txt"""
import sys
D0=__file__.rsplit('/',1)[0]
exec(open(D0+'/core.py').read())
import datetime
U=[('218',['218_02'],'G'),('219',['219_02','219_03','219_04'],'G'),('220',['220_02','220_03','220_04','220_05'],'C'),('221',['221_02','221_03'],'C')]
SEEDS=(1,2,3,4,5); out=[f"run {datetime.datetime.now():%Y-%m-%d %H:%M:%S}"]
def load(ps):
    R=[]
    for q in ps:
        f=H/f'suite/copies/{q}.txt'
        if f.exists(): R+=[(q+' '+a,t) for a,t in rows(f)]
    return R
def one(nm,R0,k,main=True):
    RC=[(a,norm220(t)) for a,t in R0]; R,f,K,R2,g,K2=(R0,dG,KG,RC,dC,KC) if k=='G' else (RC,dC,KC,R0,dG,KG)
    tot=sum(len(t) for _,t in R); lus=sum(f(t,K) is not None for _,ts in R for t in ts)
    ok=True; r=''
    for sd in (SEEDS if main else SEEDS[:1]):
        s,l,d=stat(R,f,K,sd); C,V=d['C'],d['V']
        p=C['above']==0 and C['z']>=4 and V['above']==0 and V['gap']>=.10; ok&=p
        r+=f"\n   seed {sd}: C max {C['max']:.3f} z {C['z']:.1f} | V max {V['max']:.3f} gap {V['gap']:.3f} z {V['z']:.1f} | {'ok' if p else 'NO'}{'' if V['z']>=4 else ' (old V rule z>=4: not met)'}"
    s2,l2=score(segs(R2,g,K2))
    out.append(f"{nm} [{'Genoa 1577' if k=='G' else 'Cg.12'}] signs {tot} decoded {lus} ({lus/max(tot,1):.1%}) letters {l} score {s:.3f}; other key {s2:.3f} ({l2} letters)"+(f" => {'PASS' if ok else 'FAIL'}" if main else ' (descriptive)')+r)
for nm,ps,k in U: one(nm,load(ps),k)
out.append('--- by page, descriptive only')
for nm,ps,k in U:
    for q in ps:
        if (H/f'suite/copies/{q}.txt').exists(): one(q,load([q]),k,False)
p=H/'suite/MEASURE.txt'
assert not p.exists(),'already measured once'
p.write_text('\n'.join(out)+'\n'); print('\n'.join(out))
