# cleaned letters of every manuscript -> norm/<file>_<offset>.bin + .json index (resumable)
import json,os,sys,time
from concurrent.futures import ProcessPoolExecutor,as_completed
D='C:/Users/dbour/comma-corpus/data/parts_000%d.jsonl';O='C:/Users/dbour/comma-corpus/stage2/norm/'
def jobs(i,step=48<<20):
    s=os.path.getsize(D%i);o=0
    with open(D%i,'rb') as f:
        while o<s:
            f.seek(min(s,o+step));f.readline();e=f.tell() if o+step<s else s
            yield i,o,e-o;o=e
def work(a):
    from m import norm
    i,o,n=a;base=O+f'{i}_{o}'
    if os.path.exists(base+'.json'):return n
    with open(D%i,'rb') as f:f.seek(o);b=f.read(n)
    idx=[];out=bytearray();q=o
    for l in b.split(b'\n'):
        if l.strip():
            d=json.loads(l);t=norm(d['text'] or '').encode('ascii')
            idx.append(dict(file=i,off=q,start=len(out),n=len(t),ms=d.get('shelfmark'),bib=d.get('biblissima_id'),man=d.get('iiif_manifest'),nb=d.get('notBefore'),na=d.get('notAfter'),lang=d.get('language_categorized'),pages=d.get('pages'),lines=d.get('lines')));out+=t
        q+=len(l)+1
    open(base+'.bin','wb').write(out);json.dump(idx,open(base+'.tmp','w',encoding='utf8'),ensure_ascii=False);os.replace(base+'.tmp',base+'.json')
    return n
if __name__=='__main__':
    J=[j for i in range(7) for j in jobs(i)];t=time.time();s=0
    with ProcessPoolExecutor(6) as ex:
        for k,f in enumerate(as_completed([ex.submit(work,j) for j in J])):
            s+=f.result()
            if k%20==0:print(k,len(J),s>>20,'MB',round(time.time()-t),'s',flush=True)
    print('DONE',len(J),s,round(time.time()-t))
