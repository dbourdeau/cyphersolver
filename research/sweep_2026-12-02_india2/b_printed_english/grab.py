import urllib.error,json,re,sys,time,os,urllib.request,urllib.parse
SP=sys.argv[1]; SH=int(sys.argv[2]); NS=int(sys.argv[3])
s=json.load(open('raw/vol_sel.json',encoding='utf8'))
pri=lambda i,x:(0 if re.search(r'persian corresp|fort william|poona|peshwa|fort st|despatch|press list|descriptive list|record dep|records commission|bengal past|journal of indian|national register|munro|elphinstone|metcalfe|malleson|kaye|tipp?oo|tipu|punjab|delhi|home misc|hastings|diar|early records|english factories',(str(x.get('title'))),re.I) else 1,i)
items=[(i,s[i]) for i in json.load(open('raw/order.json'))]
RX=re.compile(r'(cypher|cipher|decypher|decipher|in code\b|code language|secret language|secret writing|secret character|secret alphabet|cryptogra|unintelligible|illegible code|in figures)',re.I)
done=set()
import glob
for g in glob.glob('raw/grab_done*.txt'): done|=set(open(g).read().split())
out=open('raw/ctx_%d.jsonl'%SH,'a',encoding='utf8'); dn=open('raw/grab_done_%d.txt'%SH,'a')
for n,(i,x) in enumerate(items):
    if i in done or n%NS!=SH: continue
    p=os.path.join(SP,i+'.txt')
    try:
        if not os.path.exists(p):
            u='https://archive.org/download/%s/%s_djvu.txt'%(urllib.parse.quote(i),urllib.parse.quote(i))
            H={'User-Agent':'Mozilla/5.0'}
            try:
                r=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=120)
            except urllib.error.HTTPError as e:
                time.sleep(1)
                md=json.load(urllib.request.urlopen(urllib.request.Request('https://archive.org/metadata/%s/files'%urllib.parse.quote(i),headers=H),timeout=60))['result']
                c=[f for f in md if f['name'].endswith('_djvu.txt') or f.get('format')=='DjVuTXT']
                if not c: raise Exception('no text file')
                time.sleep(1)
                r=urllib.request.urlopen(urllib.request.Request('https://archive.org/download/%s/%s'%(urllib.parse.quote(i),urllib.parse.quote(c[0]['name'])),headers=H),timeout=180)
            open(p,'wb').write(r.read())
            time.sleep(1)
        t=open(p,encoding='utf8',errors='ignore').read()
        ms=list(RX.finditer(t))
        for m in ms:
            a=max(0,m.start()-300);b=m.end()+300
            out.write(json.dumps([i,m.group(0),m.start(),re.sub(r'\s+',' ',t[a:b])],ensure_ascii=False)+'\n')
        out.flush()
        dn.write(i+'\n');dn.flush()
        print(n,i,len(t),len(ms),flush=True)
    except Exception as e:
        print(n,i,'ERR',e,flush=True); dn.write(i+'\n');dn.flush()
        open('raw/grab_err.txt','a').write(i+' '+str(e)+'\n')
