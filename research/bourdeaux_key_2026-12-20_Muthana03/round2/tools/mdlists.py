"""mdlists.py : markdown snippets for REPORT (top new strong entries, per-section list of strong entries not in applied_key)."""
import csv,sys
sys.path.insert(0,'.')
from common import mark
R=list(csv.DictReader(open('../report/berlin_key.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
S=[r for r in R if r['provisional']=='no']
new=[r for r in S if r['in_existing_key']=='no']
r1new=[r for r in new if not (r['round1_class'].startswith('aligned (2+') or 'agrees with 1808' in r['round1_class'])]
print('strong',len(S),'new vs applied',len(new),'of which not strong in round 1',len(r1new))
top=sorted(S,key=lambda r:(-int(r['despatches_agree']),-int(r['witnesses_agree'])))[:30]
print('| code | value | agree/occ | despatches | =1808 | in round 1 |\n|---|---|---|---|---|---|')
for r in top: print('| `%s` | %s | %s/%s | %s | %s | %s |'%(r['code'],r['value'],r['witnesses_agree'],r['witnesses_total'],r['despatches_agree'],'yes' if r['agrees_1808']=='yes' else '—','strong' if (r['round1_class'].startswith('aligned (2+') or 'agrees with 1808' in r['round1_class']) else (r['round1_class'].split(' (')[0].replace('aligned','single') if r['round1_class'] else 'unseen')))
SEC=[('~','~ (A–D)'),('"','" (D–I)'),('v','v (I–O)'),('','unmarked (O–S)'),(':',': (S–V)'),('+','+ (names/titles)'),('=','= (rare)')]
for mk,name in SEC:
    L=[r for r in new if mark(r['code'])[1]==mk]
    L.sort(key=lambda r:mark(r['code'])[0])
    print('\n**%s** (%d): '%(name,len(L))+'; '.join('%s %s (%s/%s%s%s)'%(r['code'],r['value'],r['witnesses_agree'],r['witnesses_total'],', =1808' if r['agrees_1808']=='yes' else '',', new' if r in r1new else '') for r in L))
