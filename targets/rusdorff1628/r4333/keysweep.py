import glob, os, re, sys
import pathlib
REPO=str(pathlib.Path(__file__).resolve().parents[3])   # the repository root
sys.path.insert(0, REPO)
from lang import lm
M = lm.load('de-1640s', order=4, spaces=False)
nums=[]
for l in open('transcription.txt',encoding='utf8'):
    if l.startswith('#'): continue
    l=re.sub(r'^\d+\s','',l); l=re.sub(r'\[[^\]]*\]',' ',l)
    nums+= [int(x) for x in re.findall(r'\d+',l)]
nums=[n for n in nums if n<=110]
res=[]
files=[f for pat in ('key*.tsv','alpha*.tsv','*key*.tsv','key*.txt') for f in glob.glob(os.path.join(REPO,'targets','*',pat))+glob.glob(os.path.join(REPO,'targets','*','*',pat))]
files=sorted(set(files)); print(len(files),'key files')
for kf in files:
    key={}
    try: lines=open(kf,encoding='utf8',errors='ignore').read().splitlines()
    except Exception: continue
    for line in lines:
        if line.startswith('#'): continue
        parts=re.split(r'\t| - |=|,',line.strip())
        if len(parts)<2: continue
        a,b=parts[0].strip(),parts[1].strip().rstrip('?').lower()
        if a.isdigit() and re.fullmatch(r'[a-zäöüß]{1,2}',b): key.setdefault(int(a),b)
        elif b.isdigit() and re.fullmatch(r'[a-zäöüß]{1,2}',a.lower()): key.setdefault(int(b),a.lower())
    if len(key)<15: continue
    for sh in range(-40,41):
        dec=''.join(key.get(n+sh,'') for n in nums); cov=sum(1 for n in nums if n+sh in key)/len(nums)
        if cov<0.75 or len(dec)<60: continue
        res.append((M.per_char(lm.norm(dec,'latin',spaces=False) if hasattr(lm,'norm') else dec),cov,sh,os.path.relpath(kf,REPO+'/targets'),dec[:70]))
res.sort(reverse=True)
for r in res[:12]: print(f'{r[0]:.2f} cov {r[1]:.0%} shift {r[2]:+d} {r[3]}  {r[4]}')
print('n candidates',len(res))
