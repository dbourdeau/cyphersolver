# oddold.py n first last : best odd line/run per pre-1200 book, table-like and numeral lines dropped, plus announced secret writing
import sys,re
i,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
D={r[0]:r for r in (l.rstrip('\n').split('\t') for l in open('p%s/docs.tsv'%i,encoding='utf8'))}
yr=lambda y:int((y or '9999').split(',')[0].strip() or 9999)
seen=set();n=0
for l in open('p%s/ranked.tsv'%i,encoding='utf8'):
    r=l.rstrip('\n').split('\t')
    if yr(r[2])>=1200 or r[1] in seen: continue
    t=r[12]; w=re.findall(r'[^\W\d_]+',t)
    if not w or sum(set(x.lower())<=set('ixuclmdṽ̾') for x in w)>.4*len(w) or max(map(len,w))<4: continue
    seen.add(r[1]);n+=1
    if a<=n<=b: print(r[0],r[1][-30:],r[2],r[6],'|',t[:80])
if a==1:
    print('--- announced')
    for l in open('p%s/pass2.tsv'%i,encoding='utf8'):
        r=l.rstrip('\n').split('\t');d=D.get(r[0])
        if d and yr(d[3])<1200 and r[4] not in('cifra','chiffre'): print(d[2][-30:],d[3],r[3],r[5],'|',r[6][:150])
