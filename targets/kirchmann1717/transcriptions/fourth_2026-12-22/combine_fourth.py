"""combine_fourth.py: RULE_FOURTH.md. Scores K4 on the 20 controls; if 18 or more are right, a place of the third look is settled only where K4 and K3
give the same option, both graded sure or likely; otherwise none is. Writes fourth/AGREED.tsv (input to apply_fourth.py) and fourth/COMPARE.tsv."""
import csv
K={r['id']:r for r in csv.DictReader(open('fourth/KEY.tsv'),delimiter='\t')}
A4={r['id']:r for r in csv.DictReader(open('../K4/ANSWERS.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)}
A3={r['id']:r for r in csv.DictReader(open('../K3/ANSWERS.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)}
ok=0;ctrl=[]
for pid,k in K.items():
    if k['source'].startswith('C'):
        a=A4.get(pid,{}); right=a.get('answer','').strip()==k['control_answer'] and a.get('grade','').strip() in ('sure','likely')
        ok+=right; ctrl.append((pid,k['source'],k['control_answer'],a.get('answer',''),a.get('grade',''),'right' if right else 'wrong'))
use=ok>=18
rows=[];n=0
for pid,k in K.items():
    if k['source'].startswith('C'): continue
    q=k['source']; a4=A4.get(pid,{}); a3=A3.get(q,{})
    g4=a4.get('grade','').strip() in ('sure','likely'); g3=a3.get('grade','').strip() in ('sure','likely')
    same=g4 and g3 and a4.get('answer','').strip()==a3.get('answer','').strip()
    settled=use and same; n+=settled
    rows.append((q,pid,a3.get('answer',''),a3.get('grade',''),a4.get('answer',''),a4.get('grade',''),'settled' if settled else 'back to {a|b}'))
with open('fourth/COMPARE.tsv','w') as g:
    g.write('third_id\tfourth_id\tK3\tK3_grade\tK4\tK4_grade\tresult\n'); [g.write('\t'.join(r)+'\n') for r in sorted(rows)]
    g.write('\ncontrol\tsource\tanswer_of_A_B_H\tK4\tK4_grade\tscore\n'); [g.write('\t'.join(r)+'\n') for r in ctrl]
with open('fourth/AGREED.tsv','w') as g:
    g.write('id\tanswer\tgrade\tnote\n')
    for r in rows:
        if r[6]=='settled': g.write(f'{r[0]}\t{r[2]}\tlikely\tK3 and K4 agree\n')
print(f'controls right {ok} of {len(ctrl)}; fourth look {"used" if use else "NOT used (fallback)"}; places settled {n} of {len(rows)}')
