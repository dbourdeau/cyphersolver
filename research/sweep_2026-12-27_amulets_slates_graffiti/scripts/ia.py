"""ia.py <identifier> [regex] [context]: OCR text of an archive.org item (via its metadata), cached; prints regex contexts."""
import sys, json, re, os, time, urllib.request, urllib.parse
sys.stdout.reconfigure(encoding='utf-8')
D="C:/Users/dbour/AppData/Local/Temp/claude/s/525473020022/scratchpad/w4_amulets/ia"; os.makedirs(D,exist_ok=True)
i=sys.argv[1]; f=os.path.join(D,re.sub(r'\W+','_',i)[:90]+'.txt')
def g(u): time.sleep(2); return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"manuscript-research-script/1.0"}),timeout=100).read()
if not os.path.exists(f):
    m=json.loads(g('https://archive.org/metadata/'+urllib.parse.quote(i)))
    t=[x['name'] for x in m.get('files',[]) if x['name'].endswith('_djvu.txt')]
    if not t: print(i,'no text',m.get('metadata',{}).get('access-restricted-item')); sys.exit()
    try: open(f,'wb').write(g('https://archive.org/download/%s/%s'%(urllib.parse.quote(i),urllib.parse.quote(t[0]))))
    except Exception as e: print(i,'ERR',e,m.get('metadata',{}).get('access-restricted-item')); sys.exit()
s=open(f,encoding='utf-8',errors='replace').read(); print('==',i,len(s))
if len(sys.argv)>2:
    c=int(sys.argv[3]) if len(sys.argv)>3 else 600; e=-1
    for m in re.finditer(sys.argv[2],s,re.I):
        if m.start()<e: continue
        e=m.end()+c; print('--- @%d'%m.start()); print(re.sub(r'\n\s*\n+','\n',s[max(0,m.start()-c):e]))
