import subprocess,re,math,random,sys,unicodedata,collections,hashlib,json
R='.';D='./'
def git(*a): return subprocess.run(['git','-C',R,*a],capture_output=True).stdout
def cat(paths,ref='origin/main'):
    inp='\n'.join(f'{ref}:{p}' for p in paths).encode()+b'\n'
    out=subprocess.run(['git','-C',R,'cat-file','--batch'],input=inp,capture_output=True).stdout
    res={};i=0
    for p in paths:
        j=out.index(b'\n',i);h=out[i:j].split()
        if h[-1]==b'missing': i=j+1;continue
        n=int(h[2]);res[p]=out[j+1:j+1+n].decode('utf8','replace');i=j+2+n
    return res
def norm(s):
    s=s.lower().replace('ñ','\1');s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).replace('\1','ñ')
    return re.sub('[^a-zñ]','',s)
def parse(t):
    d={}
    for l in t.splitlines():
        if l.startswith('#'):continue
        c=re.split(r'\t|,|;',l)
        if len(c)<2: continue
        a=c[0].strip().strip('"')
        if re.fullmatch(r'\d{1,3}',a):
            v=c[1].strip().strip('"')
            if '?' in v or '/' in v: v=re.split('/',v)[0].replace('?','')
            v=norm(v)
            if 1<=len(v)<=14 and int(a) not in d: d[int(a)]=v
    return d
def text(s):
    out=[]
    for m in re.finditer(r'\[([^\]]*)\]|(\d+)',s): out.append(('c',norm(m[1])) if m[1] is not None else ('g',int(m[2])))
    return out
class LM:
    def __init__(s,corpus,n=5):
        s.n=n;s.c=collections.Counter();s.t=collections.Counter()
        for i in range(len(corpus)):
            for k in range(n):
                if i-k<0:break
                s.c[corpus[i-k:i+1]]+=1;s.t[corpus[i-k:i]]+=1
        s.m={}
    def p(s,h,ch):
        k=(h,ch)
        if k in s.m:return s.m[k]
        p=1/27
        for j in range(0,s.n):
            hh=h[len(h)-j:] if j else ''
            if len(hh)<j:break
            t=s.t.get(hh,0)
            if t: p=(s.c.get(hh+ch,0)+4*p)/(t+4)
        s.m[k]=math.log(p);return s.m[k]
def score(tx,key,lm):
    h='';tot=0;n=0;PEN=-4.5
    for k,v in tx:
        if k=='c':
            if h.endswith('?') or not h: h=v;continue
            for ch in v[:3]: tot+=lm.p(h[-4:].split('?')[-1],ch);n+=1;h+=ch
            h+=v[3:];continue
        w=key.get(v)
        if w is None: tot+=PEN*1.5;n+=1.5;h+='?';continue
        for ch in w: tot+=lm.p(h[-4:].split('?')[-1],ch);n+=1;h+=ch
    return tot/n
def cover(tx,key):
    g=[v for k,v in tx if k=='g'];return sum(v in key for v in g)/len(g)
def render(tx,key): return ' '.join('['+v+']' if k=='c' else key.get(v,'#%d'%v) for k,v in tx)
def corpus():
    ps=[p for p in git('ls-tree','-r','--name-only','origin/main','targets').decode().split('\n') if re.search(r'targets/(diaz1911|guerra1911|murguia191\d|rubio1913|carranza191\d|alvarado1916|pesqueira191\d|castro1916|gonzalez191\d|delallave1911|interior1911|ernestomadero1911|madero191\d|blanquet1914|veracruz1914|villa1914|cabrera1916|calles19\d\d|estrada1916|trevino1916|obregon\w+|amaro1923|mccarty1911|dallas1911|gonzalezcosio1908|limantour\w+|reyes\w+|diaz1886|servin1923)/.*reading.*\.(md|txt)$',p)]
    t=''.join(norm(' '.join(l for l in x.splitlines() if not l.startswith(('#','|','-')))) for x in cat(ps).values())
    es=[open(f,encoding='utf8',errors='replace').read() for f in sys.argv[1:]]
    return ''.join(norm(x) for x in es)+t*3
GR={'C0':[('317','abcdefghij','4937802615'),('892','klmnñopqrs','4937802615'),('645',list('tuvwxyz')+['ll','ch','ya'],'4937802615')],
'A1':[('318',list('pyrhune')+['ll','t'],'237415869'),('567','cmzokdqvb','237415869'),('429','iflsgañxj','237415869')],
'A2':[('673',list('uqhñi')+['ll','y','b','o'],'725394681'),('495','gxrdzsfwj','725394681'),('128','kctlamvpe','725394681')],
'REY':[('149','abcdefghij','1425368079'),('258','klmnñopqrs','1425368079'),('367','tuvwxyz','1425368')]}
def fiches():
    out={}
    for n,g in GR.items():
        rc={};cr={}
        for rows,let,cols in g:
            for r in rows:
                for l,c in zip(let,cols): rc[int(r+c)]=l;cr[int(c+r)]=l
        out['1557.1/'+n+'-RC']=rc;out['1557.1/'+n+'-CR']=cr
    w=parse(git('show','origin/main:targets/ornelas1914/plan/frozen_run/keys/clave0_words.tsv').decode())
    for k in ('RC','CR'): out['1557.1/C0-'+k].update(w)
    a={},{}
    for l in git('show','origin/main:targets/melendez1912/alfabeto_21.tsv').decode().splitlines():
        c=l.split('\t')
        if l[0]!='#' and c[0]!='sign' and not c[0].isdigit():
            for i in (0,1): a[i][int(c[i+1].strip('?'))]=c[0]
    out['1557.1/21-I'],out['1557.1/21-II']=a
    return out
