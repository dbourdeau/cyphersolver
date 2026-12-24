# S2_SENSE_B both-S v1.0: unit-by-unit join of the blind decode labels (sense_v1.0.py) with the S2_01 first-pass labels,
# the latter rebuilt with the exact rules of S2_01 D1_decode/score_v1.0.py (NONSENSE/EMEND/suffix rule copied; E unit in
# 'raflessione' assigned to its first group, which the script does not specify). Units aligned by Levenshtein on group codes.
# Both-S = units that are S in BOTH and carry the same group code. Denominator = S2_01 units (the D1 score denominator).
# python3 -I bothS_v1.0.py KEY BLIND_NOTATION R8102_FRAG_NOTATION HELDOUT
import sys,json,importlib.util
spec=importlib.util.spec_from_file_location('s','sense_v1.0.py'); s=importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
d=s.d; key=d.key
H_NONSENSE={'R8140':['confu?i'],'R8137':['la<7>?sques'],'R8130':[],'R8102':[]}
H_EMEND={'R8130':{'raflessione':1}}
def held_units(path):
    res={}
    for h,u in d.parse(path):
        rec=h[1:].split()[0].rstrip('|').strip(); units=[]
        for x in d.words(u):
            if x[0]!='w': continue
            w=x[1]; st=d.dec(w); n=len(w); lab=['S']*n
            if st in H_NONSENSE.get(rec,[]): lab=['N']*n
            else:
                for i,c in enumerate(w):
                    if c[1] not in key: lab[i]='N'
                for i,c in enumerate(w):
                    if c[1] in key and len(c[1])==2 and i>0 and w[i-1][1] not in key and len(w[i-1][1])==4 and i==len(w)-1: lab[i]='N'
                e=H_EMEND.get(rec,{}).get(st,0)
                for i in range(n):
                    if e and lab[i]=='S': lab[i]='E'; e-=1
            units+= [(c[1],l) for c,l in zip(w,lab)]
        res[rec]=units
    return res
def align(a,b):
    n,m=len(a),len(b); D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1): D[i][0]=i
    for j in range(m+1): D[0][j]=j
    for i in range(1,n+1):
        for j in range(1,m+1): D[i][j]=min(D[i-1][j]+1,D[i][j-1]+1,D[i-1][j-1]+(a[i-1][0]!=b[j-1][0]))
    i,j=n,m;pairs=[]
    while i>0 or j>0:
        if i>0 and j>0 and D[i][j]==D[i-1][j-1]+(a[i-1][0]!=b[j-1][0]): pairs.append((a[i-1],b[j-1])); i-=1;j-=1
        elif i>0 and D[i][j]==D[i-1][j]+1: pairs.append((a[i-1],None)); i-=1
        else: pairs.append((None,b[j-1])); j-=1
    return pairs[::-1]
B={k:[(u[0],u[1]) for u in v] for k,v in s.run(sys.argv[2]).items()}
B['R8102']=[(u[0],u[1]) for u in s.run(sys.argv[3])['R8102']]
# fragment labels by the judgement in sense_blind_v1.0.txt (the 7 groups of 'bno<61><69>al<41><6>' are N as a no-sense word)
fr=B['R8102']; 
for i in range(len(fr)-7,len(fr)): fr[i]=(fr[i][0],'N')
H=held_units(sys.argv[4])
for r in ['R8140','R8137','R8130','R8102']:
    hb=H[r]; bb=B[r]; P=align(bb,hb)
    same=sum(1 for x,y in P if x and y and x[0]==y[0])
    both=sum(1 for x,y in P if x and y and x[0]==y[0] and x[1]=='S' and y[1]=='S')
    hS=sum(1 for y in hb if y[1]=='S'); bS=sum(1 for x in bb if x[1]=='S')
    sOnlyH=sum(1 for x,y in P if y and y[1]=='S' and not (x and x[0]==y[0] and x[1]=='S'))
    print('%s: S2_01 units=%d (S=%d)  blind units=%d (S=%d)  aligned pairs same code=%d'%(r,len(hb),hS,len(bb),bS,same))
    print('   both-S = %d ; binding both-S = both-S / S2_01 units = %d/%d = %.1f%%  (S2_01 first-pass S %d/%d = %.1f%%; S in S2_01 but not both-S = %d; check %d+%d=%d)'%(both,both,len(hb),100*both/len(hb),hS,len(hb),100*hS/len(hb),sOnlyH,both,sOnlyH,both+sOnlyH))
    for x,y in P:
        if (x and y and x[0]==y[0] and x[1]=='S' and y[1]=='S'): continue
        if y and y[1]=='S' or x and x[1]=='S':
            print('      blind %-10s S2_01 %s'%(x and '%s:%s'%x or '-', y and '%s:%s'%y or '-'))
