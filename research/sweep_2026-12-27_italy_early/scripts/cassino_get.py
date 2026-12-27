# Monte Cassino codices on OMNES: old guard leaves, first 2 and last 5 pages, 1/8 size (about 460 px). Priority books first.
import urllib.request,urllib.error,time,os,sys,json,re
H={'User-Agent':'Mozilla/5.0 (compatible; research-script)'}
def get(u):
    try: return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=60).read()
    except urllib.error.HTTPError as e:
        print(e.code,u,flush=True)
        if e.code in (403,429): sys.exit()
    except Exception as e: print(e,u,flush=True)
    finally: time.sleep(2)
R=[l.rstrip('\n').split('\t') for l in open('omnes.tsv',encoding='utf8') if '_ams_' in l]
SZ='12.5'
P=[3,230,218,90,299,402,384,97,225,189,204,4,19,5,226,269,271,332,318,439,187,439,384,753,167,23,303,326,374,442,179]
def pr(r):
    n=int(r[0][-4:]); return (0,P.index(n)) if n in P else (1 if re.search('Benev|Carol|visig|roman',r[4]) else 2 if 'transiz' in r[4] else 9, n)
R.sort(key=pr); log=open('cassino_books.tsv','a',encoding='utf8')
for r in R:
    if pr(r)[0]==9: continue
    k=r[0][-4:]; d='cas/'+k
    if os.path.exists(d+'/done'): continue
    m=get('https://omnes.dbseret.com/montecassino/iiif/%s/manifest'%r[0])
    if not m: continue
    ids=re.findall(r'https://omnes\.dbseret\.com/montecassino/iiif/2/([^"/]+)(?=["/])',m.decode('utf8','replace')); ids=list(dict.fromkeys(ids))
    os.makedirs(d,exist_ok=True); json.dump(ids,open(d+'/ids.json','w'))
    n=len(ids); g=[i for i,x in enumerate(ids) if 'guardia' in x]; q=[i for i,x in enumerate(ids) if not re.search('guardia|piatto|dorso|taglio|color',x)]
    if not q: q=list(range(n))
    f=[i for i in g if i<q[0]][-2:]; e=[i for i in g if i>q[-1]][:2]; S=sorted(set(f+q[:2]+q[-5:]+e))
    for i in S:
        f='%s/%04d.jpg'%(d,i)
        if os.path.exists(f): continue
        b=get('https://omnes.dbseret.com/montecassino/iiif/2/%s/full/pct:%s/0/default.jpg'%(ids[i],SZ))
        if b: open(f,'wb').write(b)
    open(d+'/done','w').close(); log.write('\t'.join([k,r[3],r[4],str(n),ids[0] if ids else ''])+'\n'); log.flush()
print('DONE')
