#!/usr/bin/env python3
"""align_ledger.py: per-pair alignment ledger for key v7 from the scorer-A ledgers (align/out) and the build evidence file.
conflicts = sure groups whose key v6.4 S/P value was NOT matched in the clear copy (outcome_SP = E), stops/marks excluded.
Run: python3 -I align_ledger.py <align dir> <key_v7_evidence.tsv> <out.tsv>"""
import sys, csv, collections
A, EV, OUT = sys.argv[1:4]
PUNCT={'3373','3374','3375','3377','3378','3380','3381','3382','3371','3383'}
nos=open(A+'/NOS.txt').read().split()
ev=collections.defaultdict(collections.Counter)
for l in open(EV,encoding='utf8'):
    if l.startswith('#') or l.startswith('despatch\t'): continue
    p=l.rstrip('\n').split('\t'); ev[p[0]][p[4]]+=1
rows=[]
for n in nos:
    groups=0; punct=0; conf=0; Rh=0; Rd=0
    for l in open('%s/out/No%s_ledger.tsv'%(A,n),encoding='utf8'):
        if l.startswith('#') or l.startswith('i\t'): continue
        p=l.rstrip('\n').split('\t'); groups+=1
        g,uns,st,osp=p[3],p[5],p[6],p[9]
        if g in PUNCT or st.startswith('punct'): punct+=1; continue
        if osp=='E' and not uns: conf+=1
    rep=open('%s/out/No%s_report.txt'%(A,n),encoding='utf8').read()
    r=[x for x in rep.splitlines() if x.startswith('R (A5c')][0].split(': ',1)[1].split()[0:3]
    e=ev[n]; scored=groups-punct
    assert scored==e['hit']+e['slot']+e['unsure']+e['none'], (n,scored,e)
    rows.append([n,groups,punct,scored,e['hit'],e['slot'],e['hit']+e['slot'],e['unsure'],e['none'],conf,' '.join(r)])
H=['No','groups_in_ledger','stops_marks','scored','hit_P','slot_T','aligned_tokens','unsure','seen_no_value','conflicts_SP_unmatched','R_v6_4_anchor']
with open(OUT,'w',encoding='utf8') as f:
    f.write('\t'.join(H)+'\n')
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
    t=[sum(r[i] for r in rows) for i in range(1,10)]
    f.write('\t'.join(['TOTAL']+list(map(str,t))+[''])+'\n')
print('\t'.join(H)); [print('\t'.join(map(str,r))) for r in rows]; print('TOTAL',t)
