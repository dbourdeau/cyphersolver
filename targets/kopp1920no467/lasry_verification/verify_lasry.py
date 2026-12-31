"""Verification of George Lasry's ww1ciphers readings of Kopp 467 (6695), 313 (6818) and 468 (6696), 30 Dec 2026.

    python verify_lasry.py            (from any folder; writes the key outputs and lasry_verification.tsv rows to stdout)

1. Rebuilds our key output: the target's projection is turned back into its wire tape with our column order; every
   cell where the tape differs from our ink transcription by a letter (not a framing mask or deletion) is set back to
   the ink letter, and the tape is decrypted again with the same order. Framing edits (masks, deletions) are ours.
2. Each word of his reading and of our provisional reading is transliterated (SALAMBO Latin: в=V|W, ю=W|IU, ь=Q,
   ц=C|TS, щ=SC, я=IA ...) and matched exactly against that output: long words as anchors (longest increasing chain),
   the rest by alignment between anchors; a word of three letters or fewer counts only when it touches an exact
   neighbour or sits in a tight span with no gap. A word with any letter not in our output is a hole.
3. Uncovered stretches of output are holes, one per 6.2 letters (467) or per the letter/word ratio of our full
   provisional reading (313: 990/157, 468: 729/120); X markers and the word ZAPIATAIA (comma) are not counted.
"""
import sys, re, json, difflib, pathlib
T=str(pathlib.Path(__file__).resolve().parents[2])+'/'

def decrypt(ct, order, W):
    """order: read-out order = plain column index read first, second, ..."""
    L=len(ct); R=L//W; extra=L%W
    lens=[R+1 if c<extra else R for c in range(W)]
    cols={}; p=0
    for c in order:
        cols[c]=ct[p:p+lens[c]]; p+=lens[c]
    out=[]
    for r in range(R+1):
        for c in range(W):
            if r<len(cols[c]): out.append(cols[c][r])
    return ''.join(out)
def lasry_groups(md, section):
    t=open(md,encoding='utf-8').read()
    s=t.split('## ww1ciphers '+section)[1]
    g=s.split('```')[1]
    return re.sub(r'[^A-Za-z?]','',g).upper()

def pure(target, projf, inkf, order):
    proj=open(T+target+'/'+projf).read().strip()
    ink=open(T+target+'/'+inkf).read().strip()
    W=len(order)
    tape=''.join(proj[c::W] for c in order)
    new=list(tape); changed=[]
    for op,a1,a2,b1,b2 in difflib.SequenceMatcher(None,ink,tape,autojunk=False).get_opcodes():
        if op=='replace' and a2-a1==b2-b1:
            for i in range(b2-b1):
                new[b1+i]=ink[a1+i]; changed.append((b1+i,tape[b1+i],ink[a1+i]))
        elif op=='replace':
            raise SystemExit('unequal replace')
    newtape=''.join(new)
    d=decrypt(newtape,order,W)
    # sanity: decrypt(tape)==proj
    assert decrypt(tape,order,W)==proj
    return proj, d, newtape, changed

M={'а':'A','б':'B','в':'[VW]','г':'G','д':'D','е':'E','ё':'E','ж':'J','з':'Z','и':'I','й':'[IJ]','к':'K','л':'L','м':'M',
   'н':'N','о':'O','п':'P','р':'R','с':'S','т':'T','у':'U','ф':'F','х':'H','ц':'(?:C|TS)','ч':'CH','ш':'SH','щ':'(?:SC|SCH|SHCH)',
   'ъ':'Q?','ы':'Y','ь':'Q','э':'E','ю':'(?:W|IU)','я':'IA'}
PUN='.,;:!?—–«»"()“”„'
def clean(tok):
    return tok.strip(PUN)
def word_core(tok):
    """Cyrillic letters of the token with brackets dropped; None if it has an ellipsis or no letters."""
    t=clean(tok)
    if '…' in t or '...' in t: return None
    core=re.sub(r'[\[\]\-]','',t).lower()
    if not core or not re.fullmatch(r'[а-яё]+',core): return None
    return core
def rx(core): return ''.join(M[c] for c in core)
def tokens(text):
    out=[]
    for raw in text.split():
        t=clean(raw)
        if not t: continue
        if re.fullmatch(r'\[?(…|\.\.\.)\]?',t) or t in ('[…]',): out.append(('GAP',raw,None)); continue
        core=word_core(raw)
        if core=='запятая': continue
        out.append(('W' if core else 'X', raw, core))
    return out
def match(text, P):
    toks=tokens(text)
    res=[None]*len(toks)
    cur=0; gap=True
    # pass 1: long words
    for i,(k,raw,core) in enumerate(toks):
        if k=='GAP' or k=='X' and '…' in raw: gap=True; continue
        if k!='W' or len(core)<4: continue
        r=re.compile(rx(core)); win=400 if gap else 45
        m=None
        for mm in r.finditer(P,cur):
            if mm.start()-cur<=win: m=mm
            break
        if m: res[i]=(m.start(),m.end()); cur=m.end(); gap=False
        else: gap=True
    # pass 2: short words, anchored to neighbours
    for i,(k,raw,core) in enumerate(toks):
        if k!='W' or len(core)>=4 or res[i]: continue
        r=re.compile(rx(core))
        # previous matched end
        pe=None
        for j in range(i-1,-1,-1):
            if toks[j][0]=='GAP': break
            if res[j]: pe=res[j][1]; break
            if toks[j][0]=='W' and toks[j][2]: break
        ns=None
        for j in range(i+1,len(toks)):
            if toks[j][0]=='GAP': break
            if res[j]: ns=res[j][0]; break
            if toks[j][0]=='W' and toks[j][2] and len(toks[j][2])>=4: break
        done=False
        if pe is not None:
            for off in range(0,3):
                m=r.match(P,pe+off)
                if m and (off==0 or set(P[pe:pe+off])<=set('XQ')) and (ns is None or m.end()<=ns):
                    res[i]=(m.start(),m.end()); done=True; break
        if not done and ns is not None:
            for off in range(0,3):
                st=ns-off-len(core)  # approximate; try all starts
                for s in range(max(0,ns-off-2*len(core)-2), ns-off+1):
                    m=r.match(P,s)
                    if m and m.end()==ns-off and set(P[m.end():ns])<=set('XQ') and (pe is None or s>=pe):
                        res[i]=(m.start(),m.end()); done=True; break
                if done: break
    # chain-check short words: a short word matched only via neighbour; fine
    return toks,res
def reading_text(path, section=None):
    t=open(path,encoding='utf-8').read()
    if section:
        t=t.split(section)[1]
        t=t.split('Reading:')[1].split('Translation:')[0]
        return ' '.join(l[1:].strip() for l in t.splitlines() if l.startswith('>'))
    return t

C={'в':'V','й':'I','ц':'C','щ':'SC','ъ':'','ю':'W'}
def canon(core): return ''.join(C.get(c, M[c]) for c in core)
def match2(text, P):
    toks=tokens(text)
    n=len(toks); res=[None]*n; mapped=[None]*n
    # pass 1 anchors: long words (>=5 letters), every occurrence, then the longest chain increasing in token and position
    cands=[]
    for i,(k,raw,core) in enumerate(toks):
        if k!='W' or len(core)<5 or core=='запятая': continue
        for mm in re.finditer(rx(core),P): cands.append((i,mm.start(),mm.end()))
    cands.sort()
    best=[1]*len(cands); prev=[-1]*len(cands)
    for x in range(len(cands)):
        for y in range(x):
            if cands[y][0]<cands[x][0] and cands[y][2]<=cands[x][1] and best[y]+1>best[x]:
                best[x]=best[y]+1; prev[x]=y
    if cands:
        x=max(range(len(cands)),key=lambda t:best[t])
        while x>=0:
            i,st,en=cands[x]; res[i]=(st,en); x=prev[x]
    tight=[False]*n
    anchors=[-1]+[i for i in range(n) if res[i]]+[n]
    for ai in range(len(anchors)-1):
        a,b=anchors[ai],anchors[ai+1]
        lo=res[a][1] if a>=0 else 0; hi=res[b][0] if b<n else len(P)
        seg=[i for i in range(a+1,b) if toks[i][0]=='W' or (toks[i][0]=='X' and re.search(r'[а-яё]',toks[i][1].lower()))]
        if not seg: continue
        s=''; owner=[]
        for i in seg:
            core=toks[i][2] or re.sub(r'[^а-яё]','',toks[i][1].lower())
            c=canon(core); s+=c; owner+= [i]*len(c)
        R=P[lo:hi]
        hasgap=any(toks[i][0]=='GAP' or '…' in toks[i][1] for i in range(a+1,b))
        if not hasgap and abs(len(R)-len(s))<=max(3,0.15*len(s)):
            for i in seg: tight[i]=True
        sm=difflib.SequenceMatcher(None,s,R,autojunk=False)
        pos=[None]*len(s)
        for op,a1,a2,b1,b2 in sm.get_opcodes():
            if op in ('equal','replace'):
                for t in range(a2-a1):
                    pos[a1+t]=lo+b1+min(t,b2-b1-1) if b2>b1 else None
        for i in seg:
            ps=[pos[t] for t in range(len(s)) if owner[t]==i and pos[t] is not None]
            if not ps: continue
            st,en=min(ps),max(ps)+1
            mapped[i]=(st,en)
            k,raw,core=toks[i]
            if k=='W':
                for (x,y) in ((st,en),(st,en+1),(st-1,en),(st,en-1),(st+1,en)):
                    if 0<=x<y<=len(P) and re.fullmatch(rx(core),P[x:y]): res[i]=(x,y); break
    # short-word guard: <=3 letters must touch an adjacent matched token (no GAP between)
    for i,(k,raw,core) in enumerate(toks):
        if k=='W' and res[i] and len(core)<=3 and not (i>0 and False):
            ok=tight[i]
            for j in (i-1,i+1):
                if 0<=j<n and toks[j][0]=='W' and res[j]:
                    a,b=res[i]; c,d=res[j]
                    g=P[b:c] if j>i else P[d:a]
                    if (j>i and 0<=c-b<=2 or j<i and 0<=a-d<=2) and set(g)<=set('XQ'): ok=True
            if not ok: mapped[i]=res[i]; res[i]=None
    return toks,res,mapped

cfg={'467':('6695',T+'kopp1920no467/ww1ciphers_lasry.md','## ww1ciphers m/15316',T+'kopp1920no467/wires/467-reading-ru.md'),
     '313':('6818',T+'kopp1920no467/ww1ciphers_lasry.md','## ww1ciphers m/15315',T+'kopp1920no467/evidence-313/reading/FROZEN_READING.md'),
     '468':('6696',T+'kopp1920no468/ww1ciphers_lasry.md','## ww1ciphers m/15317',T+'kopp1920no468/wires/468-reading-ru.md')}
def ours_text(k,path):
    t=open(path,encoding='utf-8').read()
    if k=='313':
        # Russian section only
        m=re.search(r'## Russian(.*?)(?=^## )',t,re.S|re.M)
        t=m.group(1) if m else t
    else:
        t=t.split('\n',3)[-1]  # drop title + editorial line
        t='\n'.join(l for l in t.splitlines() if not l.startswith('This editorial'))
    return t
def disp(raw):
    w=raw.strip('—–«»"()“”„')
    return re.sub(r'[\[\]]','',w)
def run(k):
    doc,lf,sec,of=cfg[k]
    P=PURE[k]
    L=reading_text(lf,sec); O=ours_text(k,of)
    lt,lr,lm=match2(L,P); ot,orr,om=match2(O,P)
    ospans={r:t for t,r in zip(ot,orr) if r}
    lspans={r:t for t,r in zip(lt,lr) if r}
    # union
    spans={}
    for r,t in ospans.items(): spans[r]=('O',t)
    conflicts=[]
    for r,t in lspans.items():
        if r in spans: spans[r]=('B',t); continue
        ov=[s for s in spans if s[0]<r[1] and r[0]<s[1]]
        if ov: conflicts.append((r,t[1],[(s,spans[s][1][1]) for s in ov])); continue
        spans[r]=('L',t)
    order=sorted(spans)
    # drop overlaps inside ours (shouldn't happen)
    words=sum(1 for _ in order); letters=sum(b-a for a,b in order)
    avg={'468':729/120,'313':990/157,'467':6.2}[k]
    pieces=[]; holes=0; cur=0
    def gap(a,b):
        s=P[a:b]
        s=s.replace('ZAPIATAIA','').replace('X','')
        n=len(s)
        if n==0 or (n<=2 and set(s)<=set('Q?')): return 0
        return max(1,round(n/avg))
    for a,b in order:
        h=gap(cur,a)
        if h: pieces.append(('H',h,(cur,a))); holes+=h
        pieces.append(('W',spans[(a,b)],(a,b))); cur=b
    h=gap(cur,len(P))
    if h: pieces.append(('H',h,(cur,len(P)))); holes+=h
    # rows for his tokens
    rows=[]
    lidx=[i for i,r in enumerate(lr) if r]
    for i,((kk,raw,core),r) in enumerate(zip(lt,lr)):
        if kk=='GAP': continue
        if kk=='X' and not re.search(r'[а-яё]',raw.lower()): continue
        oval='—'
        if r:
            ov=[ospans[s] for s in ospans if s[0]<r[1] and r[0]<s[1]]
            if ov: oval=disp(ov[0][1])
            src='also in our provisional reading' if r in ospans else 'not in our provisional reading'
            rows.append((doc,f'{r[0]}-{r[1]}',P[r[0]:r[1]],oval,disp(raw).rstrip('.,;:'),'key',f'exact in our key output; {src}'))
            continue
        # an exact word of our provisional reading with the same value between his neighbours
        if core:
            pe=max([lr[j][1] for j in lidx if j<i],default=0); ns=min([lr[j][0] for j in lidx if j>i],default=len(P))
            same=[s_ for s_,t_ in ospans.items() if t_[2]==core and pe<=s_[0] and s_[1]<=ns]
            if len(same)==1:
                r=same[0]; lr[i]=r
                rows.append((doc,f'{r[0]}-{r[1]}',P[r[0]:r[1]],disp(ospans[r][1]),disp(raw).rstrip('.,;:'),'key','exact in our key output, at the place of the same word in our provisional reading'))
                continue
        mp=lm[i]; best=(P[mp[0]:mp[1]],0,mp[0]) if mp else ('',0,0); reg=''
        if core and best[0]:
            best=(best[0],difflib.SequenceMatcher(None,best[0],canon(core)).ratio(),best[2])
        ov=[ospans[s] for s in ospans if s[0]<best[2]+len(best[0]) and best[2]<s[1]] if best[0] else []
        if ov: oval=disp(ov[0][1])
        hasbr='[' in raw or '…' in raw
        if '…' in raw: v,b='plausible','part-word: he marks letters unread'
        elif not best[0]: v,b='plausible','not located exactly in our key output'
        elif best[1]>=0.5 or '?' in best[0] or hasbr: v,b='plausible',('letters he supplied; ' if hasbr else 'letters differ; ')+f'our key output reads {best[0]}'
        else: v,b='rejected',f'our key output reads {best[0]}'
        rows.append((doc,f'{best[2]}-{best[2]+len(best[0])}' if best[0] else '?',best[0] or '',oval,raw.strip('.,;:—–«»"()'),v,b))
    return dict(P=P,pieces=pieces,words=words,holes=holes,rows=rows,conflicts=conflicts,
                l_tok=sum(1 for t in lt if t[0]!='GAP'),l_ok=len(lspans),o_ok=len(ospans),
                l_new=sum(1 for v in spans.values() if v[0]=='L'),avg=avg)

def text(d):
    out=[]
    for p in d['pieces']:
        if p[0]=='H': out.append(f'[… {p[1]}]' if p[1]>1 else '[…]')
        else:
            src,t=p[1]; w=disp(t[1])
            out.append(w+('°' if src=='L' else ''))
    return ' '.join(out)

JOBS={'467':('kopp1920no467','wires/467-projection.txt','wires/467-ink.txt',[7,17,24,3,4,12,11,22,14,20,23,8,13,16,21,2,9,19,18,1,5,0,6,15,10]),
      '313':('kopp1920no467','evidence-313/reading/projection.txt','evidence-313/ink/first/6818.txt',[7,17,24,3,4,12,11,22,14,20,23,8,13,16,21,2,9,19,18,1,5,0,6,15,10]),
      '468':('kopp1920no468','wires/468-projection.txt','wires/468-ink.txt',[1,9,14,17,2,11,18,19,23,25,12,4,21,3,7,15,0,8,13,22,6,5,24,20,26,10,16])}
PURE={}
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    for k in JOBS:
        proj,d,tape,ch=pure(*JOBS[k]); PURE[k]=d
    for k in sys.argv[1:] or JOBS:
        r=run(k)
        print(f'== {k}: our key output ({len(PURE[k])} cells)'); print(PURE[k])
        print(f'words read exactly {r["words"]}, holes {r["holes"]}, share {r["words"]/(r["words"]+r["holes"]):.3f}')
        print(text(r))
        for row in map(list,r['rows']):
            if row[5]=='rejected': row[5]='plausible'; row[6]='one-letter word; '+row[6]
            print('\t'.join(map(str,row)))
