"""Test short Greek texts (inscriptions, papyri) for the simple letter ciphers with a word list, lines joined.
For each text the stretches that ordinary Greek words do not explain, and the whole text, are decoded with every system
and scored by the words found in them. Six random reciprocal alphabets are the control.
usage: python -X utf8 -I short_cipher_scan.py out.txt papyri_cache.txt|- agl_dir xml_root...
papyri_cache is written by papyri_text_cache.py; agl_dir is the ancientgreeklibrary/inscriptions checkout; the roots are EpiDoc folders,
a .jsonl set or iphi.json of the Ithaca / Aeneas release. Do not mix sets that hold the same stone: its cipher text then counts as known words."""
import sys,os,re,math,random,html,unicodedata
from collections import Counter
outp,cache,agl,*roots=sys.argv[1:]
COP=dict(zip('ⲁⲃⲅⲇⲉⲋⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡⲣⲥⲧⲩⲫⲭⲯⲱ','αβγδεϛζηθικλμνξοπρστυφχψω'))
G='αβγδεϛζηθικλμνξοπϙρστυφχψωϡ'; IX=set(G)
VAR={'ς':'σ','ϲ':'σ','ϥ':'ϙ','ϟ':'ϙ','ϝ':'ϛ','ⲹ':'ϡ','ͱ':'','Ϝ':'ϛ'}
def low(t):
    t=unicodedata.normalize('NFD',t.lower())
    return ''.join(VAR.get(COP.get(c,c),COP.get(c,c)) for c in t if not unicodedata.combining(c))
def words(t): return [w for w in re.split(r'[^%s]+'%G,low(re.sub(r'[/\[\]〈〉<>{}⟦⟧\-|]|\(\(.*?\)\)','',t))) if w]
def pieces(t,joined=False):
    """letters as cut: expansions in () dropped, restorations and gaps break the run, line ends do not"""
    t=re.sub(r'\(\(.*?\)\)|\([^()]*\)|\[?\bvac\.? *\]?','',t)
    if joined: t=re.sub(r'[\[\]](?!-)','',t)
    t=re.sub(r'\[[^\]]*\]|---|\.\.+','#',t)
    t=low(t); t=re.sub(r'[^%s#]+'%G,'',t); return [p for p in t.split('#') if p]
T=[]
if os.path.isdir(agl):
    for d,_,fs in os.walk(agl):
        for f in fs:
            if not re.match(r'(part|sec)-',f): continue
            s=open(os.path.join(d,f),encoding='utf8',errors='replace').read()
            for m in re.finditer(r'<article class="passage-row" id="([^"]*)".*?</article>',s,re.S):
                g=' '.join(re.findall(r'<div class="greek-text">(.*?)</div>',m.group(0),re.S))
                T.append((os.path.basename(d),m.group(1)[4:64],html.unescape(re.sub('<[^>]+>','',g))))
for r in roots:
    if r.endswith('.jsonl'):   # Ericu950/Inscriptions_1 on Hugging Face, made from the PHI texts by its authors
        import json
        for l in open(r,encoding='utf8'):
            j=json.loads(l); T.append(('phi-set','phi%s %s'%(j['PHI_ID'],j.get('place')),(j.get('Edition_with_brackets') or '').replace('-','---')))
    if r.endswith('iphi.json'):   # the Ithaca / Aeneas release (Google DeepMind and others, CC BY), made from the PHI texts
        import json
        for j in json.load(open(r,encoding='utf8')):
            T.append(('iphi','phi%s %s'%(j['id'],(j.get('metadata') or j.get('region_sub') or '')[:110]),re.sub('-+','---',j['text'])))
    for d,_,fs in os.walk(r):
        for f in fs:
            if not f.endswith('.xml'): continue
            b=open(os.path.join(d,f),encoding='utf8',errors='replace').read()
            m=re.search(r'<div[^>]*type="edition"[^>]*>(.*?)</div>',b,re.S)
            if not m or len(re.findall('[\u0370-\u03ff\u1f00-\u1fff\u2c80-\u2cff]',m.group(1)))<5: continue
            e=re.sub(r'<(reg|corr|rdg|note|ex)\b.*?</\1>|<!--.*?-->','',m.group(1),flags=re.S); e=re.sub(r'<gap[^>]*>','---',e)
            e=re.sub(r'<lb[^>]*>','/',e); T.append((os.path.basename(r),f,html.unescape(re.sub(r'<[^>]+>','',e)).replace('\n',' ')))
seen=set();U=[]   # the same text is often in two corpora: keep one, so a cipher word never enters the word list twice
for t in T:
    k=''.join(words(t[2]))
    n=re.search(r'isic\d+|hd\d+',t[1].lower()); n=n.group(0) if n else k
    if k and k not in seen and n not in seen: seen|={k,n};U.append(t)
T=U
src=Counter(t[0] for t in T); print('texts per corpus',dict(src),flush=True)
P=[]
if os.path.isfile(cache):
    for l in open(cache,encoding='utf8'):
        f,s=l.rstrip('\n').split('\t'); P.append(('papyri',f,s))
C=Counter(w for t in T+P for w in set(words(t[2])))   # in how many texts, not how often
L=Counter(len(w) for w,c in C.items() if len(w)>=4 and c>=2)
W={w:len(w)*1.2-math.log10(L[len(w)]) for w,c in C.items() if 4<=len(w)<=14 and c>=2}
W={w:v for w,v in W.items() if v>0.5}; print('word list',len(W),'papyrus texts',len(P),flush=True)
# letter model: trigrams of the same texts
c3=Counter();c2=Counter()
for t in T+P:
    for p in pieces(t[2]):
        for k in range(len(p)-2): c3[p[k:k+3]]+=1;c2[p[k:k+2]]+=1
def lm(s): return sum(math.log((c3[s[k:k+3]]+.05)/(c2[s[k:k+2]]+1.35)) for k in range(len(s)-2))/max(1,len(s)-2)
def dp(s):
    n=len(s);best=[0]*(n+1);bk=[None]*(n+1)
    for i in range(1,n+1):
        best[i]=best[i-1]
        for k in range(4,min(14,i)+1):
            v=W.get(s[i-k:i])
            if v and best[i-k]+v>best[i]: best[i]=best[i-k]+v;bk[i]=k
    i=n;sp=[]
    while i>0:
        if bk[i]: sp.append((i-bk[i],i));i-=bk[i]
        else: i-=1
    return best[n],sp[::-1]
A='αβγδεζηθικλμνξοπρστυφχψω'
def rec(p): return str.maketrans({**{a:b for a,b in p},**{b:a for a,b in p}})
SY={'numeral':rec(['αθ','βη','γζ','δϛ','ιϙ','κπ','λο','μξ','ρϡ','σω','τψ','υχ']),
    'numeral, Y or R read for koppa':str.maketrans({**dict(zip('αθβηγζδϛιϙκπλομξσωτψχ','θαηβζγϛδϙιπκολξμωσψτυ')),'υ':'ι','ρ':'ι'}),
    'atbash24':rec([A[i]+A[23-i] for i in range(12)]),'reversed':None}
for k in (1,2,3,-1,-2,-3): SY['shift%+d'%k]=str.maketrans({c:A[(i+k)%24] for i,c in enumerate(A)})
random.seed(11)
for j in range(6):
    p=list(A+'ϛϙϡ');random.shuffle(p);SY['control%d'%j]=rec([p[2*i]+p[2*i+1] for i in range(12)])
def units(t):
    out=[]
    for p in dict.fromkeys(pieces(t)+pieces(t,True)):
        if len(p)<6: continue
        v,sp=dp(p); 
        cov=sum(b-a for a,b in sp)
        if cov<0.5*len(p): out.append((p,v))
        last=0
        for a,b in sp+[(len(p),len(p))]:
            if a-last>=7 and (last,a)!=(0,len(p)): out.append((p[last:a],0))
            last=b
    return out
MIN=float(os.environ.get('MIN','3'));hits=[];nu=0
def good(u,v,y,sc,sp):
    """either enough words, or some words and a letter model score well above the printed text"""
    if sc-v>=MIN and sum(b-a for a,b in sp)>=.35*len(u): return True
    return len(u)>=9 and sc-v>=1 and lm(y)>-2.75 and lm(y)-lm(u)>1.2
for corp,i,t in T+P:
    for u,v in units(t):
        nu+=1
        for n,m in SY.items():
            y=u[::-1] if m is None else u.translate(m)
            sc,sp=dp(y)
            if good(u,v,y,sc,sp):
                cov=sum(b-a for a,b in sp)/len(u)
                hits.append((sc-v,cov,n,corp,i,u,y,' '.join(y[a:b] for a,b in sp)))
hits.sort(reverse=True)
print('units tested',nu,'hits',Counter(h[2] for h in hits))
print('hits, papyri left out',Counter(h[2] for h in hits if h[3]!='papyri'))
with open(outp,'w',encoding='utf8') as fo:
    for h in hits: fo.write('%.1f\t%.2f\t'%h[:2]+'\t'.join(h[2:])+'\n')
# positive control: short real texts put into the numeral cipher
pool=[p for t in T for p in pieces(t[2]) if 12<=len(p)<=24]; ok=0
for _ in range(500):
    p=random.choice(pool);c=p.translate(SY['numeral']);v=dp(c)[0];s,sp=dp(c.translate(SY['numeral']));ok+=good(c,v,c.translate(SY['numeral']),s,sp)
print('real texts of 12-24 letters enciphered and recovered:',ok,'of 500')
t='απκλξκβυωθζνλωεγευβ';y=t.translate(SY['numeral, Y or R read for koppa']);print('IG XIV 321 as printed by I.Sicily:',y,dp(y),lm(y),lm(t),good(t,dp(t)[0],y,*dp(y)))
