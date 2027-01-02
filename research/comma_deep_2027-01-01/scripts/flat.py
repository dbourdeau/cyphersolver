"""Text only, one line per manuscript line, for fast repeated searches. usage: flat.py data_dir out_dir workers
out_dir/<file>.tx.gz: header lines \\x01id\\tdate\\tlang\\tman, page lines \\x02page, then one text line per line of writing. Line numbers run from 0 in each book."""
import sys,gzip,glob,os,time
from multiprocessing import Pool
try:
    import orjson;L=orjson.loads
except ImportError:
    import json;L=json.loads
def work(a):
    f,o=a;t=time.time();g=f'{o}/{os.path.basename(f)[:-9]}.tx.gz';b=n=c=0
    if os.path.exists(g):return g,'there'
    with gzip.open(g+'.tmp','wb',compresslevel=1) as w:
        for s in gzip.open(f,'rb'):
            j=L(s);q=['\x01'+'\t'.join(str(j.get(k) or '').replace('\t',' ') for k in('id','d0','lang','man'))]
            for p in j['pages']:
                q.append('\x02'+str(p['p']));q+=[l[6].replace('\n',' ').replace('\r',' ') for l in p['l']];n+=len(p['l'])
            z='\n'.join(q)+'\n';c+=len(z);w.write(z.encode('utf8','replace'));b+=1
    os.replace(g+'.tmp',g);return g,b,n,c,round(time.time()-t)
if __name__=='__main__':
    d,o,n=sys.argv[1:4];os.makedirs(o,exist_ok=True);F=sorted(glob.glob(d+'/*.jsonl.gz')) if os.path.isdir(d) else [d]
    with Pool(int(n)) as P:
        for r in P.imap_unordered(work,[(f,o) for f in F]):print(*r,flush=True)
