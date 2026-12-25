"""python retry_run.py [--mock URL --state DIR]   One process, one request at a time, 3 hours at most. No searches are sent.
Order: A sample 12 front pages; B find the page of the personal column; C widen on known dates of the years where it turned up;
D neighbours of suspects by the next/previous links; E images asked for in images.txt; F walk by next-issue links into other years;
G unverified dates in other years, last, because one 404 ends the run."""
import argparse, json, os, re, sys, time
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from retry_fetch import Door, OLD
BASE='https://www.loc.gov/resource/sn83030313/{}/ed-1/?fo=json&sp={}'
def near(a,b,k):
    r=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,r[0]=r[0],i
        for j,y in enumerate(b,1): p,r[j]=r[j],min(r[j]+1,r[j-1]+1,p+(x!=y))
    return r[-1]<=k
def column(t):
    """start of an advertisement column headed PERSONAL (OCR slips allowed), not the gossip column Personal Intelligence"""
    pos=0
    for l in t.split('\n'):
        a=re.sub('[^A-Z]','',l.upper())
        if 7<=len(a)<=10 and near(a,'PERSONAL',2): return pos
        if re.match(r"\W{0,3}P[A-Z]RS[A-Z]NAL\b[\W_]{0,4}(?!\W*(INT|EXPL|PROP|EST|LIB|NOT|GOS))",l): return pos
        pos+=len(l)+1
class Run:
    def __init__(s,door,plan):
        import detect; s.find=detect.find; s.d=door; s.plan=plan; s.out=door.state; s.pages={}; s.where={}; s.sus=[]
    def full(s): print(time.strftime('%T'),'cap reached: finished without a stop',s.d.n,'requests',flush=True); s.d.close(); sys.exit(0)
    def issue(s,url):
        b=s.d.get(url,'issue')
        if b is None: s.full()
        return json.loads(b)
    def page(s,date,sp,url=None,tag=''):
        """issue JSON for one page, then the text URL that JSON gives"""
        s.images()
        j=s.issue(url or BASE.format(date,sp)); m=re.search(r'/(\d{4}-\d\d-\d\d)/ed-\d',(j['resource'].get('url') or '')); real=m.group(1) if m else date
        tx=[p['fulltext_service'] for p in j['page'] if isinstance(p,dict) and p.get('fulltext_service')]
        jp=[p['url'] for p in j['page'] if isinstance(p,dict) and str(p.get('url','')).endswith('.jp2')]
        of=(j.get('pagination') or {}).get('of') or 0
        nx={k:(j.get(k+'_resource') or {}).get('url') for k in ('next','previous')}
        rec=dict(date=real,sp=sp,of=of,tag=tag,text=tx[:1],jp2=jp[:1],**nx)
        if not tx: rec['note']='no text link in the JSON'; s.save(rec); return rec
        b=s.d.get(tx[0],'text')
        if b is None: s.full()
        t='\n'.join(v['full_text'] or '' for v in json.loads(b).values()); c=column(t); rec['chars']=len(t); rec['column']=c
        hits=[(round(z,1),k,a,e) for z,k,a,e in s.find(t)]; rec['hits']=[(z,k,t[a:e][:400]) for z,k,a,e in hits[:12]]
        if c is not None:
            s.where.setdefault(real[:4],{}).setdefault(sp,0); s.where[real[:4]][sp]+=1
            open(s.out+'/columns.txt','a',encoding='utf8').write(f'\n=== {real} p.{sp} ===\n{t[c:c+3500]}\n')
            if any(c<=a<=c+6000 for _,_,a,_ in hits): s.sus.append(rec)
        s.save(rec); return rec
    def save(s,rec):
        s.pages[rec['date'],rec['sp']]=rec; open(s.out+'/pages.jsonl','a',encoding='utf8').write(json.dumps(rec,ensure_ascii=False)+'\n')
        print(time.strftime('%T'),rec['tag'],rec['date'],'p.%d of %d'%(rec['sp'],rec['of']),'COLUMN' if rec.get('column') is not None else '-',[(z,k,x[:50].replace('\n','|')) for z,k,x in rec.get('hits',[])[:3]],flush=True)
    def images(s):
        """images.txt (date page, one a line) is written by the reader during the run; only links the run itself was given are used"""
        f=s.out+'/images.txt'
        if not os.path.exists(f): return
        for l in open(f).read().split('\n'):
            m=re.fullmatch(r'\s*(\d{4}-\d\d-\d\d)\s+(\d+)\s*',l); r=m and s.pages.get((m[1],int(m[2])))
            if r and r['jp2'] and len([1 for x in os.listdir(s.out) if x.endswith('.jp2')])<25:
                o=f"{s.out}/{m[1]}_{m[2]}.jp2"
                if not os.path.exists(o):
                    b=s.d.get(r['jp2'][0],'image')
                    if b is None: s.full()
                    open(o,'wb').write(b)
    def go(s):
        P=s.plan
        for d in P['A']: s.page(d,1,tag='A')
        for d in P['B']:                                                 # rest of one issue a year, until the column is met
            y=d[:4]
            if s.where.get(y): continue
            for sp in range(2,min(s.pages.get((d,1),{}).get('of') or 0,12)+1):
                if s.page(d,sp,tag='B').get('column') is not None: break
        for y in sorted(s.where,key=lambda y:-sum(s.where[y].values())):
            sp=max(s.where[y],key=s.where[y].get)
            for d in P['C'].get(y,[]):
                if (d,sp) in s.pages: continue
                p1=s.pages.get((d,1)) or s.page(d,1,tag='C')             # page 1 first: it gives the page count, so no page is guessed
                if sp>1 and sp<=(p1['of'] or 0): s.page(d,sp,tag='C')
        for r in s.sus[:12]:
            for way in ('previous','next'):
                q=r
                for _ in range(3):
                    if not q.get(way): break
                    q=s.page('?',1,url=q[way],tag='D')                  # the link opens page 1
                    if r['sp']!=1 and r['sp']<=(q['of'] or 0) and (q['date'],r['sp']) not in s.pages: s.page(q['date'],r['sp'],tag='D')
        s.images()
        for d in P['F']:
            q=s.pages.get((d,1)) or s.page(d,1,tag='F')
            for _ in range(P['F_steps']):
                if not q.get('next'): break
                q=s.page('?',1,url=q['next'],tag='F')
        for d in P['G']: s.page(d,1,tag='G')
        s.images(); print('plan finished',s.d.n,'requests',flush=True); s.d.close()
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--mock'); a.add_argument('--state'); a.add_argument('--gap',type=float,default=8.0); a=a.parse_args()
    if a.mock: d=Door(a.state,mock=a.mock,gap_item=a.gap,gap_search=a.gap)
    else: d=Door(OLD+'/retry_24dec')
    Run(d,json.load(open(HERE+'/retry_plan.json'))).go()
