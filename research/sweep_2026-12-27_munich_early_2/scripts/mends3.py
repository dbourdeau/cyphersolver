import json,re,subprocess,time,os,sys
sys.stdout.reconfigure(encoding='utf-8')
done=set(l.split('\t')[0] for l in open('done.txt',encoding='utf-8')) if os.path.exists('done.txt') else set()
def g(u,f,mn):
    if os.path.exists(f) and os.path.getsize(f)>mn: return True
    for a in(0,1):
        time.sleep(2.0); c=subprocess.run(['curl','-s','-L','-m','50','-A','manuscript-research-script/1.0','-o',f,'-w','%{http_code}',u],capture_output=True,text=True).stdout
        if c in('403','429'): print('BLOCKED',c,u,flush=True); sys.exit()
        if c=='200' and os.path.getsize(f)>mn: return True
    return False
BIND=re.compile(r'(?i)deckel|r.cken|schnitt|VD-RD|cover|spine')
def pick(L):
    n=len(L)
    if n<=13: return list(range(n))
    F=[i for i in range(1,min(20,n)) if not BIND.search(L[i])][:5]
    sp=[i for i in range(n//2,n) if re.search(r'(?i)r.ckw.rtiger spiegel|hinterer spiegel|spiegel hinten',L[i])]
    dk=[i for i in range(n//2,n) if BIND.search(L[i])]
    e=(sp[0]+1) if sp else dk[0] if dk else None
    B=list(range(e-6,e)) if e else list(range(n-8,n))
    return sorted(set(F+[i for i in B if i>0]))
T=json.load(open('todo.json',encoding='utf-8')); old=set(open('done_old.txt').read().split()); old2=set(open('done_old2.txt').read().split()) if os.path.exists('done_old2.txt') else set()
for a,z,sh,b,d,ti,lv in sorted(T,key=lambda t:(t[3] not in old, bool(re.search(r'Clm 29\d\d\d|\(|Cgm 5\d\d\d|Fragment',t[2]+t[5])), not re.search(r'(?i)sammel|material|formul|lex |glossa|isidor|medi|rezept|comput|komput|astro|priscian|donat|gramma|vergil|horat|tullius|cicero|boeth|marcian|martian|musi|arithm|geom|gebet|orat|brief|epistol(ae|arum) (alc|div)|varia|miscell|alcuin|aldhelm|carmina|ps\.-|scintill|kanon|canon|collectio|u\.a\.',t[5]))):
    if b in done and (b in old2 or b not in old): continue
    if not g(f'https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb{b}/manifest',f'man/{b}.json',500): print('noman',b,sh,flush=True); continue
    try: L=[str(c.get('label')) for c in json.load(open(f'man/{b}.json',encoding='utf-8'))['sequences'][0]['canvases']]; n=len(L)
    except Exception: print('bad',b); continue
    P=pick(L); nm=re.sub(r'[^0-9A-Za-z]+','_',sh)+'_'+b; os.makedirs('img/'+nm,exist_ok=True); k=0
    for i in P: k+=g(f'https://api.digitale-sammlungen.de/iiif/image/v2/bsb{b}_{i+1:05d}/full/700,/0/default.jpg',f'img/{nm}/{i+1:04d}.jpg',2000)
    if b in old: open('done_old2.txt','a').write(b+'\n')
    if b not in done: open('done.txt','a',encoding='utf-8').write(f'{b}\t{sh}\t{d}\t{ti}\t{n}\n'); print(sh,b,d,n,k,flush=True)
print('ALL DONE')
