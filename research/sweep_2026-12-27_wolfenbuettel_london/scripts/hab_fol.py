# hab_fol.py sig:fol,fol ... : single named leaves of diglib.hab.de books, one request per 2 s, stops at 403/429
import sys,os,re,time,subprocess
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(W); last=[0]
def get(u,o):
    if os.path.exists(o) and os.path.getsize(o)>500: return 200
    time.sleep(max(0,2-(time.time()-last[0])))
    c=subprocess.run(['curl','-s','-m','90','-A','manuscript-research-script/1.0','-w','%{http_code}','-o',o,u],capture_output=True,text=True).stdout[-3:]; last[0]=time.time()
    if c in('403','429'): print('STOP',c,u); sys.exit()
    if c!='200' and os.path.exists(o): os.remove(o)
    return int(c or 0)
for a in sys.argv[1:]:
    b,w=a.split(':'); w=w.split(','); os.makedirs('img/'+b,exist_ok=True); f=f'fx/{b}.xml'
    if get(f'https://diglib.hab.de/mss/{b}/facsimile.xml',f)!=200: print(b,'no facsimile.xml'); continue
    G=re.findall(r'<graphic[^>]*?url="([^"]+)"(?:[^>]*?\bn="([^"]*)")?',open(f,encoding='utf-8',errors='replace').read())
    k=0
    for u,n in G:
        if n in w and get(u.replace('http:','https:'),f"img/{b}/{u.split('/')[-1][:-4]}_{n}.jpg")==200: k+=1
    print(b,k,'of',w,len(G),G[len(G)//2],flush=True)
