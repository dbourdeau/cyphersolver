import re,glob,unicodedata,sys,collections
sys.stdout.reconfigure(encoding='utf8')
G='C:/Users/dbour/AppData/Local/Temp/claude/s/525473020022/scratchpad/'
def nm(t): return ''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c))
W=collections.Counter()
for f in glob.glob(G+'w6_grk/tx/*.xml')+['C:/Users/dbour/cypher/lang/corpora/el-gutenberg-demotic.txt']+glob.glob('dl*/*.txt')+glob.glob('dl2_*.txt'):
    t=open(f,encoding='utf8',errors='replace').read(); t=nm(re.sub(r'<[^>]+>',' ',t)).replace('ς','σ')
    W.update(set(re.findall('[α-ω]{4,}',t)) if 'dl' in f[:4] else re.findall('[α-ω]{4,}',t))
print(len(W))
N=dict(zip('αβγδεϛζηθικλμνξοπϙϟρστυφχψωϡ','θηζϛεδγβαϙποξνμλκιιϡωψχφυτσρ'))
A24='αβγδεζηθικλμνξοπρστυφχψω'
def var(w): # readings of a printed token: final/inner sigma-like letters may be stigma or koppa
    out={w.replace('ς','σ')}
    if 'ς' in w: out|={w.replace('ς','ϛ'),w.replace('ς','ϟ')}
    return out
S={'num':lambda w:''.join(N.get(c,'?') for c in w)}
for k in(1,-1,2,-2): S['shift%+d'%k]=lambda w,k=k:''.join(A24[(A24.index(c)+k)%24] if c in A24 else '?' for c in w)
S['rev']=lambda w:w[::-1]; S['atb']=lambda w:''.join(A24[23-A24.index(c)] if c in A24 else '?' for c in w)
hits=collections.defaultdict(list)
for f in glob.glob('dl*/*.txt')+glob.glob('dl2_*.txt'):
    t=open(f,encoding='utf8',errors='replace').read(); 
    for m in re.finditer(r'[\u0370-\u03ff\u1f00-\u1fff]{5,}',t):
        w=nm(m.group()); 
        if W[w.replace('ς','σ')]>1: continue
        for v in var(w):
            for s,fn in S.items():
                d=fn(v)
                if '?' in d: continue
                c=W[d.replace('ϡ','ρ')] 
                if c>=3: hits[s].append((f,m.start(),m.group(),d,c,re.sub(r'\s+',' ',t[max(0,m.start()-110):m.end()+130])))
for s in S: print(s,len(hits[s]))
for s in S:
    if s in('num','rev','atb','shift+1','shift-1') :
        for h in hits[s][:120 if s=='num' else 25]: print('##',s,h[0][-34:],h[2],'=',h[3],h[4],'|',h[5])
