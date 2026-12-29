import json,time,sys,os,threading
sys.argv=['x'];src=open('cat/get.py',encoding='utf8').read().split('T=[threading')[0];exec(src)
F='cat/rec.json';R=json.load(open(F,encoding='utf8')) if os.path.exists(F) else {}
Q=[(k,l) for k,v in O.items() for l in v.get('links',[])[:1] if k not in R];t0=time.time();lat=[]
def w(q):
    o=mk()
    for k,l in q:
        if time.time()-t0>560:return
        a=time.time();r=get(o,'https://archivesetmanuscrits.bnf.fr/'+l);lat.append(time.time()-a)
        if not r.startswith('ERR'):R[k]=txt(r)
        time.sleep(.5)
T=[threading.Thread(target=w,args=(Q[i::2],)) for i in range(2)];[t.start() for t in T];[t.join() for t in T]
json.dump(R,open(F,'w',encoding='utf8'),ensure_ascii=False);print('records',len(R),'of',len(Q),'avg s',sum(lat)/max(1,len(lat)))
