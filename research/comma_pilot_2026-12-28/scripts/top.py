# vowel-key books: clean word hits. python top.py words.tsv key n [maxyear]
import sys,collections,re
f,key,n=sys.argv[1],sys.argv[2],int(sys.argv[3]);Y=int(sys.argv[4]) if len(sys.argv)>4 else 9999
B=collections.defaultdict(list)
for l in open(f,encoding='utf8'):
    r=l.rstrip('\n').split('\t')
    if len(r)<10: continue
    B[r[3],r[0]].append(r)
R=[]
for (s,k),q in B.items():
    if k!=key: continue
    ctl=sum(len(B.get((s,c),[])) for c in ('ctl vowel cglqr','ctl vowel mszgl','ctl vowel rcsgm'))/3
    good=[]
    for r in q:
        for w in r[8].split(' '):
            m=re.match(r'(.+)=(.+)\((\d+)\)$',w)
            if not m: continue
            a,b,d=m[1],m[2],int(m[3])
            if re.search('[A-Z]{2}|x{3}|^[xiulcdmv]+$',a): continue
            good.append((len(b)*len(str(d)),a+'='+b+'('+m[3]+')@'+r[6]))
    if good and int((q[0][4] or '0').split(',')[0].strip() or 0)<Y: R.append((sum(g[0] for g in good)/(1+ctl)**1,s,q[0][4],len(good),ctl,' '.join(g[1] for g in sorted(good,reverse=True)[:6])))
for r in sorted(R,reverse=True)[:n]: print('%.0f|%s|%s|n%d c%.1f|%s'%(r[0],r[1].replace('Bibliothèque nationale de France, Département des manuscrits, ','')[-60:],r[2],r[3],r[4],r[5]))
