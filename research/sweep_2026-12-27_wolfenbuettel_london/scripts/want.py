# want.py hab <sig> <image no> | want.py bl "<shelfmark>" <folio> [x0 y0 x1 y1 in %] : ask the running queue for one larger image -> big/
import json,re,os,sys
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(W); a=sys.argv[1:]
if a[0]=='hab': ex,u,o='extra_hab.txt',f'https://diglib.hab.de/mss/{a[1]}/max/{a[2]}.jpg',f'big/{a[1]}_max_{a[2]}.jpg'
else:
    ref,f=a[1:3]; R=[float(x) for x in a[3:7]] or [0,0,100,100]; b='BL_'+re.sub(r'\W+','_',ref); ex='extra_bl.txt'
    for c in json.load(open(f'blman/{b}.json',encoding='utf8'))['items']:
        l=(c.get('label') or {}).get('en',[''])[0]
        if re.sub(r'\W','',l) in ('f'+f,f):
            s=c['items'][0]['items'][0]['body']['service'][0]; x,y=int(R[0]*s['width']/100),int(R[1]*s['height']/100); w,h=int((R[2]-R[0])*s['width']/100),int((R[3]-R[1])*s['height']/100)
            k=min(1,1950/max(w,h)); o=f"big/{b}_{f}{'_'+'_'.join(a[3:7]) if len(a)>3 else ''}.jpg"
            u=f"{s['@id']}/{'full' if len(a)<4 else f'{x},{y},{w},{h}'}/{int(w*k)},{int(h*k)}/0/default.jpg"; break
    else: sys.exit('folio not found')
open(ex,'a').write(f'{u}\t{o}\n'); print(o)
