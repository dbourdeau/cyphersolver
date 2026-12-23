"""Score the readings frozen before the print was opened against Schybergson 1881, by the rule in PLAN_print_test.md.
Reads alignment.tsv, writes score.tsv, both in this folder.   python3 score_print.py"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import csv,re,unicodedata
from collections import Counter
R=lambda p:list(csv.DictReader(open(p),delimiter='\t',quoting=csv.QUOTE_NONE))
def fold(s):
    s=unicodedata.normalize('NFD',s.lower().replace('æ','ae').replace('œ','oe'))
    s=''.join(c for c in s if c.isalpha())
    return s.replace('j','i').replace('y','i').replace('v','u').replace('w','u')
def lev(a,b):
    D=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        E=[i]
        for j,y in enumerate(b,1): E.append(min(E[-1]+1,D[j]+1,D[j-1]+(x!=y)))
        D=E
    return D[-1]
def cat(o,p):
    if o==p: return 'same'
    k=0
    while k<min(len(o),len(p)) and o[k]==p[k]: k+=1
    if k>=3 and max(len(o),len(p))-k<=4: return 'ending'
    return '?'
NAMES=('anstrut','amstrut','belin','bellin','buk','buck','till','landgr')
# by hand: the word boundary cannot be cut by counting letters, or two words are judged one by one
HAND={('R5068','21'):('forma','wrong'),('R5068','22'):('mandari','same'),('R5085','03'):('ducatubrunsuic','ending'),
      ('R5058','09'):('landgrauiusmauricius','ending'),('R5069','13'):('bellin','ending')}
out=[]
for a in R('alignment.tsv'):
    if a['kind'] in('ours_only','print_only'): continue
    runs=a['run'].split('+');rd=a['reading'].split(' | ');st=a['strict'].split('+');ss=a['status'].split('+')
    nums=[len(x.split(',')) for x in a['ours_numbers'].split(' | ')]
    pw=fold(a['printed'].replace('|',''))
    joined=all(r!='-' for r in rd) and fold(''.join(rd))==pw
    # slice of the printed word for each run: in proportion of numbers (one number = one letter); by hand where stated
    pos=0
    pn=len(a['print_numbers'].replace(' | ','.').split('.'))
    for i,(r,w,s,t) in enumerate(zip(runs,rd,st,ss)):
        if len(runs)==1: seg=pw
        elif i==len(runs)-1: seg=pw[pos:]
        else:
            seg=pw[pos:pos+nums[i]]
            f=fold(w)
            if w!='-' and pw[pos:].startswith(f): seg=f
            pos+=len(seg)
        if w=='-': c='not read'
        elif joined: c='same'
        else:
            c=cat(fold(w),seg)
            if c=='?' and fold(w)[:5].startswith(tuple(n[:4] for n in NAMES)) and lev(fold(w),seg)<=2: c='ending'
        if (a['record'],r) in HAND: seg,c=HAND[(a['record'],r)]
        out.append(dict(record=a['record'],run=r,print=a['print'],page=a['page'],kind=a['kind'],strict=s,status=t,ours=w,printed=seg,printed_as=a['printed'],category=c))
w=csv.DictWriter(open('score.tsv','w'),fieldnames=list(out[0]),delimiter='\t',quoting=csv.QUOTE_NONE,lineterminator='\n');w.writeheader();w.writerows(out)
print(len(out))
for x in out:
    if x['category'] not in('same','not read'): print(*[x[k] for k in ('record','run','page','kind','strict','ours','printed','printed_as','category')],sep=' | ')
for lab,f in (('strict',lambda x:x['strict']=='yes'),('not strict',lambda x:x['strict']!='yes')):
    for k in (('identical','near'),('identical',)):
        c=Counter(x['category'] for x in out if f(x) and x['kind'] in k)
        n=sum(v for q,v in c.items() if q!='not read')
        print(lab,k,dict(c),'same %d/%d=%.3f'%(c['same'],n,c['same']/n),'same+ending %.3f'%((c['same']+c['ending'])/n))
