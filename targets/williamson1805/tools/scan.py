import json,gzip,re,os,sys,urllib.request,math,random
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
C='''14.31 14.50 20.16 33.15 35.31 42.33 48.2 66.3 68.37 76.38 77.44 92.38 99.6 127.10 143.28 162.22 164.4 185.5 191.23 211.15 235.1 236.33 246.16 268.1 273.38 279.14 279.40 281.31 285.25 290.46 302.24 303.38 305.49 307.13 308.2 309.36 321.41 340.16 342.45 345.23 347.41 349.34 351.4 351.40 374.40 393.39 398.34 412.31 427.5 428.22 542.15 542.34 543.35 552.36 565.52 569.34 569.37 590.1 591.11 591.12 591.13 591.55'''.split()
C=[tuple(map(int,c.split('.'))) for c in C]
F=Counter()
for f in os.listdir('.'):
    if f.startswith('t_') and 'south' not in f: F.update(re.findall('[a-z]+',open(f,encoding='utf8',errors='ignore').read().lower()))
N=sum(F.values())
lf=lambda w: math.log10(F[w]+1)
def get(i,s):
    p='dd/'+i+s
    if not os.path.exists(p):
        r=urllib.request.urlopen(urllib.request.Request(f'https://archive.org/download/{i}/{i}{s}',headers={'User-Agent':'Mozilla/5.0'}),timeout=120).read();open(p,'wb').write(r)
    return gzip.decompress(open(p,'rb').read())
def leaves(i):
    t=get(i,'_hocr_searchtext.txt.gz').decode('utf8','replace');ix=json.loads(get(i,'_hocr_pageindex.json.gz'))
    out=[]
    for a,b,*_ in ix:
        tx=t[a:b].replace('ſ','s')
        c=[re.match(r"\W{0,2}([A-Za-z'’-]+)",l) for l in tx.split('\n')]
        h=[re.sub('[^a-z]','',m.group(1).lower()) for m in c if m]
        m=Counter(x[:1] for x in h if x).most_common(2)
        ok={x for x,n in m if n>.25*max(1,len(h))}
        out.append([x for x in h if x[:1] in ok and len(x)>1])
    return out
def run(i):
    try:
        L=leaves(i);n=len(L)
        S={}
        # tables of max logfreq in a window, and baseline for leaf
        for k in range(-10,70):
            s=c=0
            for p,e in C:
                q=p+k
                if 0<=q<n and len(L[q])>15:
                    h=L[q]; w=h[max(0,e-4):e+3]
                    if not w: continue
                    base=sum(map(lf,h))/len(h)
                    s+=max(map(lf,w))-0; c+=1
            S[k]=(s/c if c>45 else 0,c)
        v=sorted(((x[0],k,x[1]) for k,x in S.items()),reverse=True)
        g=[a for a,_,c in v if a]
        if len(g)<10: return (0,i,n,'few')
        mu=sum(g)/len(g);sd=(sum((x-mu)**2 for x in g)/len(g))**.5
        return ((v[0][0]-mu)/sd,i,n,round(v[0][0],2),v[0][1:],round(mu,2))
    except Exception as e: return (-1,i,0,str(e)[:50])
if __name__=='__main__':
    ids=sys.argv[1:] or [x['identifier'] for x in json.load(open('dl.json')) if 560<=int(x.get('imagecount')or 0)<=900 ]
    if not sys.argv[1:]:
        T={x['identifier']:str(x.get('title')) for x in json.load(open('dl.json'))}
        ids=[i for i in ids if re.search('english|spelling|pronounc|entick|walker|sheridan|johnson|perry|bailey|dyche|barclay|fenning|ash|webster|anglo|anglois|french|francois',T[i],re.I)]
    print(len(ids),flush=True)
    with ThreadPoolExecutor(3) as ex: R=list(ex.map(run,ids))
    for r in sorted(R,key=lambda r:-r[0])[:40]: print(r)
    print(Counter(r[3] for r in R if r[0]<=0).most_common(8))
