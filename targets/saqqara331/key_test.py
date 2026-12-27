"""Does the second version run sign for sign with the first? Counts agreement, against shuffled plaintext.
    python key_test.py > key_test.txt"""
import random,collections,os
H=os.path.dirname(os.path.abspath(__file__))
S=[l.split() for l in open(os.path.join(H,'signs.txt'),encoding='utf8') if not l.startswith('#')]
P='εγωχαηλελαχιστοσμοναζοντον|υσαββααντωνιεπισκοπουμεμφεοσ'.split('|')
assert [len(x) for x in S]==[len(x) for x in P]
pr=[(s,c) for a,b in zip(S,P) for s,c in zip(a,b) if s!='-']
def fit(pr):
    d=collections.defaultdict(collections.Counter)
    for s,c in pr: d[s][c]+=1
    return sum(max(v.values()) for v in d.values()), sorted(s for s in d if len(d[s])>1)
n,bad=fit(pr); print('signs standing',len(pr),'different signs',len({s for s,_ in pr}),'letters',len({c for _,c in pr}))
print('signs that keep one value:',n,'of',len(pr),'; signs with two values:',', '.join(bad))
d=collections.defaultdict(set)
for s,c in pr: d[c].add(s)
print('letters with two signs:',', '.join(c for c in sorted(d) if len(d[c])>1))
random.seed(1); s=[a for a,_ in pr]; c=[b for _,b in pr]; best=0; t=0; N=100000
for _ in range(N):
    random.shuffle(c); m=fit(list(zip(s,c)))[0]; best=max(best,m); t+=m
print('same count with the letters shuffled, %d times: mean %.1f, highest %d'%(N,t/N,best))
