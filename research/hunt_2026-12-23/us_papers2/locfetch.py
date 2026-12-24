"""Only door to loc.gov. One request at a time, >=6.5 s after the end of the last; exits for good at the first refusal."""
import hashlib, json, os, sys, time, urllib.request, urllib.error
from urllib.parse import urlparse
D=os.path.dirname(os.path.abspath(__file__)); C=os.path.join(D,'cache')
STOP=os.path.join(D,'STOP'); LAST=os.path.join(D,'last'); LOCK=os.path.join(D,'lock'); LOG=os.path.join(D,'requests.log')
GAP=9
def _stop(why):
    open(STOP,'a',encoding='utf8').write(time.strftime('%F %T ')+why+'\n'); _unlock(); print('STOPPED:',why,flush=True); os._exit(9)
def _unlock():
    try: os.remove(LOCK)
    except OSError: pass
def allowed(u):
    p=urlparse(u)
    if p.scheme!='https': return False
    if p.netloc=='tile.loc.gov': return True
    if p.netloc=='www.loc.gov':
        if 'datasets' in p.path or p.path.startswith('/search'): return False
        return 'fo=json' in p.query and p.path.startswith(('/collections/chronicling-america/','/item/','/resource/'))
    return False
class NoRedir(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,h,newurl):
        if not allowed(newurl): _stop(f'redirect to a URL outside the limits: {newurl}')
        return None   # never followed: caller sees the 3xx
def cpath(u): return os.path.join(C,hashlib.sha1(u.encode()).hexdigest()[:20])
def fetch(u,kind):
    """kind: json | text | image. Returns bytes, or None for a plain 404/5xx (counted)."""
    if not allowed(u): raise SystemExit('URL outside the lane limits: '+u)
    p=cpath(u)
    if os.path.exists(p): return open(p,'rb').read()
    if os.path.exists(STOP): print('STOP file present, nothing sent'); os._exit(9)
    try: fd=os.open(LOCK,os.O_CREAT|os.O_EXCL|os.O_WRONLY)
    except FileExistsError: raise SystemExit('another request process holds the lock')
    os.write(fd,str(os.getpid()).encode()); os.close(fd)
    try:
        if os.path.exists(LAST): time.sleep(max(0,GAP-(time.time()-os.path.getmtime(LAST))))
        st,ct,b='ERR','',b''
        try:
            r=urllib.request.build_opener(NoRedir).open(urllib.request.Request(u,headers={'User-Agent':'newspaper-research/1.0'}),timeout=90)
            st,ct,b=r.status,r.headers.get('Content-Type',''),r.read()
        except urllib.error.HTTPError as x:
            st,ct=x.code,x.headers.get('Content-Type','')
            try: b=x.read()
            except Exception: pass
        except Exception as x: ct=repr(x)
        open(LAST,'w').close()
        open(LOG,'a',encoding='utf8').write(f'{time.strftime("%F %T")}\t{st}\t{len(b)}\t{ct[:40]}\t{u}\n')
        low=b.lower()
        if st in (403,429): _stop(f'{st} {u}')
        if st!=200 or 'html' in ct.lower():
            open(os.path.join(D,'error_body_%d.bin'%time.time()),'wb').write(b)
            if any(t in low for t in (b'captcha',b'just a moment',b'cf-chl',b'challenge-platform',b'cloudflare')): _stop(f'challenge page ({st}) {u}')
        if st==200:
            if kind=='json':
                try: json.loads(b)
                except Exception: _stop(f'200 but not JSON {u}')
            elif kind=='text' and 'html' in ct.lower(): _stop(f'200 HTML instead of text {u}')
            elif kind=='image' and not b[:4] in (b'\xff\xd8\xff\xe0',b'\xff\xd8\xff\xe1',b'\xff\xd8\xff\xdb',b'\x89PNG'): _stop(f'200 but not an image {u}')
            open(p,'wb').write(b); return b
        if st==404: return None
        open(os.path.join(D,'error_body_%d.bin'%time.time()),'wb').write(b)
        _stop(f'{st} {ct[:60]} {u}')
    finally: _unlock()
