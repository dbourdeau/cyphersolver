from pathlib import Path
import struct,itertools,random,statistics
import sys
from hashlib import sha256
wd=Path(__file__).resolve().parent
if len(sys.argv) != 2:
 sys.exit('usage: islands.py MARGINAL_MODEL_BIN')
model = Path(sys.argv[1]).read_bytes()
assert sha256(model).hexdigest() == '652fda4e9fc7105b1afcfc4b7ab52ef19d8b476171c51a4e52efc3ed791bcb0c'
lp=struct.unpack('='+str(27**4)+'f',model)
grid=(wd.parent/'refit'/'fit-0.log').read_text().splitlines()[4:44]
order=list(map(int,(wd.parent/'refit'/'fit-0.log').read_text().splitlines()[2].split()))
letters=''.join(grid[i][7] for i in range(15))
assert letters=='GTICYLZRRIPEAEU'
base=list(map(lambda c:26 if c=='?' else ord(c)-65,''.join(grid)))
for i in range(15):base[21*i+7]=26
def val(pos):
 a,b,c,d=base[pos-3:pos+1]
 return lp[((a*27+b)*27+c)*27+d]
def chunk(i,g):
 pos=[order.index(j//40)+21*(j%40) for j in range(i,i+len(g))]
 tot=0
 for a,b in zip(pos,g):
  assert base[a]==26
  for j in range(max(3,a),min(a+4,len(base))):tot-=val(j)
  base[a]=ord(b)-65
  for j in range(max(3,a),min(a+4,len(base))):tot+=val(j)
  base[a]=26
 return tot
for _ in range(2):
 print('key',order)
 parts=[letters[i:i+5] for i in range(0,15,5)]
 scores=[{i:chunk(i,g) for i in range(365,495,5)} for g in parts]
 for g,d in zip(parts,scores):
  print(g,sorted([(round(v,3),i) for i,v in d.items()],reverse=True)[:6])
 def rank(t):return (round(sum(d[i] for i,d in zip(t,scores)),4),t)
 l=sorted(map(rank,itertools.combinations(range(365,495,5),3)),reverse=True)
 print('best',l[:6],'original',rank((480,485,490)) if 490 in scores[0] else '')
 print('continuous',max(rank((i,i+5,i+10)) for i in range(365,485,5)))
 order[17],order[20]=order[20],order[17]
# Additive placement score. Interactions between columns 18 and 21
# omitted for the fast search, check the top candidates separately.
import bisect
def make():
 pos=[order.index(j//40)+21*(j%40) for j in range(365,495)]
 assert min(b-a for a,b in zip(sorted(pos),sorted(pos)[1:]))>=3
 return [[{c:chunk(i+j,c) for c in set(letters)} for j in range(5)] for i in range(365,495,5)]
banks=[make()]
order[17],order[20]=order[20],order[17]
banks.append(make())
def best(s):
 best=-1e9
 for b in banks:
  a=h=-1e9
  for i,row in enumerate(b):
   best=max(best,h+sum(row[j][s[10+j]] for j in range(5)))
   h=max(h,a+sum(row[j][s[5+j]] for j in range(5)))
   a=max(a,sum(row[j][s[j]] for j in range(5)))
 return best
print('Observed',best(letters))
rng=random.Random(19200214)
null=sorted(best(rng.sample(letters,15)) for _ in range(9999))
print('max',null[-1],'above or tied',len(null)-bisect.bisect_left(null,best(letters)),'/9999')
for i,j in enumerate([390,395,430]):
 for k,c in enumerate(letters[i*5:i*5+5]):
  base[(j+k)%40*21+order.index((j+k)//40)]=ord(c)-65
for i in range(40):print(''.join('?' if c==26 else chr(65+c) for c in base[i*21:i*21+21]))
