"""gerlach1252: word recount of reading.md by class (Brice Dudout with Claude, 26 Nov 2026).

    python3 recount_2511.py ../reading.md -v        # as on origin/main (before plate 2511)
    python3 recount_2511.py ../reading.md apply     # with the 8 words settled by plate 2511

Conventions (ours, not the integration's): the contributor's notes are left out ('(continues ...)', '(lines ...)',
'[margin ...]', '[= ...]', pictogram names, '&c.'); an emendation in brackets right after a decoded word is one word
with it ('gesosen [gestossen?]'); pure gaps ('[...]', '[hole]') are not words.
Classes: sure = no mark; probable = '?' and no bracket (value of a doubtful sign taken from sense); restored = a
bracket (supplied letters or emendation); unresolved = forced list below or a damaged fragment.
Read by sense = sure + probable + restored.
"""
import re,sys,json
src=open(sys.argv[1],encoding='utf-8').read()
APPLY='apply' in sys.argv[2:]
# plate 2511: the 8 words settled by shape (controls 3/3)
PATCH=[('p.8','Thue?','Thue'),('p.10','dul?cis','dulcis'),('p.10','pul?wer','pulwer'),('p.10','heil?et','heilet'),
       ('p.13','r?auch','rauch'),('p.13','gereget [geleget?]','geleget'),('p.13','feber?','feber'),('p.13','u?nd','und')]
GLOSS={'[kan?]','[gesund?]','[asa]','[gestossen?]','[den?]','[weichen]','[stillet?]','[epatico]','[machs?]','[geleget?]'}
IRR_FORCE={'[dwe]','d?e?r?','[?]an','chen','gu[hole]n','ges[…]chet','[…]et','e?an'}
pages=[]
for blk in re.split(r'\n### ',src)[1:]:
    head,body=blk.split('\n',1); pages.append((head.split()[0],body.strip()))
res={}; lists={'prob':[],'rest':[],'irr':[]}
tot={'sure':0,'prob':0,'rest':0,'irr':0}
for pg,b in pages:
    if APPLY:
        for p,a,c in PATCH:
            if p==pg:
                assert b.count(a)==1,(pg,a); b=b.replace(a,c)
    b=re.sub(r'\(continues[^)]*\)|\(lines [^)]*\)|\[margin[^\]]*\]|\[= [^\]]*\]|\[[A-Z][a-z]+-Zeichen\]|\[Initiale\]|\[Zeichen\]|&c\.','',b)
    toks=b.split(); words=[]
    for t in toks:
        tt=t.strip('.,;:!()«»"')
        if tt in GLOSS and words: words[-1]+=' '+tt; continue
        if not re.search(r'[A-Za-zäöüß]',tt) or tt in('[hole]',): continue
        words.append(tt)
    c={'sure':0,'prob':0,'rest':0,'irr':0}
    for w in words:
        if w in IRR_FORCE or '[hole]' in w or ('…' in w and not w.startswith('[…') ) : k='irr'
        elif w in IRR_FORCE: k='irr'
        elif '[' in w or ']' in w: k='rest'
        elif '?' in w: k='prob'
        else: k='sure'
        if w.startswith('[…') or w.endswith('…]'): k='irr'
        c[k]+=1
        if k!='sure': lists[k].append(pg+':'+w)
    res[pg]=c
    for k in c: tot[k]+=c[k]
N=sum(tot.values())
for pg,c in res.items():
    n=sum(c.values()); print(pg,c,n,'sure=%.3f sense=%.3f'%(c['sure']/n,(n-c['irr'])/n))
print('TOTAL',tot,N,'sure %.4f  read by sense %.4f'%(tot['sure']/N,(N-tot['irr'])/N))
if '-v' in sys.argv:
    for k,v in lists.items(): print(k,len(v),' | '.join(v))
