from pathlib import Path
import runpy,json,itertools,random
root=Path(__file__).resolve().parent
r=root.parent/'reading'
a=runpy.run_path(str(r/'check_columns.py'))['load_expected'](40,21)
grid=(root.parents[1]/'decryption.txt').read_text().splitlines()
order=list(map(int,(root.parent/'refit'/'fit-0.log').read_text().splitlines()[2].split()))
data=''.join(x[7] for x in grid[:15])
assert data=='GTICYLZRRIPEAEU'
print('Retrospective trial only. Reposition the three groups between the last intact pre-gap and first reliable post-gap cells.')
for swap in (False,True):
 if swap:order[17],order[20]=order[20],order[17]
 positions=[(order.index(i//40),i%40) for i in range(365,495)]
 text=''.join(a[x].get(y,'.') for x,y in positions)
 print('Expected anchors, absent columns exchanged:',swap,text)
 def score(d,t):
  return (sum(x==y for x,y in zip(d,t)),sum(y!='.' for y in t))
 trials=[(i,text[i:i+15]) for i in range(len(text)-14)]
 def best(d):
  return max((2*h-n,h,n,i,t) for i,t in trials for h,n in [score(d,t)])
 print('Best contiguous',best(data),'best group-aligned',max((2*h-n,h,n,i,t) for i,t in trials if i%5==0 for h,n in [score(data,t)]))
 print('unaltered',score(data,text[-15:]))
 rng=random.Random(19200214)
 null=[best(''.join(rng.sample(data,15)))[0] for _ in range(999)]
 print('null at least as good',sum(x>=best(data)[0] for x in null),'of',len(null))
for g in (data[:5],data[5:10],data[10:]):
 print(g)
 print(sorted([(2*h-n,h,n,i,t) for i in range(len(text)-4) for t in [text[i:i+5]] for h,n in [score(g,t)]], reverse=True)[:6])
for j in (11,17,20,7):
 print('col',j+1, ''.join(a[j].get(i,'.') for i in range(40)))
for i,row in enumerate(grid[30:]):
 print(i+31,row[:11]+'['+data[i]+']'+row[12:])
