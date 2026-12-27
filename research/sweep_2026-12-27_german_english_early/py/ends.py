"""Cologne: python ends.py <list of id:sm> ; fetch manifest, then first 4 + last 5 written pages (ink test), 700 px wide; saves pages + seen.jsonl"""
import sys,os,json,subprocess,time,re,site
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageFilter,ImageChops
os.makedirs('k',exist_ok=True)
def get(u,p):
    if os.path.exists(p) and os.path.getsize(p)>500: return '200'
    c=subprocess.run(['curl','-s','-L','-m','60','-A','Mozilla/5.0','-o',p,'-w','%{http_code}',u],capture_output=True,text=True).stdout
    time.sleep(1.8)
    if c in('403','429'): print('STOP',c,u,flush=True); sys.exit()
    if c!='200' and os.path.exists(p): os.remove(p)
    return c
def ink(p):
    im=Image.open(p).convert('L'); g=im.resize((260,int(260*im.height/im.width))); w,h=g.size; g=g.crop((int(w*.12),int(h*.05),int(w*.88),int(h*.92)))
    d=ImageChops.subtract(g.filter(ImageFilter.GaussianBlur(8)),g); return sum(1 for v in d.getdata() if v>35)/(d.width*d.height)
for a in open(sys.argv[1],encoding='utf8'):
    i,sm=a.split('\t')[:2]; sm=sm.strip().replace(' ','_')
    if os.path.exists(f'k/{i}/done'): continue
    os.makedirs(f'k/{i}',exist_ok=True); mf=f'k/{i}/m.json'
    c=get(f'https://digital.dombibliothek-koeln.de/i3f/v20/{i}/manifest',mf)
    if c!='200': print(sm,'manifest',c,flush=True); continue
    try: cv=json.load(open(mf,encoding='utf8'))['sequences'][0]['canvases']
    except Exception as e: print(sm,'bad manifest',e,flush=True); os.remove(mf); continue
    skip=re.compile(r'^\[|deckel|spiegel|farb|einband|schnitt|r.cken|scale|cover|vorsatz|nachsatz|seite$|schlie|kopf|fu.schn',re.I)
    u=[n for n,x in enumerate(cv) if not skip.search(str(x['label']))]
    got={};blank=[]
    for side,k in((u,4),(u[::-1],5)):
        m=0
        for n in side[:k+6]:
            if m==k: break
            if n in got: continue
            p=f'k/{i}/{n:04d}.jpg'; s=cv[n]['images'][0]['resource']['service']['@id']
            c=get(f'{s}/full/600,/0/default.jpg',p)
            if c!='200': blank.append(f"{cv[n]['label']}?{c}"); continue
            try: v=ink(p)
            except Exception: os.remove(p); blank.append(cv[n]['label']+'?'); continue
            if v<(.03 if re.match(r'[VN]\d',str(cv[n]['label'])) else .004): blank.append(cv[n]['label']); continue
            got[n]=cv[n]['label']; m+=1
    json.dump({'id':i,'sm':sm,'pages':len(cv),'got':{str(k):got[k] for k in sorted(got)},'blank':blank},open(f'k/{i}/done','w',encoding='utf8'),ensure_ascii=False)
    print(sm,len(cv),[got[k] for k in sorted(got)],'blank',blank,flush=True)
print('DONE')

