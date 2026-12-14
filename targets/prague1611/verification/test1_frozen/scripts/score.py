# Frozen held-out test for rudolf1608. Usage:
#   python3 score.py build_lexicon <hurter_1851_djvu.txt> <freeze dir>
#   python3 score.py run <freeze dir> <agreed.txt> <letters, e.g. 2,3> <out dir>
import sys,re,json,random,unicodedata,collections,hashlib
def norm(w):
    w=unicodedata.normalize('NFC',w.lower())
    w=w.replace('ſ','s').replace('ß','ss')
    w=unicodedata.normalize('NFD',w); w=''.join(c for c in w if not unicodedata.combining(c))
    return w.replace('v','u').replace('j','i').replace('y','i')
if sys.argv[1]=='build_lexicon':
    txt=open(sys.argv[2],encoding='utf-8').read()
    txt=re.sub(r'[⸗\-¬]\s*\n\s*','',txt)
    cnt=collections.Counter(norm(t) for t in re.findall(r"[^\W\d_]+",txt))
    lex={w for w,c in cnt.items() if c>=2 and len(w)>=2 and re.fullmatch('[a-z]+',w)}
    l1=open(sys.argv[3]+'/letter1_decipherment_reading.txt',encoding='utf-8').read()
    l1=re.sub(r'(?m)^#.*$','',l1)
    lex|={norm(t) for t in re.findall(r"[^\W\d_]+",l1) if len(t)>=2}
    open(sys.argv[3]+'/lexicon.txt','w').write('\n'.join(sorted(lex))+'\n'); print(len(lex),'words'); sys.exit()
fd,agreed,letters,outd=sys.argv[2],sys.argv[3],[int(x) for x in sys.argv[4].split(',')],sys.argv[5]
T=json.load(open(fd+'/table_v1.json',encoding='utf-8'))['table']
codes={}
for ln in open(fd+'/codes_letter1.tsv',encoding='utf-8'):
    if ln.startswith('#') or not ln.strip(): continue
    k,v=ln.rstrip('\n').split('\t',1); codes[k]=v.split(' (')[0]
lex=set(open(fd+'/lexicon.txt').read().split())
def signs(w):
    w=unicodedata.normalize('NFC',w); out=[];i=0
    while i<len(w):
        c=w[i]
        if i+1<len(w) and unicodedata.combining(w[i+1]): c+=w[i+1]; i+=1
        out.append(c); i+=1
    return out
def parse(path,letter):
    words=[];cur=None
    for ln in open(path,encoding='utf-8'):
        m=re.match(r'== Letter (\d)',ln)
        if m: cur=int(m.group(1)); continue
        m=re.match(r'(\d\d): (.*)',ln)
        if not m or cur!=letter: continue
        s=m.group(2)
        s=re.sub(r'\{del:[^}]*\}',' ',s); s=re.sub(r'\[clear:[^\]]*\]',' CLEAR ',s)
        s=re.sub(r'\?\(([^()]|\([^)]*\))*\)','?',s)   # x?(y) -> x? (first reading, flagged)
        sup=False
        for tok in s.split():
            flag=False
            if '^(' in tok: tok=re.sub(r'\^\([^)]*\)?','',tok); flag=True
            tok=tok.strip(',;.:„=()"\'')
            tok=tok.replace('..','')
            if not tok or tok=='CLEAR': continue
            if re.fullmatch(r'[\d?]+',tok): words.append(('CODE',tok,True)); continue
            sg=[];fl=[]
            for c in signs(tok):
                if c=='?': 
                    if fl: fl[-1]=True
                    continue
                sg.append(c); fl.append(c=='#')
            words.append(('W',sg,fl,flag))
    return words
def decode(words,tab):
    out=[]
    for w in words:
        if w[0]=='CODE': out.append(('CODE',w[1],codes.get(w[1].rstrip('?'),'[code '+w[1]+']'),None)); continue
        _,sg,fl,flag=w
        p=''.join(tab.get(c,'?') for c in sg)
        hole=flag or any(fl) or '?' in p
        out.append(('W',''.join(sg),p,hole))
    return out
def score(dec):
    tot=inw=0
    for k,c,p,h in dec:
        if k!='W': continue
        n=len(p); tot+=n
        if len(p)>=2 and '?' not in p and norm(p) in lex: inw+=n
    return inw/tot if tot else 0, tot
if sys.argv[1]=='run':
    res={}
    allw=[]
    for L in letters:
        w=parse(agreed,L); allw+=w
        dec=decode(w,T); s,n=score(dec)
        strict_clean=[d for d in dec if d[0]=='W' and not d[3]]
        strict_ok=[d for d in strict_clean if len(d[2])>=2 and norm(d[2]) in lex]
        res[L]={'score':round(s,4),'letters':n,'words':sum(1 for d in dec if d[0]=='W'),'holes':sum(1 for d in dec if d[0]=='W' and d[3]),
                'strict_words_in_lexicon':len(strict_ok),'strict_clean_words':len(strict_clean)}
        with open(f'{outd}/decode_letter{L}.txt','w',encoding='utf-8') as f:
            for k,c,p,h in dec:
                f.write((f'{c}\t[{p}]' if k=='CODE' else f'{c}\t{p}\t{"HOLE" if h else ""}\t{"in-lex" if (len(p)>=2 and norm(p) in lex) else ""}')+'\n')
    dec=decode(allw,T); S,n=score(dec)
    keys=sorted(T); vals=[T[k] for k in keys]
    rng=random.Random(1608); sh=[]
    for i in range(1000):
        v=vals[:]; rng.shuffle(v); sh.append(score(decode(allw,dict(zip(keys,v))))[0])
    sh.sort()
    res['combined']={'score':round(S,4),'letters':n,'shuffle_max':round(sh[-1],4),'shuffle_99th':round(sh[989],4),'shuffle_mean':round(sum(sh)/len(sh),4)}
    res['pass']= S>sh[-1] and S>=0.55
    json.dump(res,open(f'{outd}/result.json','w'),indent=1); print(json.dumps(res,indent=1))
