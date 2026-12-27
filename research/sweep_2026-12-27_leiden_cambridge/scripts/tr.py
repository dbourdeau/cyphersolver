"""python -I tr.py <list: shelfmark per line> : Trinity manifests; first 6 and last 7 written images (ink test), 1000 px wide; saves t/<sm>/"""
import sys,os,json,subprocess,time,re,site,urllib.parse
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageFilter,ImageChops
def get(u,p):
    if os.path.exists(p) and os.path.getsize(p)>500: return '200'
    t0=time.time()
    u=u.replace(' ','%20'); c=subprocess.run(['curl','-s','-L','-m','90','-A','manuscript-research-script/1.0','-o',p,'-w','%{http_code}',u],capture_output=True,text=True).stdout
    time.sleep(max(.8,2.1-(time.time()-t0)))
    if c in('403','429'): print('STOP',c,u,flush=True); sys.exit()
    if c!='200' and os.path.exists(p): os.remove(p)
    return c
def ink(p):
    
    with Image.open(p) as q: im=q.convert('L')
    g=im.resize((260,int(260*im.height/im.width))); w,h=g.size; g=g.crop((int(w*.12),int(h*.05),int(w*.88),int(h*.92)))
    d=ImageChops.subtract(g.filter(ImageFilter.GaussianBlur(8)),g); return sum(1 for v in d.getdata() if v>35)/(d.width*d.height)
NF,NL=6,7
bad=set()
def extras():
    # dl/extra.lst: path<TAB>url, fetched in between so the host sees one request at a time
    if os.path.exists('dl/extra.lst'):
        for l in open('dl/extra.lst',encoding='utf8'):
            if '\t' in l:
                p,x=l.rstrip('\n').split('\t')
                if not os.path.exists(p) and p not in bad:
                    c=get(x,p); print('extra',p,c,flush=True)
                    if c!='200': bad.add(p)
for a in open(sys.argv[1],encoding='utf8'):
    sm=a.strip().split('\t')[0]
    if not sm or os.path.exists(f't/{sm}/done'): continue
    os.makedirs(f't/{sm}',exist_ok=True); mf=f't/{sm}/m.json'
    c=get(f'https://mss-cat.trin.cam.ac.uk/Manuscript/{sm}/manifest.json',mf)
    if c!='200': print(sm,'manifest',c,flush=True); continue
    try: cv=json.load(open(mf,encoding='utf-8-sig'))['sequences'][0]['canvases']
    except Exception as e: print(sm,'bad manifest',e,flush=True); os.remove(mf); continue
    skip=re.compile(r'cover|spine|edge|scale|colour|target|ruler|board',re.I)
    u=[n for n,x in enumerate(cv) if not re.search(r'spine|fore.?edge|head.?edge|tail|scale|colour',str(x['label']),re.I)]
    got={};blank=[]
    num=lambda l: re.match(r'(f|p)?\.? ?\d+[a-z]*(-.*)?$',str(l)) and 'uv' not in str(l)
    for side,k,cap in((u,3,24),(u[::-1],3,24)):
        m=0
        for n in side[:cap+4]:
            extras()
            if m>=k: break
            if n in got: continue
            p=f't/{sm}/{n:04d}.jpg'; s=cv[n]['images'][0]['resource']['service']['@id']
            c=get(f'{s}/full/1000,/0/default.jpg',p)
            if c!='200': blank.append(f"{cv[n]['label']}?{c}"); continue
            try: v=ink(p)
            except Exception:
                try:
                    os.remove(p); get(f'{s}/full/1000,/0/default.jpg',p); v=ink(p)
                except Exception as e: print(sm,cv[n]['label'],'unreadable',e,flush=True); blank.append(str(cv[n]['label'])+'?'); continue
            if v<.002: blank.append(cv[n]['label']); continue
            got[n]=cv[n]['label']; m+=bool(num(cv[n]['label']))
    json.dump({'sm':sm,'pages':len(cv),'got':{str(k):got[k] for k in sorted(got)},'blank':blank},open(f't/{sm}/done','w',encoding='utf8'),ensure_ascii=False)
    print(sm,len(cv),[got[k] for k in sorted(got)],'blank',blank,flush=True)
print('DONE')
