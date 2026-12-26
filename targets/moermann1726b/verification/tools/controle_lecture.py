# compare les lettres des mots en gras de chaque lecture avec la suite du decodage (texte, puis marges a leur place : ordre libre par ligne)
import re,difflib,unicodedata,sys
def n(s):
    s=s.lower().replace('ß','ss').replace('ä','a').replace('ö','o').replace('ü','u'); s=''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and c.isascii())
    return s.replace('j','i').replace('y','i').replace('v','u').replace('ck','c')
SYN={'JKM':'ikm','eur churf. drtl':'eur churf. drl.','gar/ganz':'gar','absonderlich':'absonderlich'}
for f in sys.argv[1:]:
    D=[]
    for l in open(f'decode/{f}.txt',encoding='utf-8'):
        m=re.match(r'^(\w+\.\w+): (.*)$',l)
        if not m: continue
        s=re.sub(r'"[^"]*"',' ',m[2]); D+=[(m[1],n(SYN.get(t.replace('_',' '),t))) for t in re.findall(r'\{[^}]*\}|\S+',s) for t in [t.strip('{}')]]
    a=[c for _,t in D for c in t]; w=[k for k,t in D for c in t]
    b=[c for g in re.findall(r'\*\*([^*]+)\*\*',open(f'lecture/{f}.md',encoding='utf-8').read().split('\n',4)[4]) for c in n(g)]
    for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,False).get_opcodes():
        if op!='equal': print(f,w[min(i,len(w)-1)],op,''.join(a[max(0,i-6):i]),'['+''.join(a[i:j])+' -> '+''.join(b[k:l])+']')
