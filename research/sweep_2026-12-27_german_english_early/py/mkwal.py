"""TEI first, then ends. Walters early books: descriptions + first 7 / last 8 surfaces with folio labels."""
import json,re,os,subprocess,time
e=json.load(open('walters_early.json'))
G=lambda u,p:(subprocess.run(['curl','-s','-L','-m','60','-A','Mozilla/5.0','-o',p,'-w','%{http_code}',u],capture_output=True,text=True).stdout,time.sleep(2))[0]
os.makedirs('wal',exist_ok=True); L=[]
for sm,h,y,d in e:
    p=f'wal/{h}.xml'
    if not os.path.exists(p): 
        c=G(f'https://www.thedigitalwalters.org/Data/WaltersManuscripts/ManuscriptDescriptions/{h}_tei.xml',p)
        if c!='200': print(h,c); os.remove(p) if os.path.exists(p) else 0; continue
    t=open(p,encoding='utf8',errors='replace').read()
    s=re.findall(r'<surface[^>]*n="([^"]*)".*?url="(sap/[^"]+)"',t,re.S)
    f=[x for x in s if re.match(r'fol',x[0]) ] or s
    pick=f[:6]+f[-7:] if len(f)>13 else f
    # flyleaves with writing may be labelled Front flyleaf
    fl=[x for x in s if 'flyleaf' in x[0].lower()][:0]
    for n,u in pick+fl: L.append((f"wal/{h}/{os.path.basename(u)}",f'https://www.thedigitalwalters.org/Data/WaltersManuscripts/{h}/data/{sm}/{u}',n))
    print(h,len(s),s[:1],[x[0] for x in pick][:3],flush=True)
open('wal.lst','w',encoding='utf8').write('\n'.join('\t'.join(x) for x in L)+'\n'); print(len(L))
