# bv.ipzs.it: download the manuscript catalogues listed under Ministero della Cultura, pdftotext, search for cipher words
import re,sys,html,time,os,subprocess,urllib.request,urllib.parse
s=open('probe/ip_mic.html',encoding='utf8',errors='replace').read()
os.makedirs('cat/ipzs',exist_ok=True)
for h in re.findall(r'href="(/inserisciCons[^"]+)"',s):
    h=html.unescape(h); q=urllib.parse.parse_qs(h.split('?',1)[1]); t=q['pubbl'][0]
    if not re.search(r'(?i)manoscritti|codici|vallicelliana|extravagantes|antico fondo|fondo s\.',t) or re.search('(?i)linee guida|commissione',t): continue
    w=q.get('wbs',['x'])[0]; f='cat/ipzs/'+w
    print('##',w,re.sub(r'\s+',' ',t),q.keys() if len(sys.argv)>1 else '',flush=True)
    if os.path.exists(f+'.txt'): continue
    try:
        r=urllib.request.urlopen(urllib.request.Request('https://www.bv.ipzs.it'+urllib.parse.quote(h,safe='/?&=%'),headers={'User-Agent':'Mozilla/5.0 (compatible; research-script)'}),timeout=600)
        b=r.read(); print(r.url[:120],len(b),b[:5],flush=True)
        if b[:4]!=b'%PDF':
            m=re.search(rb'[\w/.:-]+\.pdf',b); print(m and m[0])
            if not m: continue
            time.sleep(3); b=urllib.request.urlopen(urllib.request.Request(urllib.parse.urljoin('https://www.bv.ipzs.it/',m[0].decode()),headers={'User-Agent':'Mozilla/5.0 (compatible; research-script)'}),timeout=600).read()
        open(f+'.pdf','wb').write(b); subprocess.run(['pdftotext','-layout',f+'.pdf',f+'.txt'])
    except Exception as e: print(e)
    time.sleep(4)
print('DONE')
