"""Stream the CoMMA ALTO files and keep only what the searches need: page size, zones, lines (box and text).
usage: extract.py <listing.json> <outdir> [workers]   One gzip JSONL per 100 manuscripts; finished chunks are skipped."""
import json,io,tarfile,re,html,gzip,sys,os,time,urllib.request,urllib.parse,urllib.error,concurrent.futures as cf
B='https://huggingface.co/datasets/comma-project/alto-dataset/resolve/main/'
NUM=lambda k:re.compile(r'\b'+k+r'="(-?[\d.]+)"')
H,V,W,T=NUM('HPOS'),NUM('VPOS'),NUM('WIDTH'),NUM('HEIGHT')
TOK=re.compile(r'<TextBlock\b[^>]*>|</TextBlock>|<TextLine\b[^>]*>|<String\b[^>]*>')
def box(s):
    r=[]
    for p in (H,V,W,T):
        m=p.search(s); r.append(int(float(m[1])) if m else 0)
    return r
def page(name,x):
    lab=dict((i,l) for i,l in re.findall(r'<OtherTag\b[^>]*\bID="([^"]*)"[^>]*\bLABEL="([^"]*)"',x))
    tag=lambda s:lab.get((re.search(r'TAGREFS="([^" ]*)',s) or [0,''])[1],'')
    p=re.search(r'<Page\b[^>]*>',x); z=[];l=[];cur=-1
    for m in TOK.finditer(x):
        s=m[0]
        if s.startswith('<TextB'): z.append([tag(s)]+box(s)); cur=len(z)-1
        elif s.startswith('</'): cur=-1
        elif s.startswith('<TextL'): l.append([cur,tag(s)]+box(s)+[''])
        elif l:
            c=re.search(r'CONTENT="([^"]*)"',s)
            if c: l[-1][6]=(l[-1][6]+' '+html.unescape(c[1])).strip()
    return {'p':name,'w':box(p[0])[2] if p else 0,'h':box(p[0])[3] if p else 0,'z':z,'l':l}
def get(u):
    for k in range(7):
        try: return urllib.request.urlopen(B+urllib.parse.quote(u),timeout=90).read()
        except urllib.error.HTTPError as e:
            if e.code==404: raise
            time.sleep(min(300,15*2**k) if e.code==429 else 3*2**k)
        except Exception: time.sleep(3*2**k)
    raise IOError('gave up '+u)
def chunk(a):
    n,files,out=a;f=f'{out}/c{n:04d}.jsonl.gz'
    if os.path.exists(f): return n,0,[]
    bad=[];t=f+'.part'
    with gzip.open(t,'wt',encoding='utf8',compresslevel=4) as o:
        for u in files:
            try:
                P=[];man=''
                with tarfile.open(fileobj=io.BytesIO(get(u))) as tf:
                    for m in tf:
                        if not m.isfile(): continue
                        x=tf.extractfile(m).read().decode('utf8','replace')
                        if m.name.endswith('.xml'): P.append(page(m.name.split('/')[-1][:-4],x))
                        elif m.name.endswith('manifest.txt'): man=x.split('\n')[0].strip()
                P.sort(key=lambda q:int((re.match(r'f(\d+)',q['p']) or [0,0])[1]))
                o.write(json.dumps({'id':u.split('/')[-1][:-7],'src':u,'man':man,'pages':P},ensure_ascii=False)+'\n')
            except Exception as e: bad.append([u,repr(e)[:150]])
    os.replace(t,f); return n,len(files),bad
if __name__=='__main__':
    s=[x['rfilename'] for x in json.load(open(sys.argv[1]))['siblings'] if x['rfilename'].endswith('.gz')]
    u={}
    for x in sorted(s,key=lambda x:(not x.startswith('batch_'),x)): u.setdefault(x.split('/')[-1],x)
    L=sorted(u.values());J=[(i//100,L[i:i+100],sys.argv[2]) for i in range(0,len(L),100)]
    print(len(L),'manuscripts',len(J),'chunks',flush=True);t0=time.time()
    with cf.ProcessPoolExecutor(int(sys.argv[3]) if len(sys.argv)>3 else 6) as ex:
        for k,(n,c,bad) in enumerate(ex.map(chunk,J,chunksize=1)):
            if bad: open(sys.argv[2]+'/errors.jsonl','a').write(''.join(json.dumps(b)+'\n' for b in bad))
            if k%10==0: print(k,n,len(bad),round(time.time()-t0),'s',flush=True)
    print('done',round(time.time()-t0))
