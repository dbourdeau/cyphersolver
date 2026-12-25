"""python mock_test.py [quick|gap]  Every stop case of retry_fetch.py against a server on 127.0.0.1. Nothing leaves the machine."""
import http.server, json, os, random, re, shutil, subprocess, sys, tempfile, threading, time
from urllib.parse import parse_qs, urlparse
HERE=os.path.dirname(os.path.abspath(__file__)); hits=[]
W='https://www.loc.gov/resource/sn83030313/%s/ed-1/?fo=json&sp=%d'; X='https://tile.loc.gov/text-services/word-coordinates-service?segment=/%s&format=alto_xml&full_text=1'
J='https://tile.loc.gov/storage-services/%s.jp2'; Q='https://www.loc.gov/collections/chronicling-america/?q=%s&fo=json'
def issue(date,sp,nxt=True):
    import datetime as D; d=D.date.fromisoformat(date); f=lambda k:W%(d+D.timedelta(k),1)
    return json.dumps(dict(item={'a':1},resource={'url':f'https://www.loc.gov/resource/sn83030313/{date}/ed-1/'},pagination={'of':8},page=[{'url':J%f'{date}-{sp}'},{'fulltext_service':X%f'{date}-{sp}'}],next_resource={'url':f(1)},previous_resource={'url':f(-1)})).encode()
FILL='The committee met last evening at the hotel and heard the report of the treasurer upon the expenses of the year.\n'*12
AD='PERSONAL.\nMARY--Gsv nlmvb droo yv ovug drgs gsv xovip zhp uli gsv kzixvo nzipvw\ndrgs z ivw xilhh. YOUR FRIEND.\nWILL THE LADY WHO TOOK THE BROADWAY STAGE CALL AT 12 BOND ST.\n'
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def out(self,c,ct,b,extra=(),cl=None):
        self.send_response(c); self.send_header('Content-Type',ct); self.send_header('Content-Length',str(cl or len(b)))
        for k,v in extra: self.send_header(k,v)
        self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        u=parse_qs(urlparse(self.path).query).get('u',[''])[0]; kind=urlparse(self.path).path[1:]; hits.append((time.time(),kind,u,self.headers.get('User-Agent')))
        js='application/json'; m=re.search(r'CASE-([a-z0-9]+)',u); c=m and m.group(1)
        if c and c.isdigit() and c!='200': return self.out(int(c),'text/html',b'<html>no</html>',[('Location','/elsewhere')] if c=='301' else [])
        if c=='html': return self.out(200,'text/html',b'<html>Just a moment...</html>')
        if c=='htmlasjson': return self.out(200,js,b'<html>challenge</html>')
        if c=='list': return self.out(200,js,b'[]')
        if c=='nokeys': return self.out(200,js,b'{"x":1}')
        if c=='empty': return self.out(200,js,b'')
        if c=='hang': time.sleep(6); return
        if c=='short': return self.out(200,js,b'{"item":',cl=500)
        if c=='reset': self.connection.close(); return
        if kind=='image': return self.out(200,'image/jp2',b'<html>' if c=='notimage' else b'\x00\x00\x00\x0cjP  \r\n\x87\n'+b'0'*50)
        if kind=='search': return self.out(200,js,b'{"results":[]}')
        if kind=='text':
            d=re.search(r'(\d{4}-\d\d-\d\d)-(\d+)',u); n=int(d[1][-2:]) if d else 0
            return self.out(200,js,json.dumps({'seg':{'full_text':(AD if d and d[2]=='1' and n%3==0 else '')+FILL,'height':1,'width':1}}).encode())
        d=re.search(r'/(\d{4}-\d\d-\d\d)/',u); sp=re.search(r'sp=(\d+)',u); self.out(200,js,issue(d[1] if d else '1874-01-01',int(sp[1])))
class S(http.server.ThreadingHTTPServer): daemon_threads=True
srv=S(('127.0.0.1',0),H); threading.Thread(target=srv.serve_forever,daemon=True).start(); MOCK=f'http://127.0.0.1:{srv.server_port}'
def child(code,state): return subprocess.run([sys.executable,'-c',f"import sys; sys.path.insert(0,{HERE!r}); from retry_fetch import *\n{code}"],capture_output=True,text=True,timeout=600)
OK=W%('1874-01-01',1); res=[]
def case(name,url,kind,mock=MOCK,to=2):
    st=tempfile.mkdtemp(prefix='mock_'); hits.clear(); mk=lambda m: f"d=Door({st!r},mock={m!r},gap_item=0.05,gap_search=0.05,timeout={to})\n"
    r=child(mk(MOCK)+f"d.get({OK!r},'issue')\nd.mock={mock!r}\nd.get({url!r},{kind!r})\nd.get({W%('1874-01-02',1)!r},'issue')\nprint('WENT ON')",st); n=len(hits)
    r2=child(mk(MOCK)+f"d.get({W%('1874-01-03',1)!r},'issue')\nprint('WENT ON')",st); n2=len(hits)
    want=1 if mock!=MOCK else 2
    ok=r.returncode==9 and r2.returncode==9 and n==want and n2==n and os.path.exists(st+'/STOP') and not os.path.exists(st+'/lock') and 'WENT ON' not in r.stdout+r2.stdout and {h[3] for h in hits}=={'newspaper-research/1.0'}
    why=open(st+'/STOP').read().split(' ',2)[-1].strip()[:95] if os.path.exists(st+'/STOP') else 'NO STOP '+r.stderr[-200:]
    res.append(ok); print('PASS' if ok else 'FAIL',f'{name:34}',f'exit {r.returncode}, second run exit {r2.returncode}, requests {n} then {n2-n} |',why.split(' https')[0],flush=True); shutil.rmtree(st)
C=lambda c:W%('CASE-'+c,1)
mode=sys.argv[1] if len(sys.argv)>1 else 'quick'
if mode=='quick':
    for c in ('403','404','429','500','503','204','301'): case(f'status {c}',C(c),'issue')
    for c,n in (('html','200 HTML page'),('htmlasjson','200 HTML sent as JSON'),('list','200 JSON list'),('nokeys','200 issue JSON without keys'),('empty','200 empty body'),('hang','timeout'),('short','body cut short'),('reset','connection dropped')): case(n,C(c),'issue')
    case('connection refused',C('200'),'issue',mock='http://127.0.0.1:9')
    case('503 on a page text',X%'CASE-503','text'); case('404 on a page text',X%'CASE-404','text'); case('200 text JSON without full_text',X%'CASE-nokeys','text'); case('503 on a search',Q%'CASE-503','search'); case('200 search without results',Q%'CASE-nokeys','search'); case('200 that is not an image',J%'CASE-notimage','image')
    # guards that must send nothing
    st=tempfile.mkdtemp(prefix='mock_'); hits.clear()
    r=child(f"d=Door({st!r})",st); ok='not before' in r.stderr and not hits; res.append(ok); print('PASS' if ok else 'FAIL','real host today refused by date      |',r.stderr.strip()[-60:])
    r=child(f"import datetime,retry_fetch\nretry_fetch.NOT_BEFORE=datetime.datetime(2000,1,1)\nurllib.request.build_opener=None\nd=Door({st!r})\nprint('OPEN')",st); ok=r.returncode==9 and 'OPEN' not in r.stdout; res.append(ok); print('PASS' if ok else 'FAIL','STOP files now on disk block the real run |',r.stdout.strip()[-90:])
    for u,k in (('https://www.loc.gov/search/?fo=json','search'),('https://www.loc.gov/collections/chronicling-america/datasets/?fo=json','search'),(W.replace('fo=json&','')%('1874-01-01',1),'issue'),('https://example.org/x?fo=json','issue')):
        s2=tempfile.mkdtemp(prefix='mock_'); r=child(f"d=Door({s2!r},mock={MOCK!r})\nd.get({u!r},{k!r})",s2); ok='outside the limits' in r.stderr and not hits; res.append(ok); print('PASS' if ok else 'FAIL','URL refused, nothing sent |',u)
    s3=tempfile.mkdtemp(prefix='mock_'); r=child(f"d=Door({s3!r},mock={MOCK!r},gap_item=0.4,max_seconds=1.5)\nn=0\nwhile d.get(f'https://www.loc.gov/resource/sn83030313/1874-01-01/ed-1/?fo=json&sp={{n+1}}','issue'): n+=1\nprint(n,d.n)",s3); ok=r.stdout.split()==['4','4'] and len(hits)==4; res.append(ok); print('PASS' if ok else 'FAIL','time cap (1.5 s, 0.4 s gap) ends quietly |',r.stdout.strip(),len(hits))
    s4=tempfile.mkdtemp(prefix='mock_'); hits.clear(); r=subprocess.run([sys.executable,HERE+'/retry_run.py','--mock',MOCK,'--state',s4,'--gap','0'],capture_output=True,text=True,encoding='utf8',timeout=600); k=[(h[1],h[2]) for h in hits]
    ok=r.returncode==0 and len(k)==len(set(k)) and 'search' not in {x for x,_ in k} and os.path.exists(s4+'/columns.txt'); res.append(ok); L=r.stdout.strip().split('\n')
    from collections import Counter
    print('PASS' if ok else 'FAIL',f'whole run on the mock: {len(k)} requests, none twice, no search |',L[-1],Counter(re.match(r'\S+ ([A-G]) ',x)[1] for x in L if re.match(r'\S+ [A-G] ',x)),r.stderr[-300:]); print('   sample:',*[x for x in L if 'COLUMN' in x][:1])
if mode=='gap':
    for kind,us,g in (('issue',[W%('1874-01-0%d'%i,1) for i in (1,2,3)],8),('text',[X%f'g{i}' for i in (1,2,3)],8),('search',[Q%f'g{i}' for i in (1,2)],240)):
        st=tempfile.mkdtemp(prefix='mock_'); hits.clear(); child(f"d=Door({st!r},mock={MOCK!r},gap_item=GAP_ITEM,gap_search=GAP_SEARCH)\nfor u in {us!r}: d.get(u,{kind!r})",st)
        gaps=[b[0]-a[0] for a,b in zip(hits,hits[1:])]; ok=len(gaps)==len(us)-1 and min(gaps)>=g; res.append(ok); print('PASS' if ok else 'FAIL',f'real gap, {kind}: ',[f'{x:.2f} s' for x in gaps],flush=True)
print('result:','pass' if all(res) else 'FAIL',f'{sum(res)}/{len(res)}')
