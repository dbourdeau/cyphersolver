# structure analysis 3: is system B/C a digit relabelling of system A? Compare 2-digit group frequency profiles under every digit permutation that sends A's terminator 2 to 5.
# Uses the S2-01/S2-02 transcriptions (digits only), not the key. python3 -I struct3.py rawdir
import re,sys,glob,os,itertools,math
from collections import Counter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from struct2 import parse,lines
R={os.path.basename(f)[:5]:''.join(lines(f)) for f in sorted(glob.glob(sys.argv[1]+'/R*.txt'))}
bc=Counter(x for r in R for w in parse(R[r],'5') for x in w if '!' not in x)
# system A groups from the tokenised S2-02 transcription
a=Counter()
for f in ['../../S2_02/T1_transcription/S2_02 transcription v1.0 22Dec2026.txt','../../S2_01/T1_train_transcription/S2_01 training transcription v1.0 22Dec2026.txt']:
    for l in open(f,encoding='utf-8'):
        if l[0] in '[#': continue
        l=re.sub(r'\{[^}]*\}','',l)
        for t in l.split():
            t=t.replace('?','')
            if re.fullmatch(r'\d\d',t): a[t]+=1
na=sum(a.values()); nb=sum(bc.values())
print('A groups',na,'distinct',len(a),'top',a.most_common(25))
print('BC groups',nb,'distinct',len(bc),'top',bc.most_common(25))
def cos(p):
    m={str(i):str(p[i]) for i in range(10)}
    dot=sum(v*bc.get(m[k[0]]+m[k[1]],0) for k,v in a.items())
    return dot/math.sqrt(sum(v*v for v in a.values())*sum(v*v for v in bc.values()))
best=[]
others=[d for d in range(10) if d!=5]
for perm in itertools.permutations(others):
    p=[None]*10; p[2]=5; it=iter(perm)
    for i in range(10):
        if i!=2: p[i]=next(it)
    best.append((cos(p),p))
best.sort(reverse=True)
print('identity-like cos (2<->5 swap):',round(cos([0,1,5,3,4,2,6,7,8,9]),4))
for c,p in best[:8]: print(round(c,4),''.join(map(str,p)),'(A digit i -> BC digit p[i])')
import statistics
cs=[c for c,_ in best]; print('n perms',len(cs),'mean',round(statistics.mean(cs),4),'sd',round(statistics.pstdev(cs),4),'max z',round((cs[0]-statistics.mean(cs))/statistics.pstdev(cs),2))
