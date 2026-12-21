"""final_key2.py : write ../report/berlin_key.tsv from ../data/key2_it3.tsv; compare with round 1 (key_it3.tsv)."""
import csv,sys,collections
sys.path.insert(0,'.')
from common import norm,T
def load(p): return {r['code']:r for r in csv.DictReader(open(p,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
R2=load('../data/key2_it3.tsv'); R1=load('../data/key_it3.tsv')
A={r['code']:r['published_high_value'] for r in csv.DictReader(open(T+'bourdeaux1806/applied_key.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
NAMES={'57':'57/1806','94':'94/1807','65a':'65/1806','81a':'81/1806','65b':'65/1807','97b':'97/1807'}
LAB={'P0086':'68/1806','P0090':'69/1806','P0142':'84/1806','P0148':'85/1806','P0152':'87/1806','P0164':'91/1806','P0176':'94/1806',
     'P0378':'49/1807','P0387':'52/1807','P0424':'62/1807','P0445':'66/1807','P0459':'70/1807','P0530':'91/1807','P0534':'92/1807'}
def dname(d):
    d=d.split('/')[-1]
    return NAMES.get(d) or LAB.get(d.lstrip('_'),d)
CL={'aligned-multi':'aligned (2+ witnesses)','aligned+1808':'aligned (agrees with 1808 table)','aligned-single':'aligned (1 witness)','conflict':'conflicting alignments','null?':'aligned to no clear word (null?)'}
STRONG=('aligned-multi','aligned+1808')
def ndesp(r):
    v=norm(r['value']); s=set()
    for o in r['occurrences'].split('; '):
        d,rest=o.split(':',1); p=rest.rsplit('(',1)[0]
        if norm(p)==v: s.add(d.split('/')[-1])
    return len(s)
def strong_stats(R):
    st=[r for r in R.values() if r['status'] in STRONG]
    two=[r for r in st if r['status']=='aligned-multi' and ndesp(r)>=2]
    a18=[r for r in st if r['prior1808'] and norm(r['prior1808'])==norm(r['value'])]
    user=[r for r in st if (r['status']=='aligned-multi' and ndesp(r)>=2) or (r['prior1808'] and norm(r['prior1808'])==norm(r['value']))]
    new=[r for r in user if r['code'] not in A]
    return dict(classes=len(st),multi_2desp=len(two),agree1808=len(a18),strong_user_def=len(user),strong_user_not_in_applied=len(new),codes=len(R))
print('round1',strong_stats(R1)); print('round2',strong_stats(R2))
out=open('../report/berlin_key.tsv','w',encoding='utf-8')
out.write('code\tvalue\tclass\tprovisional\twitnesses_agree\twitnesses_total\tdespatches_agree\tin_existing_key\texisting_value\tvalue_1808\tclass_1808\tagrees_1808\tround1_class\tround1_value\tevidence\n')
chg=collections.Counter(); flips=[]; dis=[]
for c,r in R2.items():
    a18='' if not r['prior1808'] else ('yes' if norm(r['prior1808'])==norm(r['value']) else 'no')
    nd=ndesp(r) if r['status']!='null?' else 0
    strong_u=(r['status']=='aligned-multi' and nd>=2) or a18=='yes' and r['status'] in STRONG
    prov='no' if strong_u else 'yes'
    r1=R1.get(c)
    ev='; '.join(dname(o.split(':',1)[0])+':'+o.split(':',1)[1] for o in r['occurrences'].split('; '))
    out.write('\t'.join([c,r['value'],CL[r['status']],prov,r['n_agree'],r['n_occ'],str(nd),'yes' if c in A else 'no',A.get(c,''),r['prior1808'],r['prior_class'],a18,
        CL[r1['status']] if r1 else '',r1['value'] if r1 else '',ev])+'\n')
    if r1:
        s1=r1['status'] in STRONG; s2=r['status'] in STRONG
        chg[(s1,s2)]+=1
        if s1 and s2 and norm(r1['value'])!=norm(r['value']): flips.append((c,r1['value'],r['value'],r['n_agree'],r['n_occ']))
        if s1 and not s2: flips.append((c,r1['value'],'->'+r['status']+':'+r['value'],r['n_agree'],r['n_occ']))
    else: chg[('new',r['status'] in STRONG)]+=1
    if c in A and r['status'] in STRONG and norm(A[c])!=norm(r['value']): dis.append((c,A[c],r['value'],r['n_agree'],r['n_occ']))
print('transitions (r1strong,r2strong):',dict(chg))
print('round-1 strong entries changed/demoted:',len(flips)); [print(' ',f) for f in flips]
print('strong r2 disagreeing with applied_key:',dis)
