# usage: python3 -I -B measure.py key.tsv transcription.tsv [gloss|all] [names_removed]
import sys,gzip,json,random
D=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/';ROOT=D+'../../../'
key,tr=sys.argv[1:3]; mode=sys.argv[3] if len(sys.argv)>3 else 'all'; nonames='names_removed' in sys.argv
SHORT=set('de la el en que se los las por con no su al del un una lo me le es si ya mi sus fue ud'.split())
NAMES=set('veracruz aguilar millan carranza mexico columbus villa villista villistas tampico guadalaiara irapuato queretaro obregon campeche carmen orizaba cordoba ialapa puebla agustin candido venustiano wilson washington texas chihuahua sonora tuxpan minatitlan'.split())
norm=lambda w:w.replace('j','i')
lex={norm(w) for w,c in json.load(gzip.open(ROOT+'lang/lexicons/es.json.gz')).items() if c>=5 and len(w)>=4}|SHORT
lex-= {norm(w) for w in NAMES}
if not nonames: lex|={norm(w) for w in NAMES}
ML=max(map(len,lex))
K={}
for l in open(key):
    p=l.rstrip('\n').split('\t')
    if p[0]=='code':continue
    if mode=='gloss' and p[2]=='pair_completion':continue
    K[p[0]]=norm(p[1])
segs=[[]]
for l in open(tr):
    if l[0]=='#' or not l.strip():continue
    t=l.split('\t')[1].strip().rstrip('?')
    if t[0]=='=':segs.append([])          # clear word: hard break
    elif t=='*':segs[-1].append(None)        # number illegible
    else:segs[-1].append(t)
segs=[s for s in segs if s]
def cover(seg,K):
    # best number of GROUPS covered by non-overlapping lexicon words made of whole groups
    n=len(seg);v=[K.get(x,'#') if x else '#' for x in seg];best=[0]*(n+1);bk=[None]*(n+1)
    for i in range(1,n+1):
        best[i]=best[i-1];bk[i]=(i-1,None);s=''
        for j in range(i-1,-1,-1):
            s=v[j]+s
            if '#' in s or len(s)>ML:break
            if s in lex and best[j]+(i-j)>best[i]:best[i]=best[j]+(i-j);bk[i]=(j,s)
    out=[];i=n
    while i:
        j,w=bk[i];out.append(w.upper() if w else '['+v[i-1]+']');i=j
    return best[n],out[::-1]
N=sum(map(len,segs))
def score(K):return sum(cover(s,K)[0] for s in segs)/N
r=score(K);rnd=random.Random(481575);ks=sorted(K);W=[]
for _ in range(200):
    v=[K[k] for k in ks];rnd.shuffle(v);W.append(score(dict(zip(ks,v))))
print('mode',mode,'names_removed',nonames,'lex',len(lex),'groups',N,'known',sum(x in K for s in segs for x in s))
print('coverage %.4f  controls max %.4f mean %.4f  margin %.4f'%(r,max(W),sum(W)/200,r-max(W)))
print('PASS' if r>=.85 and r>=max(W)+.30 else 'FAIL')
for s in segs:print(' '.join(cover(s,K)[1]))
