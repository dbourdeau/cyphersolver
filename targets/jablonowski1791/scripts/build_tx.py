"""build_tx.py: join blind cipher Dn and blind clear Kn into scorer_B tx format.
Rules (fixed before any scoring, 4 Dec 2026): cipher: drop '# s...' headers and {clear text}; marks '^a'..'^z' -> '_a'..'_z',
'^α' -> '_a'; a group with two marks keeps the first; '^x' (unread mark) -> '_x' (no key row, so no value); dashes kept (ignored by scorer).
Clear: drop '# s...' headers and lines starting '[' (margin notes); everything else is G text."""
import re,sys
d,k,out=sys.argv[1:4]
C=[]
for l in open(d,encoding='utf-8'):
    l=l.strip()
    if not l or l.startswith('#'): continue
    l=re.sub(r'\{[^}]*\}','',l)
    toks=[]
    for t in l.split():
        t=t.replace('^α','^a')
        m=re.match(r'^(\d+)((?:\^[a-zα])*)(\??)$',t)
        if m:
            marks=re.findall(r'\^([a-z])',m.group(2))
            toks.append(m.group(1)+('_'+marks[0] if marks else '')+m.group(3))
        else: toks.append(t)
    if toks: C.append('C '+' '.join(toks))
G=[]
for l in open(k,encoding='utf-8'):
    s=l.strip()
    if not s or s.startswith('#') or s.startswith('['): continue
    G.append('G '+s)
open(out,'w',encoding='utf-8').write('\n'.join(['P '+out]+G+C)+'\n')
print(out,len(G),'G lines',sum(len(c.split())-1 for c in C),'cipher tokens')
