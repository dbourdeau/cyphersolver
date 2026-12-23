"""decode.py transcription key.tsv [wordlist]: apply the key; with a word list, score it against 2,000 shuffled keys."""
import sys,re,random
U={'a':'ä','o':'ö','u':'ü'}
K={};SRC={}
for l in open(sys.argv[2],encoding='utf8'):
    if l[0]=='#' or l.startswith('sign\t'): continue
    a,b,c=l.rstrip('\n').split('\t')[:3]; K[a]=b; SRC[a]=c
T=[l.rstrip('\n') for l in open(sys.argv[1],encoding='utf8') if not l.startswith('# ')]
def word(w,k):
    if w in(',','(',')','(struck)') or w[0]=='{' or w[0]=='[': return w.strip('{}')
    tail='(struck)' if w.endswith('(struck)') and w!='(struck)' else ''
    w=w[:len(w)-len(tail)] if tail else w
    o=''
    for c in w:
        o = o[:-1]+U.get(o[-1:],o[-1:]+'"') if c=='"' else o+k[c]
    return o+tail
def line(l,k): return ' '.join(word(w,k) for w in re.findall(r'\{[^}]*\}|\[[^\]]*\]|\S+',l))
if len(sys.argv)<4: print('\n'.join(line(l,K) for l in T)); sys.exit()
W={l.split()[0].lower() for l in open(sys.argv[3],encoding='utf8')}
norm=lambda w:w.replace('ß','ss')
W|={norm(w) for w in W}
def toks(k): return [w for l in T for w in re.findall(r'[a-zäöü"]+',re.sub(r'\[[^\]]*\]|\{[^}]*\}|\(struck\)','',line(l,k)) if not 0 else '') if len(w)>=3]
def sc(k): t=toks(k); return sum(w in W for w in t)/len(t),len(t)
print('signs',sum(len(w.replace('(struck)','').replace('"','')) for l in T for w in re.sub(r'\{[^}]*\}|\[[^\]]*\]','',l).split() if w not in(',','(',')')))
print('key',sc(K)); print('not in list:',[w for w in toks(K) if w not in W])
r=random.Random(20261222);L=list(K);b=[]
for _ in range(2000):
    v=[K[c] for c in L]; r.shuffle(v); b.append(sc(dict(zip(L,v)))[0])
b.sort(); print('controls: max %.3f median %.3f'%(b[-1],b[1000]))
nb=dict(K); nb['L']='?'; print('board key alone (t unknown): words >=3 letters in list %.3f'%sc(nb)[0])
