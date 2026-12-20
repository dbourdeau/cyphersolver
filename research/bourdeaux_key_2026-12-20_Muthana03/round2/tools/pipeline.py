"""pipeline.py full|holdout|blind1  -- round-2 driver over all available pairs.
Docs: the six round-1 pairs + every data/g_<P>.txt that has data/fr_<P>.txt.
full    : 4 iterations align+consolidate over all docs -> ../data/key2_it{k}.tsv (+_fb)
holdout : leave-one-out (3 iterations, no leakage) -> ../data/ho2_results.tsv
blind1  : round-1 final key (key_it3) applied blind to each new doc -> ../data/blind1_results.tsv"""
import sys,os,glob,subprocess,csv,collections
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'.')
from common import T
M=T+'bourdeaux1808/dudout/inv319-fr/scripts/mesure_fr.py'
PY=[sys.executable,'-I']
R1=[('57','g57','fr57','57/1806'),('94','g94','fr94','94/1807'),('65a','g65a','fr65_1806','65/1806'),
    ('81a','g81a','fr81_1806','81/1806'),('65b','g65b','fr65_1807','65/1807'),('97b','g97b','fr97_1807','97/1807')]
def docs():
    D=list(R1)
    if os.environ.get('ONLYR1'): return D
    for g in sorted(glob.glob('../data/g_*.txt')):
        p=os.path.basename(g)[2:-4]
        if os.path.exists('../data/fr_%s.txt'%p) and os.path.getsize(g)>0:
            D.append(('_'+p,'g_'+p,'fr_'+p,p))
    return D
def run(cmd): return subprocess.run(PY+cmd,capture_output=True,text=True).stdout.strip()
def align_all(D,outdir,fb):
    os.makedirs('../data/'+outdir,exist_ok=True)
    def one(d):
        cmd=['align.py','../data/%s.txt'%d[1],'../data/%s.txt'%d[2],'../data/%s/al%s.tsv'%(outdir,d[0])]
        if fb: cmd.append(fb)
        return run(cmd)
    with ThreadPoolExecutor(4) as ex: list(ex.map(one,D))
def consolidate(D,outdir,out):
    return run(['consolidate.py',','.join('%s/%s'%(outdir,d[0]) for d in D),out])
def full():
    D=docs(); fb=None
    for k in range(4):
        align_all(D,'al2',fb)
        print(k,consolidate(D,'al2','../data/key2_it%d.tsv'%k))
        fb='../data/key2_it%d_fb.tsv'%k
    print('docs',len(D),[d[3] for d in D])
CLS=[('strong','aligned-multi,aligned+1808'),('+single','aligned-multi,aligned+1808,aligned-single'),('+conflict','aligned-multi,aligned+1808,aligned-single,conflict')]
def score(keytsv,d,tag):
    res={}
    for name,cl in CLS:
        dk='../data/%s_dk_%s.tsv'%(tag,name.strip('+'))
        run(['mkkey.py',keytsv,dk,cl])
        res[name]=run([M,dk,'../data/%s.txt'%d[1],'../data/%s.txt'%d[2],'1808','100'])
    st={r['code']:r['status'] for r in csv.DictReader(open(keytsv,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
    g=[x.rstrip('?') for x in open('../data/%s.txt'%d[1]).read().split() if x!='-']
    c=collections.Counter(st.get(x,'unseen') for x in g); n=len(g)
    cov='groups=%d strong=%.1f%% single=%.1f%% conflict=%.1f%% null=%.1f%% unseen=%.1f%%'%(n,100*(c['aligned-multi']+c['aligned+1808'])/n,100*c['aligned-single']/n,100*c['conflict']/n,100*c['null?']/n,100*c['unseen']/n)
    h=run([M,T+'bourdeaux1808/key.tsv','../data/%s.txt'%d[1],'../data/%s.txt'%d[2],'1808','100'])
    return res,cov,h
def holdout(only=None):
    D=docs(); rows=[]
    def one(X):
        others=[d for d in D if d!=X]; od='ho2_'+X[0].strip('_'); fb=None
        for k in range(3):
            align_all(others,od,fb)
            consolidate(others,od,'../data/%s/k.tsv'%od); fb='../data/%s/k_fb.tsv'%od
        return X,score('../data/%s/k.tsv'%od,X,od)
    todo=[d for d in D if not only or d[0] in only]
    with ThreadPoolExecutor(1) as ex:   # inner alignment already uses 4 threads
        for X,(res,cov,h) in ex.map(one,todo):
            print(X[3],cov,'|',' | '.join('%s %s'%(k,v) for k,v in res.items()),'| 1808HIGH',h,flush=True)
            rows.append([X[3],cov,h]+[res[n] for n,_ in CLS])
    with open('../data/ho2_results.tsv','w',encoding='utf-8') as f:
        f.write('doc\tcoverage\t1808HIGH\tstrong\tplus_single\tplus_conflict\n')
        for r in rows: f.write('\t'.join(r)+'\n')
def blind1():
    D=[d for d in docs() if d[0].startswith('_')]; rows=[]
    for X in D:
        res,cov,h=score('../data/key_it3.tsv',X,'blind1')
        print(X[3],cov,'|',' | '.join('%s %s'%(k,v) for k,v in res.items()),'| 1808HIGH',h,flush=True)
        rows.append([X[3],cov,h]+[res[n] for n,_ in CLS])
    with open('../data/blind1_results.tsv','w',encoding='utf-8') as f:
        f.write('doc\tcoverage\t1808HIGH\tstrong\tplus_single\tplus_conflict\n')
        for r in rows: f.write('\t'.join(r)+'\n')
if __name__=='__main__':
    {'full':full,'holdout':lambda:holdout(sys.argv[2].split(',') if len(sys.argv)>2 else None),'blind1':blind1}[sys.argv[1]]()
