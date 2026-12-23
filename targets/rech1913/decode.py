"""decode.py key.tsv card.txt [wordlist]"""
import sys,re,random
K=dict(l.rstrip('\n').split('\t')[:2] for l in open(sys.argv[1],encoding='utf8') if not l.startswith('# ') and not l.startswith('sign\t'))
T=[l.rstrip('\n') for l in open(sys.argv[2],encoding='utf8') if not l.startswith('# ')]
U={'a':'ä','o':'ö','u':'ü'}
def word(w,k):
    if w[0] in '[{(' : return w
    o='';u=0
    for c in w:
        if c==':': u=1; continue
        p=k.get(c,c if c in '=' else '?'); o+=U.get(p,p) if u else p; u=0
    return o
def line(l,k): return ' '.join(word(w,k) for w in re.findall(r'\[[^\]]*\]|\S+',l))
if len(sys.argv)<4: print('\n'.join(line(l,K) for l in T)); sys.exit()
W={l.split()[0].lower() for l in open(sys.argv[3],encoding='utf8')}
W|={w.replace('ß','ss') for w in W}
def toks(k): return [w for w in re.findall(r'[a-zäöü?]+',re.sub(r'\[[^\]]*\]|\(struck\)','','\n'.join(line(l,k) for l in T)).replace('=\n','')) if len(w)>=3]
def sc(k): t=toks(k); return sum(w in W for w in t)/len(t),len(t)
print('signs',sum(len(w.replace(':','').replace('=','')) for l in T for w in re.sub(r'\[[^\]]*\]|\(struck\)','',l).split()))
print('key',sc(K),'not in list:',[w for w in toks(K) if w not in W])
r=random.Random(20261222);L=list(K);b=[]
for _ in range(2000):
    v=[K[c] for c in L]; r.shuffle(v); b.append(sc(dict(zip(L,v)))[0])
b.sort(); print('controls: max %.3f median %.3f'%(b[-1],b[1000]))
