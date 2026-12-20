import csv,sys,collections
sys.path.insert(0,'.')
from common import norm,T
R=list(csv.DictReader(open('../data/key_it3.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
A={r['code']:r['published_high_value'] for r in csv.DictReader(open(T+'bourdeaux1806/applied_key.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
NAMES={'57':'57/1806','94':'94/1807','65a':'65/1806','81a':'81/1806','65b':'65/1807','97b':'97/1807'}
out=open('../berlin_key.tsv','w',encoding='utf-8')
out.write('code\tvalue\tclass\twitnesses_agree\twitnesses_total\tin_existing_key\texisting_value\tvalue_1808\tclass_1808\tagrees_1808\tevidence\n')
cnt=collections.Counter(); dis_exist=[]
for r in R:
    ex=r['code'] in A
    ev=[]
    for o in r['occurrences'].split('; '):
        d,rest=o.split(':',1); ev.append(NAMES[d]+':'+rest)
    cls={'aligned-multi':'aligned (2+ witnesses)','aligned+1808':'aligned (agrees with 1808 table)','aligned-single':'aligned (1 witness)','conflict':'conflicting alignments','null?':'aligned to no clear word (null?)'}[r['status']]
    a18='' if not r['prior1808'] else ('yes' if norm(r['prior1808'])==norm(r['value']) else 'no')
    out.write('\t'.join([r['code'],r['value'],cls,r['n_agree'],r['n_occ'],'yes' if ex else 'no',A.get(r['code'],''),r['prior1808'],r['prior_class'],a18,'; '.join(ev)])+'\n')
    cnt[(r['status'],ex)]+=1
    if ex and r['status'] in ('aligned-multi','aligned+1808','aligned-single') and norm(A[r['code']])!=norm(r['value']): dis_exist.append((r['code'],A[r['code']],r['value'],r['n_agree'],r['n_occ']))
for k,v in sorted(cnt.items()): print(k,v)
print('disagree with existing applied key:',dis_exist)
