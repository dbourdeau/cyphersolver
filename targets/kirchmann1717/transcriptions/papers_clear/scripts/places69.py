import difflib,random,csv
from pathlib import Path
R=Path(__file__).resolve().parent.parent; K=R.parent/'flemming_kirchmann_finish2_2026-12-20/wtk/targets/kirchmann1717/transcriptions'
random.seed(690069); rows=[];key=[];n=0;tot=eq=0
def norm(t): return t
for P in 'LR':
    F=[(r,i,t) for l in open(K/f'0069{P}_final.tsv') if l[0].isdigit() for r,_,g in [l.rstrip('\n').split('\t')[0:1]+l.rstrip('\n').split('\t')[2:3]+l.rstrip('\n').split('\t')[3:4]] for i,t in enumerate(g.split())]
    C=[(ln,t) for l in open(R/'num69/READ_C69.tsv') if l[0]==P for _,ln,g in [l.rstrip('\n').split('\t')] for t in g.split() if t not in('W','|')]
    a=[x[2].lstrip('~') for x in F]; b=[x[1] for x in C]; tot+=len(a)
    sm=difflib.SequenceMatcher(a=a,b=b,autojunk=False)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal': eq+=i2-i1; continue
        m=max(i2-i1,j2-j1)
        same=(i2-i1)==(j2-j1)
        for k in range(m if same else 1):
            ii=(i1+k,i1+k+1) if same else (i1,i2); jj=(j1+k,j1+k+1) if same else (j1,j2)
            n+=1; pid=f'Q{n:03}'; va=' '.join(a[ii[0]:ii[1]]) or '(nothing)'; vb=' '.join(b[jj[0]:jj[1]]) or '(nothing)'
            v=[('A',va),('C',vb)]; random.shuffle(v)
            ln=C[min(jj[0],len(C)-1)][0]
            rows.append((pid,f'num69/P{P}.png',ln,' '.join(b[max(0,jj[0]-3):jj[0]]),' '.join(b[jj[1]:jj[1]+3]),v[0][1],v[1][1]))
            key.append((pid,'0069'+P,F[min(ii[0],len(F)-1)][0],F[min(ii[0],len(F)-1)][1],v[0][0],v[1][0]))
print(eq,'of',tot,round(eq/tot,4),n)
E2=[('S1','4','81','51','x207','{x217|x201}','0','',''),('S2','5','84','44','44','49','','',''),('S3','2','x216','50','46','40','','',''),('S3','2','82','x219','79','29','','',''),('S3','3','99','101','19','{119|109}','','',''),('S4','2','98','x204','37','27','','',''),('S4','3','82','210','10','12','','',''),('S4','5','(start)','x204','90','81','','',''),('S5','3','x219','97','x218','218','','',''),('S7','4','94','x204','28','98','','','')]
for s,l,bf,af,x,y,*_ in E2:
    n+=1; v=[('A',x),('C',y)]; random.shuffle(v); pid=f'Q{n:03}'
    rows.append((pid,f'numcheck/{s}.png',l,bf,af,v[0][1],v[1][1])); key.append((pid,s,l,'',v[0][0],v[1][0]))
for f,h,rr in(('PLACES_Q.tsv','id image line before after variant1 variant2',rows),('KEY_Q.tsv','id page run group v1 v2',key)):
    with open(R/'settle'/f,'w') as o:
        o.write(h.replace(' ','\t')+'\n'); [o.write('\t'.join(map(str,x))+'\n') for x in rr]
