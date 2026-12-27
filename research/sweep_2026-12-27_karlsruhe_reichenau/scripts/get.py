"""Outer pages of the BLB Karlsruhe books before 1100, one request every 10 s (robots.txt crawl-delay). Run in the work folder."""
import re,json,os,subprocess,time,sys
sys.stdout.reconfigure(encoding='utf8')
R=[l.rstrip('\n').split('\t') for l in open('blb.tsv',encoding='utf8')]; O=[]
for r in R:
    m=re.match(r'\s*0?(\d{3,4})\b',r[2]); y=int(m.group(1)) if m else 9999
    if y<1100 and 'Fr' not in r[1] and re.search(r'Cod|Aug',r[1]): O.append((y,r[0],re.sub(r'\W+','_',(re.findall(r'(?:Aug\. ?perg\.? ?|Karlsruhe |St\. Peter perg\. |St\. Blasien |Rastatt )\d+',r[1]) or [r[0]])[-1])))
O.sort(); last=0
def get(u,p):
    global last
    if os.path.exists(p) and os.path.getsize(p)>2000: return '200'
    time.sleep(max(0,10-(time.time()-last))); last=time.time()
    c=subprocess.run(['curl','-s','-L','--http1.1','-m','90','-A','manuscript-research-script/1.0','-o',p,'-w','%{http_code}',u],capture_output=True,text=True).stdout
    if c in('403','429'): sys.exit('STOP '+c+' '+u)
    return c
# FIRST99: pages cut short in the first run, and extra wishes
C=json.load(open('mf/192283.json',encoding='utf8'))['sequences'][0]['canvases']
import glob
for k in range(2,217):
    p='g99/%03d_%s.jpg'%(k,C[k]['label'])
    if os.path.exists(p) and open(p,'rb').read()[-2:]!=b'\xff\xd9': os.remove(p)
    if k>=74 and not os.path.exists(p): get(C[k]['images'][0]['resource']['service']['@id']+'/full/1400,/0/default.jpg',p)
for y,i,n in O:
    if time.strftime('%H%M')>'0712' and time.strftime('%H%M')<'2000': break
    f=f'mf/{i}.json'; get(f'https://digital.blb-karlsruhe.de/i3f/v20/{i}/manifest',f)
    try: C=json.load(open(f,encoding='utf8'))['sequences'][0]['canvases']
    except Exception as e: print(y,i,n,'no manifest',e,flush=True); continue
    L=[str(c['label']) for c in C]; N=[k for k,l in enumerate(L) if re.search(r'\d',l) and re.search(r'[rv]',l)] or [k for k,l in enumerate(L) if re.search(r'\d',l)] or list(range(len(L)))
    P=[N[0]]+N[-3:]; got=[]
    # one unnumbered page after the last numbered leaf, if any (often a pasted leaf)
    for k in dict.fromkeys(P):
        lab=re.sub(r'\W+','',L[k]) or str(k); s=C[k]['images'][0]['resource'].get('service',{}).get('@id')
        c=get(f'{s}/full/900,/0/default.jpg',f'im/{y}_{n}__{k:04d}_{lab}.jpg'); got.append(lab+(':'+c if c!='200' else ''))
    print(y,i,n,len(C),got,'| unnumbered at end:',L[N[-1]+1:][:6],flush=True)
print('done')
