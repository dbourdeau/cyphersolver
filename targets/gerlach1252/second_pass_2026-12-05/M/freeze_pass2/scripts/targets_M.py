"""targets_M.py (targets_H.py with M names): targets_M.tsv = doubt-marked signs (doubts_M.tsv) united with slip signs (slips_M.tsv: judged E letters and the judged-N # units), keyed by page, line, token index."""
import collections
D=[l.rstrip('\n').split('\t') for l in open('doubts_M.tsv',encoding='utf-8')][1:]
S=[l.rstrip('\n').split('\t') for l in open('slips_M.tsv',encoding='utf-8')][1:]
T={}
for r in D: T[(r[0],r[1],int(r[4]))]=[r[0],r[1],r[4],r[2],'doubt','',r[6]]
for r in S:
    k=(r[0],r[1],int(r[4]))
    if k in T: T[k][4]='doubt+slip'; T[k][5]+=r[7]+'; '
    else: T[k]=[r[0],r[1],r[4],r[2],'slip',r[7],'']
ks=sorted(T,key=lambda k:(int(k[0]),k[1],k[2]))
open('targets_M.tsv','w',encoding='utf-8').write('page\tline\ttok_index\ttoken\tsource\tslip_note\treader_note\n'+'\n'.join('\t'.join(T[k]) for k in ks)+'\n')
print(len(D),'+',len(S),'-',sum(1 for v in T.values() if v[4]=='doubt+slip'),'=',len(T), collections.Counter(v[4] for v in T.values()))
