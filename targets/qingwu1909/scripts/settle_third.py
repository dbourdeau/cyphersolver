"""Third blind reading (reader C) of the groups where readers A and B differ in 7152: a group is settled when C agrees
exactly with A or with B. Run after scripts/compare.py 7152 transcription_B/T7152.tsv. Rewrites data/settled_7152.tsv."""
import csv
C={}
for r in csv.DictReader(open('transcription_C/T7152_third_reading.tsv',encoding='utf8'),delimiter='\t'):
    C[(r['part'],r['page'],r['row'],r['col'])]=r
rows=list(csv.DictReader(open('data/settled_7152.tsv',encoding='utf8'),delimiter='\t'))
n=s=0
for r in rows:
    r.setdefault('C','')
    if r['status']!='DIFF': continue
    n+=1
    c=C.get((r['part'],r['page'],r['B_row'],r['B_col']))
    if not c: continue
    A=r['A'].split('|')[0] if r['A'] else ''; B=r['B']
    if A and c['reading']==A: r['status']='settled_AC'; r['settled']=A; s+=1
    elif B and c['reading']==B: r['status']='settled_BC'; r['settled']=B; s+=1
    r['C']=c['reading']+('['+c['alt']+']' if c['alt'] else '')
w=csv.DictWriter(open('data/settled_7152.tsv','w',encoding='utf8'),fieldnames=list(rows[0].keys()),delimiter='\t')
w.writeheader(); [w.writerow(r) for r in rows]
print('DIFF',n,'settled by third reading',s)
