"""Babbi figure cipher: table building, deterministic decoding, frozen scoring.
Written by Claude Opus 5.5, 28 Nov 2026. No language model is used in decoding."""
import re, json, gzip, random, collections, difflib, hashlib, os
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
LEX=os.path.join(ROOT,'scratch_upstream','lang','lexicons','it.json.gz')

def norm_key(k):
    k=k.strip()
    if k.endswith(':'): k=k[:-1]+'.'
    if len(k)==1 and k in '0123456789': k=k+'.'     # an undotted single figure in the alignment = the dotted symbol
    return k

def build_table(align_path):
    votes=collections.defaultdict(collections.Counter)
    for line in open(align_path):
        line=line.split('#',1)[0].strip()
        if ':' not in line: continue
        rhs=line.split(':',1)[1] if not re.match(r'^[0-9yu.]+=',line) else line
        for pr in rhs.split():
            if '=' not in pr: continue
            k,v=pr.split('=',1)
            if v in ('X','?') or not k: continue
            votes[norm_key(k)][v]+=1
    table={k:c.most_common(1)[0][0] for k,c in votes.items()}
    return table, {k:dict(c) for k,c in votes.items()}

def parse_line(line):
    s=line.split(':',1)[1] if re.match(r'^L\d+:',line) else line
    s=re.sub(r'\{[^}]*\}','|',s)
    s=re.sub(r'\[del:[^\]]*\]','',s); s=re.sub(r'\[corr:[^>]*>([^\]]*)\]',r'\1',s)
    s=re.sub(r'\[([0-9?yu])/[^\]]*\]',r'\1',s); s=re.sub(r'\[\?(\d+)\]',lambda m:'?'*int(m.group(1)),s)
    s=s.replace('^','').replace('~','').replace(',','').replace(' ','')
    items=[]; i=0
    while i<len(s):
        c=s[i]
        if c in '0123456789?yu':
            d = i+1<len(s) and s[i+1] in '.:'
            items.append((c,d)); i+= 2 if d else 1
        elif c=='|': items.append(('|',False)); i+=1
        else: i+=1
    return items

def decode_items(items, table):
    """DP segmentation. Dotted figure: one symbol. Undotted: pair, or single (penalty). Unknown symbol -> '?'."""
    n=len(items); INF=1e9
    best=[INF]*(n+1); back=[None]*(n+1); best[0]=0
    for i in range(n):
        if best[i]>=INF: continue
        c,d=items[i]
        if c=='|':
            cand=[(1,0,'',None)]
        else:
            cand=[]
            k1=c+'.' if c not in 'yu' or d else c
            if d:
                cand.append((1, 0 if (c+'.') in table else 3, table.get(c+'.','?'), c+'.'))
            else:
                if k1 in table: cand.append((1, 1.0 if c not in 'yu' else 0, table[k1], k1))
                else: cand.append((1, 3.5, '?', k1))
                if i+1<n and items[i+1][0] not in '|':
                    c2,d2=items[i+1]; k2=c+c2
                    pen=0 if not d2 else 0.6
                    if k2 in table: cand.append((2,pen,table[k2],k2))
                    else: cand.append((2,3+pen,'?',k2))
        for step,cost,out,key in cand:
            j=i+step
            if best[i]+cost<best[j]: best[j]=best[i]+cost; back[j]=(i,out,key)
    out=[];keys=[]; j=n
    while j>0:
        i,o,k=back[j]; out.append(o); keys.append(k); j=i
    return ''.join(reversed(out)), [k for k in reversed(keys) if k]

def page_lines(path): return [l for l in open(path) if re.match(r'^L\d+:',l)]

def decode_page(path, table):
    return [decode_items(parse_line(l),table)[0] for l in page_lines(path)]

def norm_it(s):
    s=s.lower().replace('j','i').replace('v','u')
    return re.sub(r'[^a-z?]','',s)

_LEXSET=None
def lexicon():
    global _LEXSET
    if _LEXSET is None:
        d=json.load(gzip.open(LEX)); S=set()
        for w,c in d.items():
            w2=norm_it(w)
            if (len(w2)>=3 and c>=5) or (len(w2)==2 and c>=200): S.add(w2)
        _LEXSET=S
    return _LEXSET

def word_cover(text, strict=False):
    """DP: maximise letters covered by lexicon words (len>=2). Returns (covered, total, words, holes).
    '?' never matches; strict: a word touching '?' is a hole (it cannot be a word anyway)."""
    L=lexicon(); t=text; n=len(t)
    best=[(-1,0)]*(n+1); best[0]=(0,0); back=[None]*(n+1)
    for i in range(n):
        if best[i][0]<0: continue
        # skip one char
        cand=(best[i][0],best[i][1]-1)
        if cand>best[i+1]: best[i+1]=cand; back[i+1]=(i,None)
        for j in range(i+2,min(n,i+16)+1):
            w=t[i:j]
            if '?' in w: break
            if w in L:
                cand=(best[i][0]+len(w),best[i][1])
                if cand>best[j]: best[j]=cand; back[j]=(i,w)
    words=[];j=n
    while j>0:
        i,w=back[j]
        if w: words.append(w)
        j=i
    return best[n][0], n, list(reversed(words))

def page_score(lines):
    txt=norm_it(''.join(lines)); cov,n,words=word_cover(txt)
    return cov/max(n,1), cov, n, words

def shuffled_tables(table, n=1000, seed=20261128):
    rng=random.Random(seed); keys=sorted(table); vals=[table[k] for k in keys]
    for _ in range(n):
        v=vals[:]; rng.shuffle(v); yield dict(zip(keys,v))

def similarity(a,b):
    a=norm_it(a); b=norm_it(b)
    return difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()

def sha(path): return hashlib.sha256(open(path,'rb').read()).hexdigest()
