# reads each BnF Greek notice once (two workers, short pause), keeps cote, Gallica arks and text
import sys,re,html,time,json,subprocess
sys.path.insert(0,'.')
from noid import ark
w=int(sys.argv[1]); a,b,k=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
out=open(f'nt/w{w}.jsonl','a',encoding='utf8'); done={json.loads(l)['n'] for l in open(f'nt/w{w}.jsonl',encoding='utf8')}
def curl(*x): return subprocess.run(['curl','-sL','-m','30','-A','Mozilla/5.0',*x],capture_output=True).stdout.decode('utf8','replace')
bad=0
for n in range(a+w,b,k):
    if n in done: continue
    r=curl('https://archivesetmanuscrits.bnf.fr/ark:/12148/'+ark(n))
    if len(r)<1000:
        bad+=1; time.sleep(10)
        if bad>8: print('stopping: refused',n); break
        continue
    if len(r)<4000: rec={'n':n,'empty':1}
    else:
        body=re.sub(r'<(script|style).*?</\1>',' ',r,flags=re.S)
        t=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]*>',' ',body)))
        c=re.search(r'[?&;]Cote=([^&"]+)',r)
        rec={'n':n,'ark':ark(n),'cote':html.unescape(c.group(1)) if c else '','g':sorted(set(re.findall(r'gallica\.bnf\.fr/ark:/12148/(\w+)',r))),'t':t}
    out.write(json.dumps(rec,ensure_ascii=False)+'\n'); out.flush(); time.sleep(.25)
print('done',w)
