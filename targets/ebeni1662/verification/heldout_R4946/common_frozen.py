# Parsing, folding and the plaintext alphabet shared by the solver, test and replay.
import re,html,glob,os,unicodedata
HERE=os.path.dirname(os.path.abspath(__file__)); BASE=os.path.join(HERE,'..')
SIGNS='7J348FgqdDoOacfEnmyrxpPhHC'
AL='abcdefghiklmnoprstuvyzqw'  # q = ö, w = ü; H may stand for the pair gy
def parse(path=None):
    """[(line_id, [words])]; word = list of (sign,doubt); joined line breaks ('=') merge into the first line's word"""
    out=[];carry=None
    for ln in open(path or os.path.join(BASE,'transcription_A.txt'),encoding='utf8'):
        if ln.startswith('#') or not ln.strip(): continue
        lid,rest=ln.rstrip('\n').split(' ',1)
        out.append([lid,rest])
    # clear text may run over lines: strip on the joined text with line markers
    s=' '.join('\x01'+l+' '+r for l,r in out)
    s=re.sub(r'\{[^}]*\}',lambda m:' \x02 '+''.join(re.findall('\x01[A-Z]\\d\\d ',m[0])),s)
    s=s.replace('[x]',' ').replace('[_]','_')
    res=[];cur=None;join=False
    for tok in s.split():
        if tok[0]=='\x01': cur=tok[1:]; res.append((cur,[])); continue
        if tok=='\x02': continue
        tok=tok.strip(',.')
        if not tok: continue
        nj=tok.endswith('='); t=tok.rstrip('=')
        w=[]
        for ch in t:
            if ch=='?' and w: w[-1]=(w[-1][0],True)
            elif ch=='?': pass
            elif ch=='_' or ch in SIGNS: w.append((ch,False))
            else: raise ValueError((cur,tok,ch))
        if join: res[-2][1][-1].extend(w) if res[-2][1] else None
        else: res[-1][1].append(w)
        if join and nj: raise ValueError('double join '+cur)
        join=nj
    return res
def fold(t):
    t=t.lower().replace('ő','ö').replace('ű','ü').replace('ö','q0').replace('ü','w0')
    t=''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c))
    t=t.replace('q0','\x03').replace('w0','\x04').replace('x','ksz').replace('q','k').replace('w','v').replace('\x03','q').replace('\x04','w')
    t=t.replace('cz','c').replace('cs','c').replace('ch','c').replace('c','cz').replace('j','i')
    return re.sub(r'[^'+AL+']+',' ',t)
def corpus(skip=('rml5211',)):
    d='/Users/sharedprojects/Documents/Shared Projects/Historical Ciphers/sources/raw/ebeni1662_2026-12-21/mek06208/*.html'
    docs=[]
    for f in sorted(glob.glob(d)):
        if any(s in f for s in skip): continue
        t=open(f,'rb').read().decode('utf8','replace')
        t=re.sub(r'(?s)<head.*?</head>|<(script|style).*?</\1>','',t); t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\[[^\]]*\]','',t)
        docs.append((os.path.basename(f),fold(t).strip()))
    return docs
