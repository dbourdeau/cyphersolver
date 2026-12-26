"""Fetch BStK Online descriptions listed in munich_bstk.txt (only the four monasteries' ranges), one every 2 s; stop at 403/429."""
import re,subprocess,time,os,sys
def rng(n): return 6201<=n<=6800 or 18000<=n<=19900 or 14000<=n<=15000 or 4501<=n<=4663
for l in open('munich_bstk.txt',encoding='utf8'):
    a,b=l.rstrip('\n').split('\t')
    if not rng(int(re.search(r'Clm (\d+)',b)[1])): continue
    f=f'bstk/m{a}.html'
    if os.path.exists(f) and os.path.getsize(f)>5000: continue
    c=subprocess.run(['curl','-sL','-m','30','-A','Mozilla/5.0','-o',f,'-w','%{http_code}',f'https://glossen.germ-ling.uni-bamberg.de/manuscripts/{a}'],capture_output=True,text=True).stdout
    if c in('403','429'): sys.exit('blocked '+c+' '+b)
    if c!='200': print(c,b,flush=True)
    time.sleep(1.8)
print('done')
