import sys;sys.path.insert(0,'dd')
import ctypes,json,time,http.client,urllib.parse,numpy as np,duckdb,threading,concurrent.futures as cf,struct,os
L=ctypes.CDLL('./sn.dll');L.dec.restype=ctypes.c_long;B=65536
R=json.load(open('meta96.json'))
def cdn(i):
    c=http.client.HTTPSConnection('huggingface.co',timeout=30);c.request('HEAD','/datasets/PleIAs/French-PD-Newspapers/resolve/main/'+urllib.parse.quote(PATHS[i]));return c.getresponse().getheader('Location')
_J=json.load(open('cdn.json'));PATHS=[x[0] for x in _J]
con=duckdb.connect(config={'extension_directory':'ext'});con.execute("LOAD httpfs;SET threads=2;SET http_timeout=60")
NET=[0]
def rng(u,a,b):
    p=urllib.parse.urlsplit(u)
    for k in range(6):
        try:
            c=http.client.HTTPSConnection(p.netloc,timeout=60);c.request('GET',p.path+'?'+p.query,headers={'Range':'bytes=%d-%d'%(a,b)});r=c.getresponse();d=r.read()
            if r.status==206:NET[0]+=len(d);return d
        except Exception as e:pass
        time.sleep(2+3*k)
    raise IOError('range failed')
def dec(d):
    cap=len(d)*4+B*3;o=ctypes.create_string_buffer(cap);bad=ctypes.c_long();last=ctypes.c_long()
    n=L.dec(d+b'\0'*70001,len(d)+70001,o,cap,ctypes.byref(bad),ctypes.byref(last));return o.raw[B:n],bad.value,last.value-B
def docs(t):
    z=np.flatnonzero(np.frombuffer(t,dtype=np.uint8)==0);P=[]
    for j,q in enumerate(z):
        if j+1<len(z) and z[j+1]==q+1:continue
        p=int(q)-3
        if p>=0:
            n=struct.unpack('<I',t[p:p+4])[0]
            if 0<n<40000000:P.append((p,n))
    return P
def job(i,rows):
    u=cdn(i);c=con.cursor();c.execute('SET allow_asterisks_in_http_paths=true')
    m=c.execute("select data_page_offset,total_compressed_size from parquet_metadata(?) where path_in_schema='complete_text'",[u]).fetchone()
    cc=np.array([x[0] or 0 for x in c.execute("select character_count from read_parquet(?,file_row_number=true) order by file_row_number",[u]).fetchall()],dtype=float)
    by=cc*1.036+4;cum=np.concatenate([[0],np.cumsum(by)]);rat=m[1]/cum[-1];out={}
    def probe(pos,size):
        a=max(0,min(int(pos-size/2),m[1]-size));d=rng(u,m[0]+a,m[0]+min(m[1],a+size)-1);t,bad,last=dec(d);return a,len(d),t
    def match(t,guess):
        P=docs(t);S=[n for (p,n),(p2,_) in zip(P,P[1:]) if abs(p+4+n-p2)<4]
        ok=[k for k in range(len(P)-1) if P[k][0]+4+P[k][1]==P[k+1][0]]
        if len(ok)<2:return None
        k0=ok[0];seq=[]
        for k in range(k0,len(P)-1):
            if k not in ok:break
            seq.append(P[k][1])
        if len(seq)<3:return None
        s=np.log(np.array(seq,float));lo=0;hi=len(cc)-len(seq);l=np.log(np.maximum(cc,1)*1.036)
        e=[np.abs(l[r:r+len(seq)]-s).mean() for r in range(lo,hi)];r=lo+int(np.argmin(e));return (r,P[k0][0],min(e),len(seq))
    for row in rows:
        g=cum[row]*rat;sz=1200000;got=None
        for tr in range(8):
            a,n,t=probe(g+by[row]*rat/2,sz);mm=match(t,row if tr==0 else row)
            if mm and mm[2]<.03:
                r0,p0,_,_=mm;P=dict(docs(t))
                q=p0;r=r0
                if r0<=row:
                    while q in P and r<row:q=q+4+P[q];r+=1
                    if r==row and q in P and q+4+P[q]<=len(t):got=t[q+4:q+4+P[q]];break
                loc=n/len(t);g=a+(p0*loc)+(cum[row]-cum[r0])*rat;sz=int(max(900000,by[row]*rat*2.2+500000)) if abs(row-r0)<60 else 1200000
            else:sz=min(sz*2,6000000)
        out[row]=got.decode('utf-8','replace') if got else None
    return i,out
def run(titles,d0,d1,name,workers=int(os.environ.get("WK","5"))):
    W={}
    for r in R:
        if r[1] in titles and d0<=r[2]<=d1:W.setdefault(r[0],[]).append(r)
    done=json.load(open(name,encoding='utf-8')) if os.path.exists(name) else {};t=time.time()
    todo={i:[r[4] for r in v if r[3] not in done] for i,v in W.items()};todo={i:v for i,v in todo.items() if v};meta={(r[0],r[4]):r for v in W.values() for r in v}
    miss=0;sv=time.time()
    with cf.ThreadPoolExecutor(workers) as ex:
        fs=[ex.submit(job,i,v) for i,v in list(todo.items())[:int(os.environ.get('MAX','9999'))]]
        for f in cf.as_completed(fs):
            try:i,o=f.result()
            except Exception as e:print('err',str(e)[:60],flush=True);continue
            for row,tx in o.items():
                r=meta[(i,row)]
                if tx:done[r[3]]=[r[1][:12],r[2],tx]
                else:miss+=1
            if time.time()-sv>25:json.dump(done,open(name+'.tmp','w',encoding='utf-8'),ensure_ascii=False);os.replace(name+'.tmp',name);sv=time.time();print(len(done),miss,'%.0fs %.0f MB'%(time.time()-t,NET[0]/1e6),flush=True)
    json.dump(done,open(name,'w',encoding='utf-8'),ensure_ascii=False);print(name,'have',len(done),'missed',miss,'%.0fs %.0f MB'%(time.time()-t,NET[0]/1e6),flush=True)
if __name__=='__main__':run(sys.argv[2].split('|'),sys.argv[3],sys.argv[4],sys.argv[1])
