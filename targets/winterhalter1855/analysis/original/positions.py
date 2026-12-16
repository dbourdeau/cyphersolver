"""Centres horizontaux relevés sur les deux agrandissements, en pixels.
Les hauteurs sont interpolées pour tenir compte de l'inclinaison des lignes.
"""
from pathlib import Path
from collections import Counter
import math
def read(name):return [list(map(int,l.split())) for l in Path(name+'.txt').read_text().splitlines() if l]
T,L=read('wff'),read('marges')
ids='1a 1b 1c 1d 2a 2b 2c 3a 3b'.split()
# Deux leçons photographiques, à garder parallèlement aux nombres de Friedman.
P=[t.copy() for t in T]; M=[m.copy() for m in L]
assert P[0][24]==53 and M[1][0]==52
P[0][24]=52
M[1][0]=51
X=[
[68,126,180,232,280,332,390,432,473,510,550,587,623,664,704,750,789,827,864,905,950,1001,1043,1084,1126,1164,1202],
[69,126,173,237,281,336,386,430,471,512,550,586,617,656,703,748,796,847,899,943,988,1024,1064,1116,1167],
[72,121,169,238,290,332,380,420,461,505,559,603,641,684,724,774,811,850,894,934,977,1017,1057,1105,1143,1190,1234,1288,1332,1368,1408],
[73,123,172,221,267,311,353,406,449,497,535,576,622,669,713,761,804,846,894,936,978,1028,1073,1115,1160],
[50,116,174,229,264,302,355,398,448,488,539,591,641,688,733,771,811,850,889,927,966,1012,1063],
[94,158,215,253,305,345,391,428,470,506,540,581,628,665,705,756,795,834,869,909,941,969,998,1034,1070,1115,1151,1183,1220,1255,1286],
[98,162,216,255,310,347,391,418,467,507,546,587,624,658,696,737,770,802,837,868,906,947,981,1014,1052,1082,1134,1181,1226,1266,1310],
[110,155,195,251,308,346,379,422,469,524,575,617,651,684,727,767,802,846,882,925,966,1006,1044,1085,1133,1171,1204,1254,1305],
[116,157,205,252,293,319,357,390,422,458,506,546,582,629,662,693,744,796,838,888,921,965,1006,1042,1083,1122,1155,1194,1250,1298,1339,1382,1415,1439,1476]]
Y=[(76,84,82),(189,166,79),(294,260,83),(400,365,84),(498,484,88),(42,71,55),(105,133,57),(166,201,60),(273,277,68)]
gname=['┘','⊔','└','⊐','□','⊏','┐','⊓','┌','>','∨','<','∧']
def glyph(n):return (n%10-1+(9 if n>=30 else 0),n//10%3)
def positions(t,a,b):return [i+1 for i in range(len(t)-1) if t[i:i+2]==[a,b]]
def pairtest(P,verbose=True):
 sets=Counter(x for t in P for x in set(zip(t,t[1:]+t[:1])))
 assert sets.most_common(1)==[((43,34),7)] and sets.most_common(2)[1][1]<7
 a=[t for t in P if (43,34) in zip(t,t[1:]+t[:1])]
 assert all(sum(x==(43,34) for x in zip(t,t[1:]+t[:1]))==1 for t in a)
 sizes=[len(t) for t in a]
 starts=[positions(t,43,34)[0]for t in a]
 d=max(starts)-min(starts)
 count=sum(math.prod(max(0,min(i+d,l-1)-i+1) for l in sizes)-math.prod(max(0,min(i+d,l-1)-i)for l in sizes)for i in range(1,min(sizes)))
 total=math.prod(sizes)
 if verbose:print('Positions',starts,'Écart',d,'Rotations',count,total, count/total)
 return count,total
def matches(y):
 return [(i+1,j+1,'direct' if t[j:j+len(y)]==y else 'inverse') for i,t in enumerate(P) for j in range(len(t)-len(y)+1) if t[j:j+len(y)] in (y,y[::-1])]
def tag(t):return ' '.join('%02d'%i for i in t)
if __name__=='__main__':
 assert list(map(len,X))==list(map(len,T))
 assert len(set(sum(P+M,[])))==len(set(sum(T+L,[])))==35
 for arr,n in ((P,'bas-photo'),(M,'marges-photo')):
  Path(n+'.txt').write_text(''.join(tag(t)+'\n'for t in arr))
 for j,t in enumerate(P):print(j+1,len(t),positions(t,43,34))
 for j,y in enumerate(M):print(ids[j],tag(y),matches(y))
 pairtest(P);pairtest(T)
