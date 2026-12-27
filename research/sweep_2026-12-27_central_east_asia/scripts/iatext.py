"""Download archive.org djvu text and print cipher-word contexts. python iatext.py <outdir> <id|query:...> ..."""
import sys,json,time,re,os,urllib.parse,urllib.request
sys.stdout.reconfigure(encoding='utf-8')
H={'User-Agent':'research-client/1.0'}
def get(u,t=120): return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=t).read()
RE=re.compile(r"(?i)\b(cipher|cypher|cryptogr|cryptic|crypto|secret (script|writing|alphabet|letters|characters|code|sign)|code language|coded|encod|geheims|chiffr|undecipher|not (been )?decipher|unentziffer|ind[ée]chiffr|d[ée]chiffr|enigmatic|unknown (script|characters|alphabet)|numerical symbols for|transposed syll|reversed order)")
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
ids=[]
for a in sys.argv[2:]:
    if a.startswith('query:'):
        u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':a[6:]+' AND mediatype:texts','rows':200,'output':'json'})+'&fl[]=identifier'
        ids+=[d['identifier'] for d in json.loads(get(u))['response']['docs']]; time.sleep(2)
    else: ids.append(a)
for i in ids:
    p=os.path.join(out,i[:120]+'.txt')
    if not os.path.exists(p):
        try:
            m=json.loads(get('https://archive.org/metadata/'+i,60)); time.sleep(2)
            fs=[f['name'] for f in m.get('files',[]) if f['name'].endswith('_djvu.txt')]
            if not fs: print('@@',i,'no text',(m.get('metadata') or {}).get('title')); continue
            b=b''
            for f in fs[:6]:
                try: b+=get('https://archive.org/download/%s/%s'%(i,urllib.parse.quote(f)))
                except Exception as e: print('@@',i,f[:50],e)
                time.sleep(2)
            if not b: continue
            open(p,'wb').write(b)
        except Exception as e: print('@@',i,'ERR',e); time.sleep(2); continue
    t=re.sub(r'\s+',' ',open(p,encoding='utf-8',errors='replace').read())
    print('@@',i,len(t),flush=True); last=-999
    for x in RE.finditer(t):
        if x.start()-last<250: continue
        last=x.start(); print('   *',t[max(0,x.start()-170):x.end()+200])
