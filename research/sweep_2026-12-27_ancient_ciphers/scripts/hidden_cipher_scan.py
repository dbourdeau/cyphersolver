"""Look for text in a simple Greek/Coptic cipher hidden inside printed transcriptions (e.g. printed as magic words).
Every line of the papyri.info editions is decoded with each system; a window is reported when the decoded letters look
like Greek or Coptic and the printed letters do not. Controls: 6 random reciprocal alphabets go through the same steps.
usage: python -X utf8 -I hidden_cipher_scan.py cache.txt out.txt [xml_root ...]   (roots only on the first run)"""
import os,re,sys,math,random,unicodedata
from array import array
cache,outp,*roots=sys.argv[1:]
COP=dict(zip('ⲁⲃⲅⲇⲉⲋⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡⲣⲥⲧⲩⲫⲭⲯⲱ','αβγδεϛζηθικλμνξοπρστυφχψω'))
G='αβγδεϛζηθικλμνξοπϙρστυφχψωϡϣϩϫϭϯ'; IX={c:i for i,c in enumerate(G)}; N=len(G)
def norm(t):
    t=unicodedata.normalize('NFD',t.lower()); o=[]
    for c in t:
        c=COP.get(c,c); c={'ς':'σ','ϲ':'σ','ϥ':'ϙ','ϟ':'ϙ','ⲹ':'ϡ','ⳁ':'ϙ'}.get(c,c)
        if c in IX:o.append(c)
        elif c=='|':o.append(' ')
    return ''.join(o)
if roots:
    with open(cache,'w',encoding='utf8') as fo:
        for r in roots:
            for d,_,fs in os.walk(r):
                for f in fs:
                    if not f.endswith('.xml'):continue
                    b=open(os.path.join(d,f),encoding='utf8',errors='replace').read()
                    m=re.search(r'<div[^>]*type="edition"[^>]*>(.*?)</body>',b,re.S)
                    if not m:continue
                    e=re.split(r'<div[^>]*type="(?:commentary|translation|apparatus|bibliography)"',m.group(1))[0]
                    cop='xml:lang="cop"' in b and any(0x2c80<=ord(c)<=0x2cff for c in e)
                    e=re.sub(r'<(reg|corr|rdg|note|expan_)\b.*?</\1>','',e,flags=re.S); e=re.sub(r'<ex>.*?</ex>','',e,flags=re.S)
                    e=re.sub(r'<gap[^>]*>|<supplied[^>]*>|</supplied>','|',e)
                    for i,l in enumerate(re.split(r'<lb[^>]*>',e)):
                        t=norm(re.sub(r'<[^>]*>','',l))
                        for s in t.split():
                            if len(s)>=8: fo.write(f'{os.path.basename(r)}/{f}\t{i}\t{"c" if cop else "g"}\t{s}\n')
rows=[l.rstrip('\n').split('\t') for l in open(cache,encoding='utf8')]
print(len(rows),'lines',sum(len(r[3]) for r in rows),'letters',flush=True)
def model(txts):
    c3=[1]*(N**3); c2=[N]*(N**2)
    for s in txts:
        x=[IX[c] for c in s]
        for a,b,c in zip(x,x[1:],x[2:]): c3[(a*N+b)*N+c]+=20; c2[a*N+b]+=20
    return array('d',[math.log(c3[i]/c2[i//N]) for i in range(N**3)])
M={'g':model(r[3] for r in rows if r[2]=='g'),'c':model(r[3] for r in rows if r[2]=='c')}
def recip(pairs):
    m=list(range(N))
    for a,b in pairs: m[IX[a]]=IX[b]; m[IX[b]]=IX[a]
    return m
NUM=recip(['αθ','βη','γζ','δϛ','ιϙ','κπ','λο','μξ','ρϡ','σω','τψ','υχ'])
A24='αβγδεζηθικλμνξοπρστυφχψω'
def shift(k):
    m=list(range(N))
    for i,c in enumerate(A24): m[IX[c]]=IX[A24[(i+k)%24]]
    return m
SY={'numeral':NUM,'atbash24':recip([A24[i]+A24[23-i] for i in range(12)])}
for k in(1,2,3,-1,-2,-3):SY['shift%+d'%k]=shift(k)
SY['reversed']=None
random.seed(5)
for j in range(6):
    p=list(A24+'ϛϙϡ');random.shuffle(p);SY['control%d'%j]=recip([p[2*i]+p[2*i+1] for i in range(12)])
W=int(os.environ.get('WIN','12')); 
def tri(x,L):
    return [L[(a*N+b)*N+c] for a,b,c in zip(x,x[1:],x[2:])]
def recovery(size,tries=400):
    """positive control: real lines put into the numeral cipher; share that the scan would report"""
    pool=[r for r in rows if len(r[3])>=size]; ok={'g':[0,0],'c':[0,0]}; n=W-2
    for _ in range(tries*2):
        r=random.choice(pool); k=random.randrange(len(r[3])-size+1); y=[IX[c] for c in r[3][k:k+size]]
        x=[NUM[v] for v in y]; t=max((tri(y,M[l]) for l in 'gc'),key=sum); og=tri(x,M['g']);oc=tri(x,M['c']); ok[r[2]][1]+=1
        for j in range(len(t)-n+1):
            sw=sum(t[j:j+n])
            if sw>FLOOR*n and sw-max(sum(og[j:j+n]),sum(oc[j:j+n]))>GAP*n: ok[r[2]][0]+=1;break
    return ok
hits=[]
FLOOR=float(os.environ.get('FLOOR','-2.55'));GAP=float(os.environ.get('GAP','1.6'))
for z in (W,20,30): print('recovered of enciphered real text, length',z,recovery(z),flush=True)
for f,i,g,s in rows:
    if len(s)<W: continue
    x=[IX[c] for c in s]; best={}
    og=tri(x,M['g']);oc=tri(x,M['c']); n=W-2
    for name,m in SY.items():
        y=x[::-1] if m is None else [m[v] for v in x]
        for lang in 'gc':
            t=tri(y,M[lang]); 
            if m is None: t=t[::-1]
            sw=sum(t[:n]);k=0
            while True:
                if sw>FLOOR*n:
                    o=max(sum(og[k:k+n]),sum(oc[k:k+n]))
                    d=sw-o
                    if d>best.get(name,(0,))[0]: best[name]=(d,sw/n,o/n,k,lang)
                if k+n>=len(t):break
                sw+=t[k+n]-t[k];k+=1
    for name,b in best.items():
        if b[0]>GAP*n:
            y=s[::-1] if SY[name] is None else ''.join(G[SY[name][v]] for v in x)
            hits.append((b[0]/n,name,f,i,g,b[4],s,y))
hits.sort(reverse=True)
from collections import Counter
print('hits per system',Counter(h[1] for h in hits))
with open(outp,'w',encoding='utf8') as fo:
    for h in hits: fo.write('%.2f\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n'%h)
