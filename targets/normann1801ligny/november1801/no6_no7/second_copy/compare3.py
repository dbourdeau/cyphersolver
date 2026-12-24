"""Word differences between two copies of a clear (capitals, umlauts, i/j/y, line breaks ignored).
usage: python3 compare3.py copy1[+copy1b] copy2"""
import sys,re,unicodedata,difflib
def words(ps):
    t=''
    for p in ps.split('+'):
        for l in open(p,encoding='utf8'):
            if l[0]=='#' or '\t' not in l: continue
            l=unicodedata.normalize('NFD',l.rstrip('\n').split('\t',1)[1]); l=re.sub(r'([mn])\u0304',r'\1\1',l)
            l=re.sub(r'\{ajout: *([^}]*)\}',r'\1',l); l=re.sub(r'\{[^}]*\}','',l).replace('[?]','').rstrip()
            l=re.sub(r'^\s*[=,]','',l)
            t+=(re.sub(r'[-=]+$','',l) if re.search(r'[-=]$',l) else l+' ')
    t=re.sub('[\u0300-\u036f]','',t.lower().replace('ß','ss').replace('=','')).replace('j','i').replace('y','i')
    return re.findall(r'[a-z0-9]+|\[\.\.\.\]',t)
a,b=words(sys.argv[1]),words(sys.argv[2]); n=0
for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
    if op=='equal': continue
    x,y=a[i:j],b[k:l]
    if ''.join(x)==''.join(y): continue
    n+=max(len(x),len(y)); print(f"  {' '.join(a[max(0,i-2):i])} [{' '.join(x)} | {' '.join(y)}] {' '.join(a[j:j+2])}")
print(f'# {sys.argv[2]}: words {len(a)} and {len(b)}, differing {n}')
