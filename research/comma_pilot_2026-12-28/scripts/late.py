# reading lists for books from 1200 on. All odd lines; of the runs, the best-ranked per file. 16th-c. diplomatic volumes left out.
import re,random,unicodedata,json,sys
sys.argv=['x']; src=open('chunk.py',encoding='utf8').read(); exec(src[:src.index("key=[]")])
random.seed(77)
SKIP=re.compile(r'Français (29|30|31|32|33|34|35|36|37)\d\d$|Dupuy|Français 650$|Français (4[67]|155|156|159)\d+$|Clairambault|Périgord')
key=[];NR=int(1600)
def load(kind):
    B=[];tot=sk=0
    for i in range(7):
        d='vfull' if i==0 else f'p{i}'; r='full' if i==0 else f'p{i}'; Y={}
        for l in open(f'{d}/docs.tsv',encoding='utf8'):
            c=l.rstrip('\n').split('\t');m=re.search(r'\d{3,4}',c[3]);Y[c[2]]=int(m.group()) if m else 9999
        G={};n=0
        for l in open(f'{r}/{"ranked" if kind=="odd" else "runs_ranked"}.tsv',encoding='utf8'):
            c=l.rstrip('\n').split('\t');s=c[1] if c[1] in Y else next((x for x in c if x in Y),None)
            if s is None or Y[s]<1200: continue
            tot+=1
            if SKIP.search(s): sk+=1; continue
            if kind=='runs' and n>=NR: continue
            n+=1;k=[q for q in range(len(c)) if c[q] in('text','margins')][0]
            G.setdefault(s,[]).append(f'{"m" if c[k][0]=="m" else ""}{c[k+1]} {clean(c[-3])[:70 if kind=="odd" else 85]}')
        for s,R in G.items():
            sh=re.sub(r'.*(Département des manuscrits|Bibliothèque[^,]*|Médiathèque[^,]*|Staatsbibliothek), ','',s);sh=s.split(',')[0][:9]+' '+sh if sh!=s else s[-40:]
            B.append([clean(f'#{i} {sh} {Y[s]}')]+R)
    print(kind,'rows from 1200 on',tot,'left out',sk,'kept',sum(len(b)-1 for b in B)); return B
for kind,n in (('odd',7),('runs',5)):
    B=load(kind);tot=sum(len(x)+1 for b in B for x in b);lim=tot/n;C=[[]];k=0
    for b in B:
        if k>lim and len(C)<n: C.append([]);k=0
        C[-1].append(b);k+=sum(len(x)+1 for x in b)
    for q,c in enumerate(C):
        r=random.Random(f'late{kind}{q}')
        for f in ('mono','signs','next1'):
            b=r.choice([b for b in c if 3<=len(b)<40]);t=F[f](r.choice(P),r)
            if kind=='runs': w=t.split(' ');t=' / '.join(' '.join(w[i:i+3]) for i in range(0,len(w),3))
            ln=r.randint(100,9000);b.insert(r.randint(1,len(b)),f'{ln} {t[:80]}');key.append((f'late_{kind}{q}',b[0],ln,f,t))
        fn=f'chunks/late_{kind}{q}.txt';s='\n'.join(x for b in c for x in b)+'\n';open(fn,'w',encoding='utf8').write(s);print(fn,s.count('\n'),'lines',len(s))
json.dump(key,open('plants_late.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
