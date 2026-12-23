"""words.txt against the key's output (runs.tsv through decode.py): refuses a word list that is not the decode, counts the cipher words, and
writes decrypt.txt (the key's output, unedited), reading.md, translation.md and validation.tsv.   python words.py"""
import csv,re,sys,os,collections
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf8')
from decode import K,OTHER
runs=collections.OrderedDict(); pre={}
for r in csv.DictReader(open('runs.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    m=re.match(r'y=(\d+)',r['line']); k=r['view']+' y='+m[1]
    if k in OTHER: continue
    runs.setdefault(r['view']+':'+m[1],[]).append((r['signs'] or '').split()); pre.setdefault(r['view']+':'+m[1],[]).append((r['before'] or '').strip())
def dec(gs):
    t=''
    for g in gs:
        if g[0]=='{' or g[-1]=='}' or t.count('{')>t.count('}'): t+=' '+g+' ' ; continue
        q=g.rstrip('?') or g; t+=K.get(q,'<'+q+'>')
    return t
def sq(t): return re.sub(r'\s+','',t)
used=set(); P=[]; C=collections.Counter(); D=[]; val=[]
for l in open('words.txt',encoding='utf8'):
    if l[0]=='#' or not l.strip(): continue
    place,ws,en=[x.strip() for x in l.split('|')]; v,ys=place.split(':'); gs=[]; before=None
    for y in ys.split(','):
        a=re.match(r'(\d+)([ab]?)',y); key=v+':'+a[1]; i='ab'.find(a[2]) if a[2] else None
        parts=runs[key] if i is None else [runs[key][i]]
        if i is None and len(parts)>1: raise SystemExit(f'{place}: {len(parts)} runs on {key}, name a/b')
        used.add((key,i or 0)); gs+=parts[0]
        if before is None: before=pre[key][i or 0]
    d=dec(gs); toks=[]; out=[]
    for w in re.findall(r'\{[^}]*\}|[^\s{}]+',ws):
        if w[0]=='{': toks.append(w); out.append('{'+w[1:-1]+'}'); continue
        if w[0]=='_': toks.append(w[1:]); out.append(w[1:]); continue
        C['words']+=1
        if w[0]=='?': toks.append(w[1:]); out.append('[...]'); C['unread']+=1
        elif '=>' in w: a,b=w.split('=>'); toks.append(a); out.append('['+b+']'); C['corrected']+=1
        elif '~>' in w: a,b=w.split('~>'); toks.append(a); out.append('['+b+']'); C['second value']+=1
        else: toks.append(w); out.append(w); C['read']+=1
    if sq(''.join(toks))!=sq(d): print('DIFF',place,'\n  words ',sq(''.join(toks)),'\n  decode',sq(d))
    D.append((place,re.sub(r' +',' ',d).strip())); P.append((place,before,' '.join(out),en))
    for g in gs:
        q=g.rstrip('?')
        if g[0]=='{' or g[-1]=='}' or K.get(q)==' ': continue
        val.append((q,K.get(q,'?')))
allr={(k,i) for k,v in runs.items() for i in range(len(v))}
print('runs without a passage:',sorted(allr-used)); n=C['words']; print(dict(C),'read %.3f'%(C['read']/n),'with second values %.3f'%((C['read']+C['second value'])/n),'signs',len(val),'valued',sum(b!='?' for a,b in val))
open('decrypt.txt','w',encoding='utf8').write('# runs.tsv through the key in decode.py, unedited. View:line (y on the 1773-pixel page). <X> = sign without a value; {} = clear text.\n'+''.join(f'{a}\t{b}\n' for a,b in D))
open('reading.md','w',encoding='utf8').write(open('reading_head.md',encoding='utf8').read()+''.join(f'**{a}** ({b} ...)\n\n{c}\n\n' for a,b,c,e in P))
open('translation.md','w',encoding='utf8').write(open('translation_head.md',encoding='utf8').read()+''.join(f'- {a}: {e}.\n' for a,b,c,e in P))
open('validation.tsv','w',encoding='utf8').write('# model: ar-mamluk\n# source: runs.tsv through decode.py\n# note: dividers and clear text left out; LA reads two letters\n'+''.join(f'{a}\t{b}\n' for a,b in val))
