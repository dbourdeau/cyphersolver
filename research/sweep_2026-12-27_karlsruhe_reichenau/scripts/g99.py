import json,os,subprocess,sys,time
C=json.load(open('mf/192283.json',encoding='utf8'))['sequences'][0]['canvases']; last=0
def get(u,p):
    global last
    if os.path.exists(p) and os.path.getsize(p)>3000: return
    time.sleep(max(0,10-(time.time()-last))); last=time.time()
    c=subprocess.run(['curl','-s','-L','--http1.1','-m','90','-A','manuscript-research-script/1.0','-o',p,'-w','%{http_code}',u],capture_output=True,text=True).stdout
    print(c,p,flush=True)
    if c in('403','429'): sys.exit('STOP')
S=lambda k:C[k]['images'][0]['resource']['service']['@id']
get(S(217)+'/full/full/0/default.jpg','g99/max_108v.jpg')
for k in list(range(216,73,-1))+list(range(73,1,-1)): get(S(k)+'/full/1400,/0/default.jpg','g99/%03d_%s.jpg'%(k,C[k]['label']))
