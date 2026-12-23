"""cle/p*.txt -> cle/key_book5_mssEC51.tsv (page, section, left_word, meaning, right_word)"""
import glob,csv,os
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows=[];pg=sec=''
for f in sorted(glob.glob(H+'/cle/p[0-9]*.txt')):
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if l.startswith('#'): pg,sec=l[1:].split(' ',1); continue
        a=l.split(';'); assert len(a)==3,l
        rows.append([pg,sec]+[x.strip() for x in a])
seen={}
for r in rows:
    for w in (r[2],r[4]):
        if w.lower() in seen: print('DUP',w,seen[w.lower()],r[0])
        seen[w.lower()]=r[0]
from collections import Counter
print(Counter(r[0] for r in rows)); print(len(rows),'lines',len(seen),'printed words')
with open(H+'/cle/key_book5_mssEC51.tsv','w',encoding='utf8',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow('page section left_word meaning right_word'.split()); w.writerows(rows)
