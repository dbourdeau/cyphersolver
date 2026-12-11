import re, sys, collections, math
import pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[3]))
toks=[]
for l in open('transcription.txt',encoding='utf8'):
    if l.startswith('#'): continue
    l=re.sub(r'^\d+\s','',l)
    for t in re.findall(r'\[[^\]]*\]|\d+\??',l):
        toks.append(t)
nums=[int(t.rstrip('?')) for t in toks if t[0]!='[']
print(len(nums),'numbers;',len(set(nums)),'distinct; min',min(nums),'max',max(nums))
small=[n for n in nums if n<=110]
c=collections.Counter(small); print(c.most_common(14))
print('missing in 8..103:',[n for n in range(8,104) if n not in c])
def ioc(xs):
    c=collections.Counter(xs); N=len(xs); return sum(v*(v-1) for v in c.values())/(N*(N-1))
print('IoC raw',round(ioc(small),4))
for p in range(15,36): print(p, round(ioc([n%p for n in small]),4), end=' | ')
print()
