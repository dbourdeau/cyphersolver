import json,sys,os,subprocess,time
b,w,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); J=[]
for side in (1,0):
    for m in ['S.1453','S.1932','S.36','S.439','S.87','S.6726']:
        c=json.load(open(f'{b}/man/{m}.json',encoding='utf8'))['items'][side]; W,H=c['width'],c['height']
        base=c['items'][0]['items'][0]['body']['id'].split('/full/')[0]
        for k,x in enumerate(range(0,W,2000)): J.append((m,side,k,f'{base}/{x},0,{min(2000,W-x)},{H}/max/0/default.jpg'))
T0=time.time(); bad=[]; ok=0
if w==0: print('tiles',len(J))
for m,s,k,u in J[w::n]:
    d=f'{b}/tile/{m}_{"rv"[s]}'; os.makedirs(d,exist_ok=True); p=f'{d}/{k:02d}.jpg'
    if os.path.exists(p): ok+=1; continue
    if time.time()-T0>100: bad.append(f'{m}{s}{k}:time'); continue
    r=subprocess.run(['curl','-sL','-m','40','-A','Mozilla/5.0','-o',p,'-w','%{http_code}',u],capture_output=True,text=True).stdout
    if r=='200': ok+=1
    else:
        bad.append(f'{m}{s}{k}:{r}'); os.path.exists(p) and os.remove(p)
        if r in('403','429'): break
    time.sleep(.6)
print('w',w,'ok',ok,'bad',len(bad),bad[:6])
