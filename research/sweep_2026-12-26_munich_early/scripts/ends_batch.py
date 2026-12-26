"""Outer leaves of many books: first five and last five leaves (pastedowns and flyleaves included, boards, spines and colour charts not), 540 px.
Near-blank pages are left out of the sheet but logged. Args: list file (lines 'clm bsb'), minutes. Resumable; log in seen.jsonl"""
import sys,re,json,time,os
from mdz import man,img,sheet
from PIL import Image,ImageFilter,ImageChops,ImageStat
def ink(i):
    g=i.convert('L').resize((300,int(300*i.height/i.width))); w,h=g.size; g=g.crop((w//8,h//12,w*7//8,h*11//12))
    d=ImageChops.subtract(g.filter(ImageFilter.GaussianBlur(9)),g); return sum(d.histogram()[14:])/(g.width*g.height)
def pick(L):
    lab=[l for l in L if re.match(r'(\d|[IVXivx]+[rv\b])',l)]; many=len(lab)>len(L)*.6
    bad=re.compile(r'(?i)deckel|r.{1,2}cken|schnitt|farb|kante|einband')
    v=[n for n,l in enumerate(L,1) if not bad.search(l) and not (many and re.match(r'^\(\d+\)$',l.strip()))]
    return v[:5]+[x for x in v[-5:] if x not in v[:5]]
T0=time.time(); done={json.loads(l)['clm'] for l in open('seen.jsonl',encoding='utf8')} if os.path.exists('seen.jsonl') else set()
for l in open(sys.argv[1],encoding='utf8'):
    if time.time()-T0>60*float(sys.argv[2]): print('time'); break
    c,b=l.split()[:2]
    if c in done: continue
    t,L=man(b)
    if not L: print('no manifest',c,b); continue
    v=pick(L); P=[(k,img(b,k,540)) for k in v]; ok=[(k,i) for k,i in P if i]; keep=[(k,i) for k,i in ok if ink(i)>0.004]
    if keep: sheet(f'sheets/e_{c}.jpg',[(f'{c} #{k} {L[k-1]}',i) for k,i in keep],5)
    r=dict(clm=c,bsb=b,title=t,n=len(L),shown=[L[k-1] for k,_ in keep],blank=[L[k-1] for k,i in ok if (k,i) not in keep],missing=[k for k,i in P if not i])
    open('seen.jsonl','a',encoding='utf8').write(json.dumps(r,ensure_ascii=False)+'\n'); print(c,len(L),'shown',len(keep),'blank',r['blank'],r['missing'],flush=True)
print('end',round(time.time()-T0))
