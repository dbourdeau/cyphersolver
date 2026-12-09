import re,sys
import pathlib
REPO=str(pathlib.Path(__file__).resolve().parents[3])   # the repository root
sys.path.insert(0,REPO)
from lang import lm
M=lm.load('de-1640s',order=4,spaces=False)
cons='bcdfghklmnpqrstwxz'; vow='aeiou'
key={}
for i,c in enumerate(cons): key[1+i]=c; key[60-i]=c; key[61+i]=c
for i,v in enumerate(vow): key[19+i]=v; key[30-i]=v; key[31+i]=v; key[42-i]=v
key[80]='e'
nums=[]
for l in open('transcription.txt',encoding='utf8'):
    if l.startswith('#'): continue
    l=re.sub(r'^\d+\s','',l); l=re.sub(r'\[[^\]]*\]',' ',l); nums+=[int(x) for x in re.findall(r'\d+',l)]
nums=[n for n in nums if n<=110]
res=[]
for sh in range(-45,46):
    d=''.join(key.get(n+sh,'') for n in nums)
    if len(d)>80: res.append((M.per_char(d),sh,len(d),d[:90]))
res.sort(reverse=True)
for r in res[:6]: print(f'{r[0]:.2f} shift {r[1]:+d} n={r[2]} {r[3]}')
