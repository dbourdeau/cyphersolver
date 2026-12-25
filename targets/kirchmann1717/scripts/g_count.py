"""g_count.py: G1, G2, G4 and G5 (22 Dec 2026, Claude Opus 5.5). Run from the target folder.

Numbers: transcriptions/g_2026-12-22/settled/ (RULE_C55 for the G pages, stamped). Readings: reading/g_readings.tsv. Count by scripts/count_reading.py
(key alone, with the one-digit doubt rule; slips only where reading/CHECKS_g.tsv records a look). Then a hole is read from the plain text of the time when
(a) the words of the paper, run after run, aligned with that text (difflib), put the hole word in an equal stretch, that is, between the same
neighbours; (b) the second reading of that text has the word too; and, for the freer texts 0054R and 0065R-0067R (class m), (c) at least half
of the word's letters stand in order in the key's decode of the run. Classes: d (the office's decipherment or the clear column), m (the freer
clear texts). Writes reading/COUNT_g.txt, READING_g_words.md, decode/g/<paper>.txt and, when the settled clear text exists, letters/<paper>.md."""
import csv,re,sys,subprocess,tempfile,difflib,unicodedata
from pathlib import Path
H=Path(__file__).resolve().parent.parent; G=H/'transcriptions/g_2026-12-22'
sys.path.insert(0,str(H/'scripts')); import count_reading as cr
PAPERS={'G1':'0046R 0047L 0050R 0051L 0051R','G2':'0052R','G4':'0063R 0064L','G5':'0080R'}
TITLE={'G1':'Kirchmann to Manteuffel, The Hague, 26 Dec 1716 (copy), items 1-10','G2':'Manteuffel to Kirchmann, Berlin, 5 Jan 1717, first part (copy; continued in G2b and P41)',
 'G4':'Manteuffel to Kirchmann, Berlin, mid-January 1717, first part (continued in L68)','G5':'Manteuffel, Pro memoria for Loss, points 1-3, cipher column (continued in G5b)'}
def norm(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
    return ''.join(c for c in s if c.isalpha()).replace('j','i').replace('v','u').replace('y','i')
def ws(t): return [norm(w) for w in re.split(r"[\s.,;:()/=]+",t.replace("&"," et ")) if norm(w)]   # an apostrophe or a hyphen does not split a word (s'il, qu'elles, a-t-il)
def tsvtext(p): return ' '.join(l.rstrip('\n').split('\t',2)[2] for l in open(p) if l.count('\t')>=2 and not l.startswith('page\t'))
def clearfile(p): return ' '.join(l for l in open(p) if not l.startswith('#'))
PC=H/'transcriptions/papers_clear/settled'
SRC={'G1a':('0046R 0047L','d',clearfile(H/'clear/C0048R_0049L.txt'),tsvtext(G/'H_words/0048R.tsv')+' '+tsvtext(G/'H_words/0049L.tsv')),
 'G1b':('0050R 0051L 0051R','d',clearfile(H/'clear/C0049_items3-PS.txt'),tsvtext(G/'H_words/0049L.tsv')+' '+tsvtext(G/'H_words/0049R.tsv')),
 'G2':('0052R','m',tsvtext(PC/'0054R.tsv'),tsvtext(PC/'0054R.tsv')),
 'G4':('0063R 0064L','m',tsvtext(G/'H_words/0065R.tsv')+' '+' '.join(tsvtext(PC/f'{p}.tsv') for p in '0066L 0066R 0067L 0067R'.split()),clearfile(H/'clear/C0065_0067.txt')+' '+' '.join(tsvtext(PC/f'{p}.tsv') for p in '0066L 0066R 0067L 0067R'.split())),   # main text: H's reading of 0065R and the settled two readings of 0066L-0067R; check: the reading of 9 Dec 2026
 'G5':('0080R','d',clearfile(H/'clear/C0080L_col.txt'),tsvtext(G/'H_words/0080Ra.tsv'))}
NAMEKEYS={'le b. de gortz':['goer','gort'],'goertz':['goer','gort'],'le b. goertz de suede':['goer','gort'],'le czaar':['czar','czaa'],'la suede':['suede'],'le roi de suede':['suede'],
 'le roy de suede':['suede'],'la suede':['suede'],'congres':['congres'],'congress':['congres'],'s.e. le feldm. flemming':['feldm','flem'],'les etats de suede':['etats'],
 "le roy d'angleterre":['angl'],'la cour de dresde':['dresd'],'le c. de reventlau':['reuentl'],'vienne':['uienne']}
def lcs(a,b):
    D=[[0]*(len(b)+1) for _ in range(len(a)+1)]
    for i in range(len(a)):
        for j in range(len(b)): D[i+1][j+1]=D[i][j]+1 if a[i]==b[j] else max(D[i][j+1],D[i+1][j])
    return D[-1][-1]
def main():
    plain,struck=cr.load_key(H/'keys/R5075_key.tsv')
    td=Path(tempfile.mkdtemp())
    for f in (G/'settled').glob('0*.tsv'): (td/(f.stem+'_settled.tsv')).write_text(f.read_text())
    out=subprocess.run([sys.executable,str(H/'scripts/count_reading.py'),str(H/'keys/R5075_key.tsv'),str(td),str(H/'reading/g_readings.tsv'),'-',str(H/'reading/CHECKS_g.tsv'),'--detail'],capture_output=True,text=True).stdout
    T={}
    for p in [x for v in PAPERS.values() for x in v.split()]:
        T[p]={r['run_no']:r['numbers'].split() for r in csv.DictReader(open(G/'settled'/f'{p}.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE)}
    def dec(p,run):
        s=''
        for v,i,vals in cr.decode(T[p][run],plain,struck): s+=v if v is not None and len(v)<3 else '#'
        return norm(s)
    W=[]   # page, run, word, class
    D=[]   # for the letters: page, run, word as written in the run, index into W
    for line in out.splitlines():
        if not re.match(r'00\d\d[LR]\t',line): continue
        p,run,txt=line.split('\t')
        for m in re.finditer(r'(<[^>]+>[a-z]*|\S+?)(\((hole|read|read-doubt|read-slip|read-gloss|fragment, read|fragment, hole)\))?(?=\s|$)',txt):
            w,c=m[1],m[3] or 'read'
            if c.startswith('fragment'): D.append((p,run,w,-1 if c.endswith('read') else -2)); continue
            if w.startswith('-') and W and W[-1][2].endswith('-'):   # second half of a word cut by clear text: one word with the first half
                W[-1][2]=W[-1][2][:-1]+'|'+w[1:]
                if c=='hole': W[-1][3]='hole'
                D.append((p,run,w,len(W)-1)); continue
            D.append((p,run,w,len(W)))
            W.append([p,run,w,{'read':'key','read-doubt':'key (one-digit doubt)','read-slip':'slip seen on the image'}.get(c,'hole')])
    byrun={}
    for i,w in enumerate(W): byrun.setdefault((w[0],w[1]),[]).append(i)
    for k,(pages,cls,p1,p2) in SRC.items():
        seq=[];who=[]   # the paper's whole text: clear words (who None) and cipher words (who = index into W)
        for p in pages.split():
            toks,put=place(p); prev=False
            for i,w in enumerate(toks):
                if w.strip('.,;:')=='#':
                    for rn in put.get(i,[]):
                        for j in byrun.get((p,rn),[]):
                            m=re.match(r'<([^>]+)>(\w*)$',W[j][2])
                            if m:   # a name stands in the alignment as its words (la Suede -> la, suede; <Ministre>s -> ministres)
                                nt=ws(m[1]) or ['#name']; nt[-1]+=norm(m[2])
                                for x in nt: seq.append(x); who.append(j)
                            else: seq.append(norm(W[j][2]) or '#?'); who.append(j)
                    continue
                if w.startswith('[del:') or w.startswith('«') or (w.endswith(']') and i and toks[i-1].startswith('[del:')): continue
                for x in ws(w): seq.append(x); who.append(None)
        P1=ws(p1); P2=set(ws(p2))
        MB=difflib.SequenceMatcher(None,seq,P1,autojunk=False).get_matching_blocks()
        pos={a_+t:b_+t for a_,b_,n in MB for t in range(n)}
        def credit(j): W[j][3]='plain text of the time ('+('decipherment or clear column' if cls=='d' else 'freer clear text')+')'
        inblock={}
        for a_,b_,n in MB:
            for t in range(n): inblock[a_+t]=n
        for j in set(x for x in who if x is not None and W[x][2].startswith('<') and W[x][3]=='hole'):   # a name: all its words matched, one at least with a neighbour
            qs=[q for q,x in enumerate(who) if x==j]
            if all(q in inblock for q in qs) and any(inblock[q]>=2 for q in qs): credit(j)
        for a_,b_,n in MB:
            for t in range(n):
                q=a_+t
                if n<2:   # a word matched alone counts only if it has four letters or more and lies between the plain-text places of its matched neighbours, close to one of them
                    if len(seq[q])<4: continue
                    lo=max([pos[x] for x in pos if x<q],default=-1); hi=min([pos[x] for x in pos if x>q],default=len(P1))
                    if not (lo<b_+t<hi and (b_+t-lo<=3 or hi-(b_+t)<=3)): continue
                j=who[q]
                if j is None or W[j][3]!='hole' or W[j][2].startswith('<') or seq[a_+t] not in P2: continue
                if cls=='m' and lcs(seq[a_+t],dec(W[j][0],W[j][1]))*2<len(seq[a_+t]): continue
                credit(j)
        for q,j in enumerate(who):   # names, and words cut by clear letters: looked for between the plain-text places of their matched neighbours
            if j is None or W[j][3]!='hole': continue
            lo=max([pos[x] for x in pos if x<q],default=-1); hi=min([pos[x] for x in pos if x>q],default=len(P1))
            if hi-lo>8: continue
            w=W[j][2]
            if w.startswith('<'):
                ks=NAMEKEYS.get(w.strip('<>').lower())
                if ks and any((t.startswith(k) or (len(k)>=4 and k in t)) for t in P1[lo+1:hi] for k in ks) and any((t.startswith(k) or (len(k)>=4 and k in t)) for t in P2 for k in ks): credit(j)
            elif '|' in w:
                rx=re.compile('.*'.join(re.escape(norm(x)) for x in w.split('|')))
                if any(rx.fullmatch(t) for t in P1[lo+1:hi]) and any(rx.fullmatch(t) for t in P2): credit(j)
    L=['# G1, G2, G4, G5: count of 22 Dec 2026 (scripts/g_count.py)','','Layers: key alone (one-digit doubt rule included); + the office\'s decipherment or clear column (d); + its freer clear texts (m); holes.','']
    S=dict(words=0,key=0,d=0,m=0,hole=0)
    for P,pages in PAPERS.items():
        t=dict(words=0,key=0,d=0,m=0,hole=0)
        for w in W:
            if w[0] not in pages.split(): continue
            t['words']+=1; c=w[3]
            t['key' if c.startswith('key') or c.startswith('slip') else 'd' if 'decipherment' in c else 'm' if 'freer' in c else 'hole']+=1
        for x in S: S[x]+=t[x]
        L.append(f"{P} ({TITLE[P]}): {t['words']} cipher words; key alone {t['key']} ({t['key']/t['words']:.3f}); + close text {t['key']+t['d']} ({(t['key']+t['d'])/t['words']:.3f}); + freer text {t['key']+t['d']+t['m']} ({(t['key']+t['d']+t['m'])/t['words']:.3f}); holes {t['hole']}")
    L.append(f"ALL: {S['words']} cipher words; key alone {S['key']} ({S['key']/S['words']:.3f}); + close {S['key']+S['d']}; + freer {S['key']+S['d']+S['m']} ({(S['key']+S['d']+S['m'])/S['words']:.3f}); holes {S['hole']}")
    (H/'reading/COUNT_g.txt').write_text('\n'.join(L)+'\n\nPer run (count_reading.py --detail):\n'+out)
    (H/'READING_g_words.md').write_text('\n'.join(['# Word ledger: G1, G2, G4, G5 (22 Dec 2026)','','Written by `scripts/g_count.py`. Readings by an AI agent (Claude Opus 5.5); no person has checked them.','',
        '| Page | Run | Word | Class |','|---|---|---|---|']+[f'| {a} | {b} | {c.replace("|","+")} | {d} |' for a,b,c,d in W])+'\n')
    (H/'decode/g').mkdir(parents=True,exist_ok=True)
    for P,pages in PAPERS.items():
        o=[f'# {P}: {TITLE[P]}; key DECODE R5075 with its cancel rule, applied to transcriptions/g_2026-12-22/settled/; unedited.','']
        for p in pages.split():
            for run,nums in T[p].items():
                sy=''.join(v if v is not None and len(v)<3 else (f' {v} ' if v is not None else '{'+'/'.join(x or '?' for x in vals)+'}') for v,i,vals in cr.decode(nums,plain,struck))
                o+= [f'{p} run {run}: {" ".join(nums)}','  '+sy.strip()]
        (H/'decode/g'/f'{P}.txt').write_text('\n'.join(o)+'\n')
    letters(W,T,D)
    print('\n'.join(L)); return W
MARK={'key':'{}','key (one-digit doubt)':'{}','slip seen on the image':'{}ˢ','hole':'[{}]'}
def mark(w,c):
    if w=='[?]': return w
    if c.startswith('plain text'): return w+('ᵈ' if 'decipherment' in c else 'ᵐ')
    return MARK[c].format(w)
def place(p):
    """the clear text of page p as tokens, and the runs that go at each cipher place (token index -> run numbers)"""
    f=G/'clear_settled'/(('0080Rb' if p=='0080R' else p)+'.tsv')
    R=list(csv.DictReader(open(G/'settled'/f'{p}.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE))
    toks=[w for r in csv.DictReader(open(f),delimiter='\t',quoting=csv.QUOTE_NONE) for w in re.sub(r'<\d+>','',r['text']).split()]
    # cipher places: a '#' after clear words starts a place; a deleted word does not end a stretch
    slots=[];prev=False;last=''
    for i,w in enumerate(toks):
        if w.strip('.,;:')=='#':
            if not prev: slots.append([i,last,[]])
            prev=True
        elif w.startswith('[del:') or (w.endswith(']') and i and toks[i-1].startswith('[del:')): continue
        else: prev=False; last=w
    lw=lambda t: (ws(t) or [''])[-1]
    SPECIAL={'(top of page)','(new paragraph)','(next line)'}
    sidx=0
    for j,r in enumerate(R):
        a_=r['anchor_words'].strip()
        nxt=next((lw(x['anchor_words']) for x in R[j+1:] if x['anchor_words'].strip() not in SPECIAL),None)
        fits=sidx<len(slots) and (a_ in SPECIAL or lw(a_)==lw(slots[sidx][1]) or (lw(a_) and lw(slots[sidx][1]).startswith(lw(a_)[:4])))
        if a_ in SPECIAL and sidx>0 and sidx<len(slots) and nxt is not None and lw(slots[sidx][1])==nxt: fits=False
        if fits: slots[sidx][2].append(r['run_no']); sidx+=1
        elif sidx>0: slots[sidx-1][2].append(r['run_no'])
        else: slots[0][2].append(r['run_no']); sidx=1
    if sidx!=len(slots): print(f'WARNING {p}: {len(slots)} cipher places, {sidx} filled')

    return toks,{s_[0]:s_[2] for s_ in slots}
def letters(W,T,D):
    by={}
    for p,run,w,i in D: by.setdefault((p,run),[]).append(mark(w,'key' if i==-1 else 'hole' if i==-2 else W[i][3]))
    for P,pages in PAPERS.items():
        o=[f'# {TITLE[P]} ({P}): French text','','HStA Dresden, 10026 Geheimes Kabinett, Loc. 00695/05, frames '+pages.replace(' ',', ')+'.','',
           'Clear text: readers H and K, both blind, collated and settled (`transcriptions/g_2026-12-22/clear_settled/`); places not decided are `«H|K»`.',
           'Cipher: the words as counted in `READING_g_words.md` (key DECODE R5075), in ⟦ ⟧, at the place of their run. Marks: `[word]` a hole (our reading, not',
           'given by the key or by a text of the time); `wordᵈ` given by the office\'s decipherment or clear column, `wordᵐ` by its freer clear text, not by the key;',
           '`<Name>` a name code. A word cut by clear letters stands whole at the first of its runs (`a|b`). Spelling as written; line ends not kept.',
           f'Written by `scripts/g_count.py`; no person has checked it. English: `{P}_en.md`.','']
        for p in pages.split():
            toks,put=place(p)
            cur=[];prev=False
            for i,w in enumerate(toks):
                if w.strip('.,;:')=='#':
                    if i in put: cur.append('⟦'+' '.join(x for rn in put[i] for x in by.get((p,rn),['[?]']))+'⟧'+w.replace('#',''))
                    elif not prev: pass
                    else: cur[-1]=cur[-1]+w.replace('#','') if w!='#' else cur[-1]
                    prev=True; continue
                if w.startswith('[del:') or (w.endswith(']') and i and toks[i-1].startswith('[del:')): cur.append(w); continue
                prev=False
                if cur and cur[-1].endswith('-') and not cur[-1].endswith('⟧'): cur[-1]=cur[-1][:-1]+w
                else: cur.append(w)
            o+=[f'**{p}**','',' '.join(cur),'']
        (H/'letters'/f'{P}.md').write_text('\n'.join(o)+'\n')
if __name__=='__main__': main()
