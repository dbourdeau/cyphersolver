# tr.py [whole sigs ...] : end leaves (first 9 / last 11 images) of the early St Matthias books at zimks68.uni-trier.de;
# books named on the command line are taken whole. One request per 2 s, stops at 403/429.
import sys,os,re,time,subprocess,json
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(W); last=[0]
def get(u,o):
    if os.path.exists(o) and os.path.getsize(o)>500: return 200
    time.sleep(max(0,2-(time.time()-last[0])))
    c=subprocess.run(['curl','-s','-m','90','-A','manuscript-research-script/1.0','-w','%{http_code}','-o',o,u],capture_output=True,text=True).stdout[-3:]; last[0]=time.time()
    if c in('403','429'): print('STOP',c,u); sys.exit()
    if c!='200' and os.path.exists(o): os.remove(o)
    return int(c or 0)
E=json.load(open('tr/early.json',encoding='utf8')); whole=sys.argv[1:]
E.sort(key=lambda r:(not any(w in r['x'] for w in whole),r['c']))
for r in E:
    s=r['x'].split('/')[-2]; f=f'tr/{s}.xml'; u=r['x'].replace('http:','https:')
    if get(u,f)!=200: print(s,'no METS',flush=True); continue
    t=open(f,encoding='utf8',errors='replace').read()
    img=re.findall(r'href="([^"]+-DEF\.jpg)"',t); lab={}
    for m in re.finditer(r'LABEL="([^"]+)"[^>]*>(.*?)</mets:div>',t,re.S):
        for q in re.findall(r'FILEID="[^"]*?-(\d+)-DEF"',m.group(2)): lab[q]=m.group(1)
    for m in re.finditer(r'ID="[^"]*?(\d{5})[^"]*"[^>]*?LABEL="(Blatt [^"]+)"',t,re.S): lab.setdefault(m.group(1),m.group(2))
    N=len(img); want=range(N) if s in whole else sorted(set(list(range(min(9,N)))+list(range(max(0,N-11),N))))
    b='TR_'+s; os.makedirs('img/'+b,exist_ok=True); k=0
    for i in want:
        q=re.search(r'-(\d+)-DEF',img[i]).group(1); l=re.sub(r'\W+','',lab.get(q,'').replace('Blatt ','f'))
        if get(img[i].replace('http:','https:'),f'img/{b}/{q}_{l}.jpg')==200: k+=1
    print(b,k,'of',N,flush=True); open('done.txt','a').write(f'{b}\t{k}\t{N}\n')
