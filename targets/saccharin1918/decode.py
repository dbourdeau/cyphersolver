"""Apply the board's key; usage: decode.py transcription.txt key.tsv [wordlist]"""
import sys,re,random
def load(p):
    return dict(l.rstrip('\n').split('\t')[:2] for l in open(p,encoding='utf8') if l[0]!='#' and not l.startswith('cipher'))
def dec(s,k): return ''.join((k.get(c.lower(),c.lower()).upper() if c.isupper() else k.get(c,c)) for c in s)
T=[l.rstrip('\n') for l in open(sys.argv[1],encoding='utf8') if l[0]!='#'];K=load(sys.argv[2])
def out(l,k): return ' '.join(w if w=='(struck)' else dec(w,k) for w in l.split(' '))
if len(sys.argv)<4: print('\n'.join(out(l,K) for l in T)); sys.exit()
W={l.split()[0].lower() for l in open(sys.argv[3],encoding='utf8')}
def toks(k):
    t='\n'.join(out(l,k) for l in T[2:])          # salutation and line 1 excluded (protocol)
    t=t.replace('(struck)','').replace('[','').replace(']','').replace('=\n','').replace('- ','')
    return [w for w in re.findall(r'[a-zäöüß]+',t.lower()) if len(w)>=3]
def sc(k): t=toks(k); return sum(w in W for w in t)/len(t),len(t)
print('key',sc(K)); print('not in list:',[w for w in toks(K) if w not in W])
r=random.Random(20261222);L=list(K);best=[]
for _ in range(2000):
    v=[K[c] for c in L]; r.shuffle(v); best.append(sc(dict(zip(L,v)))[0])
best.sort(); print('controls: max %.3f median %.3f'%(best[-1],best[1000]),'identity %.3f'%sc({})[0])
