#!/usr/bin/python3 -I
import sys,os,json,random,statistics,datetime,hashlib
D=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(D,'..','code246-2711','verification','scripts'))
import measure
out=os.path.join(D,'RESULT_v10.json')
if os.path.exists(out): sys.exit('déjà mesuré')
key=measure.load_key(os.path.join(D,'key_v10_shift.tsv'))
groups=open(os.path.join(D,'holdout_v1.txt'),encoding='utf8').read().split()
ref=measure.norm(open(os.path.join(D,'reference_v1.txt'),encoding='utf8').read())
score=lambda k: measure.score_char(groups,k,ref)
codes=[g for g in groups if g not in ('|','?')]
cov=sum(1 for g in codes if g in key)/len([g for g in groups if g!='|'])
real=score(key); used=sorted({g for g in codes if g in key}); vals=[key[c] for c in used]
rng=random.Random(1676000); ctr=[]
for _ in range(1000):
    v=vals[:]; rng.shuffle(v); k2=dict(key); k2.update(zip(used,v)); ctr.append(score(k2))
ctr.sort(); mean=statistics.mean(ctr); sd=statistics.pstdev(ctr); ge=sum(1 for c in ctr if c>=real)
res={'protocol':'PREREG-V10.md','measured_at':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
 'key_sha256':hashlib.sha256(open(os.path.join(D,'key_v10_shift.tsv'),'rb').read()).hexdigest(),
 'groups':len([g for g in groups if g!='|']),'coverage':round(cov,4),'score':round(real,4),
 'controls':{'n':len(ctr),'seed':1676000,'best':round(ctr[-1],4),'p95':round(ctr[int(.95*(len(ctr)-1))],4),'mean':round(mean,4),'sd':round(sd,4),'at_or_above_real':ge},
 'z':round((real-mean)/sd,2),'bar':round(max(.85,ctr[-1]+.30),4),'verdict':'VALIDATED' if real>=.85 and real>=ctr[-1]+.30 else 'NOT VALIDATED'}
json.dump(res,open(out,'w'),indent=1); print(json.dumps(res,indent=1))
