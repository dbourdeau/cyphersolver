# bl_whole.py "<shelfmark>" [folio regex] : all (or chosen) pages of a BL book -> whole/<book>/
import json,re,os,sys,time,subprocess
r=[x for x in json.load(open('blcod.json',encoding='utf8')) if x['reference']==sys.argv[1]][0]; rx=sys.argv[2] if len(sys.argv)>2 else '.'
b='BL_'+re.sub(r'\W+','_',r['reference']); m=f'blman/{b}.json'; last=[0]
def get(u,o):
    if os.path.exists(o) and os.path.getsize(o)>500: return
    time.sleep(max(0,3-(time.time()-last[0]))); last[0]=time.time()
    c=subprocess.run(['curl','-s','-L','-m','90','-A','manuscript-research-script/1.0','-w','%{http_code}','-o',o,u],capture_output=True,text=True).stdout[-3:]
    if c in('403','429'): print('STOP',c,u); sys.exit()
get(r['man'][0],m); I=json.load(open(m,encoding='utf8'))['items']; os.makedirs('whole/'+b,exist_ok=True)
for i,c in enumerate(I):
    l=(c.get('label') or {}).get('en',[''])[0]
    if not re.match(r'ff?\.? ?\d',l) or not re.search(rx,l): continue
    t=c['thumbnail'][0]['service'][0]; s=max(t['sizes'],key=lambda x:x['height'])
    get(f"{t['@id']}/full/{s['width']},{s['height']}/0/default.jpg",f"whole/{b}/{i+1:04d}_{re.sub(r'\W+','',l)[:14]}.jpg")
print('done',b,len(os.listdir('whole/'+b)),flush=True)
