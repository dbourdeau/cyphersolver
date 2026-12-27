"""python -I kfix.py : Cologne pastedowns (inside covers) of all books of dl/k2.lst, and text ends missed; into k/<id>/ and ki/"""
import json,glob,os,subprocess,time,sys
os.makedirs('ki',exist_ok=True)
extra={'154332':['1r','1v','2r'],'248813':['1r','1v','2r','271r','271v','272r'],'235725':['219r','219v','220r','220v']}
got={}
for f in sorted(glob.glob('k/*/done')):
    i=f.replace('\\','/').split('/')[1]; sm=json.load(open(f,encoding='utf-8'))['sm']
    c=json.load(open(f'k/{i}/m.json',encoding='utf8'))['sequences'][0]['canvases']
    for n,x in enumerate(c):
        l=x['label']
        if 'Innenseite' in l and 'Fragment' not in l or l in extra.get(i,[]):
            p=f'ki/{i}/{n:04d}.jpg'; os.makedirs(f'ki/{i}',exist_ok=True)
            if not os.path.exists(p):
                t=time.time(); u=x['images'][0]['resource']['service']['@id']+'/full/600,/0/default.jpg'
                r=subprocess.run(['curl','-s','-L','-m','60','-A','manuscript-research-script/1.0','-o',p,'-w','%{http_code}',u],capture_output=True,text=True).stdout
                time.sleep(max(.8,2.1-(time.time()-t)))
                if r in('403','429'): print('STOP',r); sys.exit()
                if r!='200': print(sm,l,r,flush=True); os.path.exists(p) and os.remove(p); continue
            got.setdefault(i,{'sm':sm,'got':{}})['got'][str(n)]=l
    if i in got: json.dump(got[i],open(f'ki/{i}/done','w',encoding='utf8')); print(sm,len(got[i]['got']),flush=True)
print('DONE')
