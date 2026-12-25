"""The only door to loc.gov for the retry. One attempt per URL. ANY answer that is not a 200 of the expected type, and any timeout or
connection error, writes STOP and ends the whole program (exit code 9). No retries, no redirects."""
import datetime, hashlib, json, os, time, urllib.error, urllib.request
from urllib.parse import parse_qs, quote, urlparse
UA='newspaper-research/1.0'; GAP_ITEM=8.0; GAP_SEARCH=240.0; TIMEOUT=60
HERE=os.path.dirname(os.path.abspath(__file__)); OLD='C:/Users/dbour/AppData/Local/Temp/claude/s/588975942831/scratchpad/h3_us_papers2'
NOT_BEFORE=datetime.datetime(2026,12,24,5,0)
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): return None
class Door:
    def __init__(self,state,mock=None,max_seconds=3*3600,max_requests=900,gap_item=GAP_ITEM,gap_search=GAP_SEARCH,timeout=TIMEOUT):
        """mock: 'http://127.0.0.1:PORT' sends everything there instead (tests only). Gaps can be shortened only with a mock."""
        self.state=state; self.mock=mock; self.t0=time.time(); self.max_seconds=max_seconds; self.max_requests=max_requests; self.n=0; self.last=None; self.last_search=None
        if mock: assert mock.startswith('http://127.0.0.1:')
        else:
            gap_item=max(gap_item,GAP_ITEM); gap_search=max(gap_search,GAP_SEARCH)
            if datetime.datetime.now()<NOT_BEFORE: raise SystemExit(f'not before {NOT_BEFORE}: nothing sent')
        self.gi,self.gs,self.to=gap_item,gap_search,timeout; os.makedirs(state+'/cache',exist_ok=True)
        self.stops=[state+'/STOP']+([] if mock else [HERE+'/STOP',OLD+'/STOP']); self.check()
        try: fd=os.open(state+'/lock',os.O_CREAT|os.O_EXCL|os.O_WRONLY); os.write(fd,str(os.getpid()).encode()); os.close(fd)
        except FileExistsError: raise SystemExit('lock present: another run is active or was killed; nothing sent')
    def check(self):
        for s in self.stops:
            if os.path.exists(s): print('STOP file present, nothing sent:',s,flush=True); self.close(); os._exit(9)
    def close(self):
        p=self.state+'/lock'
        if os.path.exists(p) and open(p).read()==str(os.getpid()): os.remove(p)
    def log(self,*a): open(self.state+'/requests.log','a',encoding='utf8').write('\t'.join(map(str,(time.strftime('%Y-%m-%d %H:%M:%S'),)+a))+'\n')
    def stop(self,why,body=b''):
        open(self.state+'/STOP','a',encoding='utf8').write(time.strftime('%Y-%m-%d %H:%M:%S ')+why+'\n')
        if body: open(self.state+'/stop_body.bin','wb').write(body)
        print('STOPPED:',why,flush=True); self.close(); os._exit(9)
    @staticmethod
    def allowed(u,kind):
        p=urlparse(u); q=parse_qs(p.query)
        if p.scheme!='https': return False
        if kind=='text': return p.netloc=='tile.loc.gov' and p.path=='/text-services/word-coordinates-service' and q.get('full_text')==['1']
        if kind=='image': return p.netloc=='tile.loc.gov' and p.path.startswith('/storage-services/') and p.path.endswith('.jp2')
        if p.netloc!='www.loc.gov' or q.get('fo')!=['json']: return False
        return p.path.startswith('/resource/sn83030313/') if kind=='issue' else kind=='search' and p.path=='/collections/chronicling-america/'
    def path(self,u): return self.state+'/cache/'+hashlib.sha1(u.encode()).hexdigest()[:20]
    def get(self,u,kind):
        """kind issue | text | image | search. Returns the body, or None once the time or request cap is reached."""
        if not self.allowed(u,kind): raise SystemExit(f'URL outside the limits, nothing sent: {u}')
        p=self.path(u)
        if os.path.exists(p): return open(p,'rb').read()
        now=time.time(); wait=0 if self.last is None else self.gi-(now-self.last)
        if kind=='search' and self.last_search is not None: wait=max(wait,self.gs-(now-self.last_search))
        wait=max(0,wait)
        if self.n>=self.max_requests or now+wait-self.t0>=self.max_seconds: return None
        time.sleep(wait); self.check(); self.n+=1
        real=u if not self.mock else self.mock+'/'+kind+'?u='+quote(u,safe='')
        st,ct,b,err='ERR','',b'',None; start=time.time()
        try:
            r=urllib.request.build_opener(NoRedirect).open(urllib.request.Request(real,headers={'User-Agent':UA}),timeout=self.to)
            st,ct=r.status,r.headers.get('Content-Type',''); b=r.read()
            want=r.headers.get('Content-Length')
            if want and int(want)!=len(b): err=f'short body {len(b)} of {want}'
        except urllib.error.HTTPError as x:
            st,ct=x.code,x.headers.get('Content-Type','')
            try: b=x.read(400000)
            except Exception: pass
        except Exception as x: err=repr(x)[:150]
        self.last=time.time()
        if kind=='search': self.last_search=self.last
        self.log(st,len(b),f'{self.last-start:.1f}s',ct[:40],err or '',u)
        if err: self.stop(f'timeout or connection error: {err} {u}',b)
        if st!=200: self.stop(f'status {st} {u}',b)
        bad=self.wrong(b,ct,kind)
        if bad: self.stop(f'200 but {bad} {u}',b)
        open(p,'wb').write(b); return b
    @staticmethod
    def wrong(b,ct,kind):
        if kind=='image': return None if b[:12] in (b'\x00\x00\x00\x0cjP  \r\n\x87\n',) else 'not a JPEG 2000 image'
        if 'json' not in ct.lower(): return f'content type {ct!r}'
        try: d=json.loads(b)
        except Exception: return 'body is not JSON'
        if not isinstance(d,dict): return 'JSON is not an object'
        if kind=='issue' and not (d.get('resource') and d.get('page') and d.get('item')): return 'issue JSON without item, resource and page'
        if kind=='text' and not (d and all(isinstance(v,dict) and 'full_text' in v for v in d.values())): return 'text JSON without full_text'
        if kind=='search' and 'results' not in d: return 'search JSON without results'
