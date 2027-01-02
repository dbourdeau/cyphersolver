"""Stream comma-project/deep-jsonl (69 GB) and keep what the searches need. usage: extract_deep.py out_dir [workers] [files, e.g. 0-32]
Per book: id (shelfmark), man, d0, d1, lang, pages [{p,w,h,z:[[type,x,y,w,h]],l:[[zone,type,x,y,w,h,text,grade]]}]. A finished file is skipped."""
import sys,os,json,gzip,time,subprocess,concurrent.futures as cf
U='https://huggingface.co/datasets/comma-project/deep-jsonl/resolve/main/parts_%04d.jsonl'
def slim(j):
    P=[]
    for f in j.get('files') or []:
        z=[];l=[]
        for k,q in enumerate(f.get('zones') or []):
            z.append([q.get('type') or '',*(q.get('xy') or [0,0]),*(q.get('wh') or [0,0])])
            for a in q.get('lines') or []:
                l.append([k,a.get('type') or '',*(a.get('xy') or [0,0]),*(a.get('wh') or [0,0]),a.get('content') or '',a.get('score') or ''])
        w=f.get('wh') or [0,0];P.append({'p':(f.get('alto') or '')[:-4],'w':w[0],'h':w[1],'z':z,'l':l})
    return {'id':j.get('shelfmark'),'man':j.get('iiif_manifest'),'d0':j.get('notBefore'),'d1':j.get('notAfter'),'lang':j.get('language_categorized'),'bib':j.get('biblissima_id'),'pages':P}
def one(a):
    i,out=a;f=f'{out}/d{i:04d}.jsonl.gz'
    if os.path.exists(f):return i,-1,0,''
    for k in range(4):
        n=bad=0;pr=subprocess.Popen(['curl','-sSLf','--retry','5','--speed-time','60','--speed-limit','2000',U%i],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        with gzip.open(f+'.part','wt',encoding='utf8',compresslevel=3) as o:
            for b in pr.stdout:
                try:j=json.loads(b)
                except ValueError:bad+=1;continue
                o.write(json.dumps(slim(j),ensure_ascii=False,separators=(',',':'))+'\n');n+=1
        rc=pr.wait();er=pr.stderr.read().decode()[:120]
        if rc==0 and not bad:os.replace(f+'.part',f);return i,n,bad,''
        time.sleep(20*(k+1))
    return i,n,bad,'FAILED %s %s'%(rc,er)
if __name__=='__main__':
    out=sys.argv[1];os.makedirs(out,exist_ok=True);a,b=map(int,(sys.argv[3] if len(sys.argv)>3 else '0-32').split('-'));t0=time.time()
    with cf.ProcessPoolExecutor(int(sys.argv[2])) as ex:
        for q in cf.as_completed([ex.submit(one,(i,out)) for i in range(a,b+1)]):print(*q.result(),round(time.time()-t0),'s',flush=True)
