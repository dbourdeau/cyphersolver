# hab.py <list file> [nfirst nlast] : end leaves of diglib.hab.de books, one request per 2 s, stops at 403/429
import sys,os,re,time,subprocess
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(W)
nf=int(sys.argv[2]) if len(sys.argv)>2 else 9; nl=int(sys.argv[3]) if len(sys.argv)>3 else 11
last=[0]
def extra():   # side queue: single larger images asked for while the queue runs, same spacing
    if not os.path.exists('extra_hab.txt'): return
    L=[l.split('\t') for l in open('extra_hab.txt').read().split('\n') if '\t' in l]; os.remove('extra_hab.txt'); os.makedirs('big',exist_ok=True)
    for u,o in L: print('extra',o,get(u,o,True),flush=True)
def get(u,o,side=False):
    if not side: extra()
    if os.path.exists(o) and os.path.getsize(o)>500: return 200
    time.sleep(max(0,2-(time.time()-last[0]))); 
    c=subprocess.run(['curl','-s','-m','90','-A','manuscript-research-script/1.0','-w','%{http_code}','-o',o,u],capture_output=True,text=True).stdout[-3:]; last[0]=time.time()
    if c in('403','429'): print('STOP',c,u); sys.exit()
    if c!='200' and os.path.exists(o): os.remove(o)
    return int(c or 0)
for d in open(sys.argv[1]).read().split():
    b=d.split('/')[-1]; os.makedirs('img/'+b,exist_ok=True); os.makedirs('fx',exist_ok=True); f=f'fx/{b}.xml'
    c=get(f'https://diglib.hab.de/mss/{b}/facsimile.xml',f)
    if c!=200: print(b,'no facsimile.xml',c,flush=True); continue
    G=re.findall(r'<graphic[^>]*?url="([^"]+)"(?:[^>]*?\bn="([^"]*)")?',open(f,encoding='utf-8',errors='replace').read())
    N=len(G); num=[i for i,(u,n) in enumerate(G) if re.match(r'\d',n or '')]
    if not num: num=list(range(N))
    want=set(num[:nf]+num[-nl:]+[i for i in range(N) if i<num[0] and (G[i][1]=='VS' or i>=num[0]-2)]+[i for i in range(N) if i>num[-1] and (G[i][1]=='HS' or i<=num[-1]+2)])
    k=0
    for i in sorted(want):
        u,n=G[i]; n=re.sub(r'\W','x',n or ''); x=u.split('/')[-1]
        if get(u.replace('http:','https:'),f'img/{b}/{x[:-4]}_{n}.jpg')==200: k+=1
    print(b,k,'of',N,flush=True)
    open('done.txt','a').write(f'{b}\t{k}\t{N}\n')
