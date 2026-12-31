"""Structure tests on the Rome telegram, 13 May 1926 (701/4/4 p. 127), with random controls. No network."""
import random,csv,collections
G="09567 42656 42097 42665 17306 35889 59629 07505 43823 73824 81484 76098 17308 73185".split()
random.seed(1);N=100000
def close(g,d): v=sorted(map(int,g)); return sum(b-a<=d for a,b in zip(v,v[1:]))
for d in(2,10):
  o=close(G,d); p=sum(close([random.randrange(10**5) for _ in G],d)>=o for _ in range(N))/N
  print(f'pairs of neighbouring values within {d}: {o}; random 14-group sets reach that in {p:.5f}')
s=''.join(G);print(len(s),'digits',collections.Counter(s))
d2=[s[i:i+2] for i in range(0,70,2)];print('dinomes',len(d2),'distinct',len(set(d2)),collections.Counter(d2).most_common(5))
r=sum(len({random.randrange(100) for _ in range(35)})<=len(set(d2)) for _ in range(N))/N;print('random as few distinct:',r)
# held Polish General Staff code of 1920 (Kod St I): four-digit; plain lookup of all windows
K={x[0] for x in csv.reader(open('C:/Users/dbour/cypher-hunt500b/targets/kodst1920/key.tsv',encoding='utf8'),delimiter='\t') if x and x[0].isdigit()}
f=lambda s:sum(s[i:i+4] in K for i in range(0,len(s)-3,4)); sh=[f(''.join(random.sample(s,len(s)))) for _ in range(5000)]
print('Kod St I codes held',len(K),'hits',f(s),'of 17, shuffled mean',sum(sh)/5000)
