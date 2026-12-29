# all pre-1200 odd lines (or runs) of files 1-6 and 0, short text only, grouped by book; obvious name lists and Greek/Hebrew names left in but shortened
import re,sys,unicodedata,json
kind=sys.argv[1];cut=int(sys.argv[2])
B=[];tot=0
for i in range(0,7):
    d='vfull' if i==0 else f'p{i}'; r='full' if i==0 else f'p{i}'
    Y={}
    for l in open(f'{d}/docs.tsv',encoding='utf8'):
        c=l.rstrip('\n').split('\t');m=re.search(r'\d{3,4}',c[3]);Y[c[2]]=(int(m.group()) if m else 9999,c[0])
    G={}
    for l in open(f'{r}/{"ranked" if kind=="odd" else "runs_ranked"}.tsv',encoding='utf8'):
        c=l.rstrip('\n').split('\t');s=c[1]
        if s not in Y: s=next((x for x in c if x in Y),None)
        if s is None or Y[s][0]>=1200: continue
        k=[q for q in range(len(c)) if c[q] in('text','margins')][0]
        G.setdefault(s,[]).append((float(c[0]),c[k][0],c[k+1],c[-3])); tot+=1
    for s,R in G.items(): B.append((i,s,Y[s][0],R))
n=0;out=[]
for i,s,y,R in B:
    sh=re.sub(r'.*(Département des manuscrits|Bibliothèque[^,]*|Médiathèque[^,]*|Staatsbibliothek), ','',s); sh=s.split(',')[0][:9]+' '+sh if sh!=s else s[-40:]
    out.append(f'#{i} {sh} {y}')
    for w,p,ln,t in R: out.append(f'{"m" if p=="m" else ""}{ln} {t[:cut]}')
open(f'd_{kind}.txt','w',encoding='utf8').write('\n'.join(out)+'\n')
print(tot,'rows',len(B),'books',len(out),'lines',sum(map(len,out)),'chars')
