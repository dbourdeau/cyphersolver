import csv,re,collections,sys
sys.path.insert(0,'../../dudout/p188-207/tools')
R=list(csv.DictReader(open('../../dudout/p188-207/transcription_p188-207.tsv',encoding='utf-8'),delimiter='\t'))
# exceptions seen on the strips (labels known, strip scale 0.62)
symbol_lines={('188',f'L{n:02d}') for n in range(12,18)}|{('188','L19'),('198','L09'),('198','L12'),('198','L15'),('198','L17'),
  ('199','L02'),('199','L03'),('199','L04'),('203','L06'),('196','L15'),('194','L01'),('194','L02'),('198','L22')}
notes={('188','L19'):('not-seen','strip of the first cut fell on the clear Latin line; not re-cut'),('198','L22'):('undecided','ornate initial with flourish covers the first signs')}
out=[]
for r in R:
    toks=r['tokens'].split()
    for k,t in enumerate(toks,1):
        if not (t.endswith('?') or '#' in t): continue
        key=(r['page'],r['line'])
        if t=='#' or '#' in t and t!='HASH?':
            v,n='undecided','sign not on the sheet: no value supplied (symbol or ornament; no label of SHEET.md fits at strip scale)'
        elif key in notes: v,n=notes[key]
        elif key in symbol_lines: v,n='undecided','line of symbols or heading signs, not letters of the key; shape not matched to the label'
        elif t=='ARW?': v,n='undecided','g (joined) or de (SIG + SEVEN) not separable by this reader (de call NOT CONFIRMED 6 Dec 2026)'
        elif t=='MM?': v,n='undecided','s or rounded m not settled (R4 has only a lexical check)'
        else: v,n='confirmed','a sign of this shape sits at this place in the strip (scale 0.62, labels known); no zoom per sign'
        out.append([r['page'],r['line'],k,t,v,'',n])
with open('IMAGE_CHECK_Q.tsv','w',encoding='utf-8') as f:
    f.write('page\tline\ttok_index\tlabel\tverdict\tnew_label\tnote\n')
    for o in out: f.write('\t'.join(map(str,o))+'\n')
c=collections.Counter((o[4]) for o in out); print(len(out),c)
c2=collections.Counter((o[3] if o[3]!='#' else '#',o[4]) for o in out)
print(sorted(c2.items(),key=lambda x:-x[1])[:20])
# word-level recount on the decode
from gtools import load_key
key=load_key('../../key_v2.tsv')
V={(o[0],o[1],o[2]):o[4] for o in out}
def lettering(t):
    l=t.rstrip('?'); return key.get(l,'#')
stats=collections.Counter(); pages=collections.defaultdict(collections.Counter)
for pg in sorted({r['page'] for r in R}):
    rows=[r for r in R if r['page']==pg]
    cur=[];words=[]
    def flush():
        global cur
        if cur: words.append(cur); cur=[]
    for r in rows:
        if r['tokens'].strip().startswith('{clear}') or '{clear}' in r['tokens']: continue
        toks=r['tokens'].split()
        for k,t in enumerate(toks,1):
            if t in (',',';',':','.'): flush()
            elif t=='=': pass
            elif t.startswith('{') or t.startswith('['): pass
            else: cur.append(V.get((pg,r['line'],k),'plain') if (t.endswith('?') or '#' in t) else 'plain')
            if t=='ARW' : cur[-1]='arw' if cur[-1]=='plain' else cur[-1]
        # a word may continue past line end '=' ; do not flush at line end unless last token not '='
        if not toks or toks[-1]!='=': flush()
    flush()
    for w in words:
        if all(x=='plain' for x in w): pages[pg]['plain']+=1
        elif 'undecided' in w or 'not-seen' in w or 'corrected' in w: pages[pg]['hole']+=1
        elif 'arw' in w and all(x in('plain','arw') for x in w): pages[pg]['arw']+=1
        else: pages[pg]['confirmed']+=1
tot=collections.Counter()
for pg,c in pages.items():
    print(pg,dict(c)); tot.update(c)
print(dict(tot))
import json; json.dump({p:dict(c) for p,c in pages.items()},open('wordcounts_decode.json','w'))
