"""Align the cipher words of each letter with the period slip, first copy. Prints every place where they are not the same."""
import re,random,difflib,unicodedata
import pathlib
T=str(pathlib.Path(__file__).resolve().parents[2])+"/"
def n(s): return re.sub(r'[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ñ','~')) if not unicodedata.combining(c)).replace('~','nn'))
clean=[]
al={}
for d in ('DCXXI.8.791.1','DCXXI.9.858.1'):
    W=[]
    for m in re.finditer(r'^\| (p\S+) \|.*?⟦(.*?)⟧',open(T+f'texts/{d}_reading.md').read(),re.M):
        for x in re.findall(r'\{[^}]*\}|[^\s{}]+',m[2]):
            if x[0]=='(': continue
            h=re.match(r'\{([^/]*)/(.*)\}',x)
            W.append((d,m[1],h[1] if h else x,h[2] if h else None))
    txt=''
    for l in open(T+'period_slips.tsv'):
        if l.startswith(d):
            t=l.rstrip('\n').split('\t')[2]; txt=txt[:-1]+t+' ' if txt.endswith('- ') and not re.search(r' - ?$',txt) else txt+t+' '
    txt=txt.replace('- ','',0).replace('peniten ciaría','penitenciaría')
    txt=re.sub(r'(Comunica|Zaca)-\s*',r'\1',txt); S=[x for x in re.sub(r'\[.*?\]','[?]',txt).split() if x!='-']
    a=[n(w[3] if w[3] and w[3]!='?' else w[2]) for w in W]; b=[n(s) for s in S]
    print('##',d,len(W),'words; slip words',len(S))
    for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,False).get_opcodes():
        if op=='equal':
            for q in range(j-i): al[id(W[i+q])]=S[k+q]
        else: print(op,W[i][1] if i<len(W) else '',[w[2] for w in W[i:j]],'| slip:',S[k:l])
        if op=='replace' and j-i==l-k:
            for q in range(j-i): al[id(W[i+q])]=S[k+q]
    clean+=[w for w in W if w[3] is None]
print(len(clean),'clean')
for w in random.Random(20261230).sample(clean,20): print(w[0],w[1],w[2],'| slip:',al.get(id(w),'NOT ALIGNED'),sep='\t')
print('## counts: key alone | key, or word on the slip')
rows=[l.rstrip('\n').split('\t') for l in open(pathlib.Path(__file__).with_name('decisions.tsv'),encoding='utf-8')][1:]
for d,tot in (('DCXXI.8.791.1',98),('DCXXI.9.858.1',117)):
    c=sum(w[0]==d for w in clean); r=[x for x in rows if x[0]==d]; y=sum(x[8]=='yes' for x in r)
    assert c+len(r)==tot
    print(f'{d}: {c} of {tot} ({c/tot:.3f}) | {c+y} of {tot} ({(c+y)/tot:.3f}), holes: {tot-c-y}; 95% needs {-(-95*tot//100)}')
