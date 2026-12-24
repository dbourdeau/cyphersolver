"""Compare two copies of the clear, word by word. usage: compare_clear.py first.txt second.txt
Layout marks only are removed: headers, line numbers, {notes}, line-end hyphens (written - , . or = in the second copy), [?]; [m̄] = mm, [n̄] = n.
Then: spelling differences (case, accents, punctuation) are counted apart from differences of words or letters."""
import re,difflib,sys,unicodedata
def w(p,second):
    out=[];s=open(p,encoding='utf8').read()
    for l in s.splitlines():
        if l[:1]=='#' or l.startswith('==') or l.startswith('ad N') or not re.search('[A-Za-z]',l): continue
        if second: l=re.sub(r'^\d\d\s+','',l)
        l=re.sub(r'\{[^}]*\}','',l).replace('[m̄]','mm').replace('[n̄]','n'); l=re.sub(r'[\[\]?]','',l).strip()
        out.append(l)
    t='\n'.join(out)
    if second:
        for a,b in (('an,\ngetr','angetr'),('Indem,\nn','Indemn'),('soi,\ngn','soign'),('antwor,\nt','antwort'),("j'au,\nr","j'aur"),('be.\nst','best'),('we,\nn','wen')):
            assert a in t,a; t=t.replace(a,b)
    return [x for x in t.split() if re.search('[A-Za-z]',x)]
def n(x): return re.sub("[^a-z]","",unicodedata.normalize('NFD',x.lower().replace('ß','ss')))
a=w(sys.argv[1],0); b=w(sys.argv[2],1); sp=0; d=0
for t,i,j,k,l in difflib.SequenceMatcher(None,[n(x) for x in a],[n(x) for x in b],autojunk=False).get_opcodes():
    if t=='equal': 
        for x,y in zip(a[i:j],b[k:l]):
            if x!=y: sp+=1; print('  spelling:',x,'/',y)
    else: d+=1; print(f'DIFFERENCE {d}:',' '.join(a[max(0,i-2):i]),'>>',' '.join(a[i:j]) or '(nothing)','/',' '.join(b[k:l]) or '(nothing)')
print(len(a),'and',len(b),'words;',d,'differences of words or letters;',sp,'of case, accent or punctuation only')
