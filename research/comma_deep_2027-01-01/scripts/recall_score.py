"""Score the re-read pages of recall_page.py with the search's own code: the page is put back into its book and the book goes through scanpos.py,
rank_lines.py (same formula) and wordscan.py (same scan).
usage: recall_score.py dir books.jsonl.gz vocab_dir rk_lines.tsv out.json"""
import os,sys
os.environ.setdefault('NUMBA_NUM_THREADS','1')
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,gzip,re,glob,collections,unicodedata,bisect,numpy as np,core,scanpos,wordscan
d,bf,vd,rk,of=sys.argv[1:6]
def nrm(t):
    t=unicodedata.normalize('NFD',t.lower());return re.sub(r'\s+',' ',''.join(c for c in t if not unicodedata.combining(c)).replace('v','u').replace('j','i').replace('ſ','s')).strip()
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        c=[i]
        for j,y in enumerate(b,1):c.append(min(p[j]+1,c[-1]+1,p[j-1]+(x!=y)))
        p=c
    return p[-1]
RARE=set('bfkpxhyzg')
def clean(t):
    t=''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c));L=[c for c in t if 'a'<=c<='z'];n=len(L)
    if n<7:return False
    cu=collections.Counter(L);return max(cu.values())/n<=.3 and len(cu)>=5 and sum(c in 'ixuclm' for c in L)/n<=.7 and not re.search(r'(.)\1\1',t)
def rank(r):
    """score of rank_lines.py, None where the line is dropped"""
    z,nb,bn=float(r[8]),float(r[9]),float(r[12]);t=''.join(c for c in unicodedata.normalize('NFD',r[22].lower()) if not unicodedata.combining(c));L=[c for c in t if 'a'<=c<='z'];n=len(L)
    if n<9 or z<3 or nb>1. or bn>1.5:return None
    cu=collections.Counter(L)
    if not clean(r[22]) or max(cu.values())/n>.34 or len(cu)<6 or sum(c in 'ixuclm' for c in L)/n>.75 or sum(ord(c)>0x36f and c.isalpha() and not 'ꜰ'<=c<='ꟿ' for c in t)/max(len(t),1)>.25 or sum(c.isdigit() for c in t)/len(t)>.15 or sum(c.isupper() for c in r[22])/n>.4:return None
    rare=sum(c in RARE for c in L)/n;hot=len(set(r[6])&set('BEIAML'));return round(min(z,16)*(rare+.12)*min(n,40)**.5*(1+.25*hot)*(1.3-nb*.5),2)
if __name__=='__main__':
    RK=sorted(float(l.split('\t',1)[0]) for l in open(rk,encoding='utf8'));B={}
    for s in gzip.open(bf,'rt',encoding='utf8'):
        j=json.loads(s);B[j['man']]=j
    scanpos.setn(vd);df=np.load(vd+'/df.npy',mmap_mode='r');lp=np.load(vd+'/lp.npy');O=np.zeros((400000,7));wordscan.init(vd,5);OUT=[];C=[]
    for f in sorted(glob.glob(d+'/page/*.json')):
        J=json.load(open(f));b=B[J['man']];pi=next(i for i,p in enumerate(b['pages']) if p['p']==J['p']);P=b['pages'][pi];old=P['l'];kx,ky=P['w']/J['w'],P['h']/J['h']
        oldt=[nrm(l[6]) for l in old]
        for R in J['runs']:
            new=[];cen=[]
            for bl,bd,t,cf in R['lines']:
                X=[p[0]*kx for p in bd];Y=[p[1]*ky for p in bd];x,y=(min(X)+max(X))/2,(min(Y)+max(Y))/2
                zi=next((i for i,z in enumerate(P['z']) if z[1]<=x<=z[1]+z[3] and z[2]<=y<=z[2]+z[4]),-1)
                new.append([zi,'',round(min(X)),round(min(Y)),round(max(X)-min(X)),round(max(Y)-min(Y)),t,'Good']);cen.append((np.mean([p[0] for p in bl]),np.mean([p[1] for p in bl])))
            if R['kind'] in('raw','none'):
                # the machine text of the data set against this reading of the same page: how alike are the two readers?
                e=n=0
                for t in oldt:
                    if len(t)>=12:m=min((ed(t,nrm(l[6])) for l in new),default=len(t));e+=min(m,len(t));n+=len(t)
                C.append((J['i'],R['kind'],e/max(n,1)))
                if R['kind']=='raw':continue
            P['l']=new;first=sum(len(p['l']) for p in b['pages'][:pi]);rows,_,_=scanpos.book(b,df,lp,O);RW={r[5]-first:r for r in rows if r[4]==J['p']}
            L=[l for l in new];x=core.enc('\n'.join(l[6] for l in L));st=np.concatenate([[0],np.cumsum([len(l[6])+1 for l in L])]);o=np.zeros((20000,6),np.int64)
            c=wordscan.scan(x,wordscan.DF,wordscan.T,wordscan.N.index('reversed'),5,o,wordscan.KD);WH=collections.defaultdict(list)
            for a,z,k,*_ in o[:c]:WH[int(np.searchsorted(st,a,'right')-1)].append((wordscan.N[k],''.join(core.A[q-1] for q in x[a:z])))
            pl=R['plant'] or [dict(line=p['line'],base=p['base'],plain=p['plain'],text=p['plain'],words=p['words'],size=q['size']) for q in J['runs'] if q['kind']=='same' for p in q['plant']]
            for p in pl:
                cx,cy=np.mean([q[0] for q in p['base']]),np.mean([q[1] for q in p['base']])
                k=min(range(len(new)),key=lambda i:abs(cen[i][1]-cy)*6+abs(cen[i][0]-cx)) if new else -1
                if k<0:continue
                r=RW.get(k);s=None if r is None else rank([str(v) for v in r]);t=new[k][6]
                OUT.append(dict(page=J['i'],d=J['d'],size=p.get('size',R['size']),kind=R['kind'],target=p['text'],got=t,cer=min(1,ed(nrm(p['text']),nrm(t))/max(1,len(nrm(p['text'])))),words=p['words'],
                    key=None if r is None else r[13],gain=None if r is None else float(r[14]),z=None if r is None else float(r[8]),nb=None if r is None else float(r[9]),score=s,rank=None if s is None else len(RK)-bisect.bisect_right(RK,s)+1,hits=WH.get(k,[])))
        P['l']=old;print(f[-7:],'done',flush=True)
    json.dump(dict(rows=OUT,cer=C,ranked=len(RK)),open(of,'w'),ensure_ascii=False)
