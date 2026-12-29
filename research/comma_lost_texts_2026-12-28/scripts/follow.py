import json,os,sys,time,collections
from concurrent.futures import ProcessPoolExecutor,FIRST_COMPLETED,wait
D='C:/Users/dbour/comma-corpus/data/';H='C:/Users/dbour/comma-corpus/hunt/'
SZ=[3652497716,3293308741,4696194251,4583788162,4435360644,4014749471,2145096365]
def work(a):
    from m import scan
    i,o,n=a;hits=[];ms=ch=bad=0
    with open(D+f'parts_000{i}.jsonl','rb') as f:
        f.seek(o);b=f.read(n)
    q=o
    for l in b.split(b'\n'):
        if l.strip():
            try:d=json.loads(l)
            except Exception:bad+=1;q+=len(l)+1;continue
            ms+=1
            for part in('text','margins'):
                t=str(d.get(part) or '');ch+=len(t)
                for h in scan(t)[1]:hits.append(dict(file=i,off=q,part=part,ms=d.get('shelfmark'),date=d.get('notBefore'),man=d.get('iiif_manifest'),bib=d.get('biblissima_id'),id=h[0],work=h[1],carrier=h[2],score=h[3],pos=h[4],ctx=h[5]))
        q+=len(l)+1
    return a,ms,ch,bad,hits
def nxt(i,o):
    p=D+f'parts_000{i}.jsonl'
    s=os.path.getsize(p) if os.path.exists(p) else 0
    n=32<<20
    while s>o:
        n=min(n,s-o)
        with open(p,'rb') as f:f.seek(o);b=f.read(n)
        if o+n==SZ[i]:return n
        k=b.rfind(b'\n')
        if k>=0 and n>=(32<<20):return k+1
        if o+n==s:return 0
        n*=2
    return 0
if __name__=='__main__':
    off=[0]*7;run=set();tot=[0,0,0,0];last=0;idle=time.time()
    out=open(H+'hits.jsonl','w',encoding='utf8')
    with ProcessPoolExecutor(4) as ex:
        while run or off!=SZ:
            for i in range(7):
                while len(run)<8 and off[i]<SZ[i]:
                    n=nxt(i,off[i])
                    if not n:break
                    run.add(ex.submit(work,(i,off[i],n)));off[i]+=n;idle=time.time()
            if run:
                done,run=wait(run,timeout=5,return_when=FIRST_COMPLETED)
                for r in done:
                    a,ms,ch,bad,h=r.result();tot=[tot[0]+ms,tot[1]+ch,tot[2]+bad,tot[3]+a[2]]
                    for x in h:out.write(json.dumps(x,ensure_ascii=False)+'\n')
                    out.flush()
            else:time.sleep(10)
            if time.time()-idle>3600:print('STALLED',off);sys.exit(1)
            if time.time()-last>60:
                last=time.time();json.dump(dict(mss=tot[0],chars=tot[1],bad=tot[2],bytes=tot[3],of=sum(SZ)),open(H+'progress.json','w'))
    json.dump(dict(mss=tot[0],chars=tot[1],bad=tot[2],bytes=tot[3],of=sum(SZ)),open(H+'progress.json','w'))
    print('DONE',tot)
