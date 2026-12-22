"""apply_third.py: put K3's answers graded sure or likely into the settled files (M: settled_c55 -> settled_t; G: settledG55 -> settledG_t).
Undecided answers keep the brace. Writes third/APPLIED.tsv."""
import csv,re,os,sys,shutil
PK='/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/output/flemming_kirchmann_finish2_2026-12-20/wtk/targets/kirchmann1717/'
sys.path.insert(0,PK+'scripts'); import new_count as nc
TOK=r'\{[^}]*\}|~?x?[\d?]+'
P={r['id']:r for r in csv.DictReader(open('third/PLACES.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)}
I={r['id']:r['idx'] for r in csv.DictReader(open('third/IDX.tsv'),delimiter='\t')}
A={r['id']:r for r in csv.DictReader(open('../K3/ANSWERS.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)}
for d,s in (('settled_t','settled_c55'),('settledG_t','settledG55')):
    shutil.rmtree(d,ignore_errors=True); shutil.copytree(s,d)
log=[]
for qid,p in P.items():
    a=A.get(qid); ans=(a or {}).get('answer','').strip(); gr=(a or {}).get('grade','').strip()
    opts=p['settled'].strip('{}').split('|')
    if not a or gr not in ('sure','likely') or ans not in opts: log.append((qid,p['page'],p['line'],p['settled'],ans,gr,'kept')); continue
    kind,k=I[qid].split(':'); k=int(k)
    if p['paper'].startswith('M'):
        f=f"settled_t/{p['page']}.tsv"; rows=open(f).read().split('\n')
        for n,row in enumerate(rows):
            c=row.split('\t')
            if len(c)==3 and c[1]==p['line']:
                # the k-th number of the line (dates left out) -> its ordinal among the numbers with the same cleaned value
                t=re.sub(r'<\d+>|\[gl\]|\^\(|\)\^',' ',c[2])
                nums=[m for m in re.finditer(nc.NUM,t)]
                # numbers as places3 counted them: those not part of a date ('#'-marked there); dates are never braces
                vals=[nc.clean(m[0]) for m in nums]
                cand=[i for i,v in enumerate(vals) if v==p['settled']]
                before=sum(1 for i in cand if i<k) if k<len(vals) else 0
                pick=cand[min(before,len(cand)-1)]
                raw=list(re.finditer(nc.NUM,c[2])); m=[x for x in raw if nc.clean(x[0])==p['settled']][cand.index(pick)]
                c[2]=c[2][:m.start()]+ans+c[2][m.end():]; rows[n]='\t'.join(c); break
        open(f,'w').write('\n'.join(rows))
    else:
        f=f"settledG_t/{p['page']}.tsv"; rows=open(f).read().split('\n')
        for n,row in enumerate(rows):
            c=row.split('\t')
            if len(c)>=5 and c[0]==p['run']:
                ms=list(re.finditer(TOK,c[4])); m=ms[k]; assert m[0]==p['settled'],(qid,m[0],p['settled'])
                c[4]=c[4][:m.start()]+ans+c[4][m.end():]; rows[n]='\t'.join(c); break
        open(f,'w').write('\n'.join(rows))
    log.append((qid,p['page'],p['line'],p['settled'],ans,gr,'applied'))
with open('third/APPLIED.tsv','w') as g:
    g.write('id\tpage\tline\tsettled_before\tK3\tgrade\tdone\n'); [g.write('\t'.join(x)+'\n') for x in log]
from collections import Counter; print(Counter(x[6] for x in log), Counter(x[5] for x in log))
