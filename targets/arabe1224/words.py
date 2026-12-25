"""words.txt against the key's output (runs.tsv through decode.py): refuses a word list that is not the decode, counts the cipher words, and
writes decrypt.txt (the key's output, unedited), reading.md, translation.md and validation.tsv.   python words.py
Left out of the count: the group PH I PH (a mark for the person's name, no letters) and the single letters under the ingredients of 195R."""
import csv,re,sys,os,collections
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf8')
from decode import K
runs=collections.OrderedDict(); pre={}; nph=n195=0
for r in csv.DictReader(open('runs.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    k=r['view']+r['page'][0]+':'+r['line'].split()[0]; s=r['signs_right_to_left']
    if 'PH' in s.split(): nph+=1; continue
    if k.startswith('195R'): n195+=1; continue
    runs.setdefault(k,[]).append([g for g in s.split() if g!='|']); pre.setdefault(k,[]).append((r['words_before'] or '').strip())
def dec(gs): return ''.join(g if g[0]=='{' else K.get(g.rstrip('?'),'<'+g.rstrip('?')+'>') for g in gs)
sq=lambda t:re.sub(r'\s+','',t)
used=set(); P=[]; C=collections.Counter(); D=[]; val=[]
for l in open('words.txt',encoding='utf8'):
    if l.startswith('# ') or not l.strip(): continue
    place,ws,en=[x.strip() for x in l.split('|')]; gs=[]; before=None
    for p in place.split('+'):
        a=re.match(r'(\d+[RL]:(?:\d+|margin))([a-z]?)$',p); i='abc'.index(a[2]) if a[2] else 0
        if not a[2] and len(runs[a[1]])>1: raise SystemExit(f'{p}: {len(runs[a[1]])} runs, name a/b')
        used.add((a[1],i)); gs+=runs[a[1]][i]; before=pre[a[1]][i] if before is None else before
    d=dec(gs); toks=[]; out=[]
    for w in ws.split():
        C['words']+=1
        if w[0]=='?': toks.append(w[1:]); out.append('[...]'); C['unread']+=1
        elif '=>' in w: a,b=w.split('=>'); toks.append(a); out.append('['+b.replace('+',' ')+']'); C['corrected']+=1
        elif w[0]=='#': toks.append(w[1:]); out.append(w[1:]); C['read']+=1; C['numbers']+=1
        else: toks.append(w); out.append(re.sub(r'\{wiped\}','',w).replace('{','').replace('}','')); C['read']+=1
    if sq(''.join(toks))!=sq(d): print('DIFF',place,'\n  words ',sq(''.join(toks)),'\n  decode',sq(d))
    D.append((place,d)); P.append((place,before,' '.join(out),en))
    val+=[(g.rstrip('?'),K.get(g.rstrip('?'),'?')) for g in gs if g[0]!='{']
allr={(k,i) for k,v in runs.items() for i in range(len(v))}
n=C['words']; print('runs without a passage:',sorted(allr-used)); print(dict(C),'read %.3f'%(C['read']/n),'signs',len(val),'valued',sum(b!='?' for a,b in val),'| name marks',nph,'| 195R letters',n195)
open('decrypt.txt','w',encoding='utf8').write('# runs.tsv through the key in decode.py, unedited. View, page (R right, L left) and line. <X> = sign without a value; {} = ordinary letters or damage.\n'+''.join(f'{a}\t{b}\n' for a,b in D))
open('reading.md','w',encoding='utf8').write(open('reading_head.md',encoding='utf8').read()+''.join(f'**{a}** ({b} ...)\n\n{c}\n\n' for a,b,c,e in P))
open('translation.md','w',encoding='utf8').write(open('translation_head.md',encoding='utf8').read()+''.join(f'- {a}: {e}.\n' for a,b,c,e in P))
open('validation.tsv','w',encoding='utf8').write('# model: ar-mamluk\n# source: runs.tsv through decode.py\n# note: clear letters left out\n'+''.join(f'{a}\t{b}\n' for a,b in val))
