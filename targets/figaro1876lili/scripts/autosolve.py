"""Independent test: the solver gets only a corpus of French spelled by ear, not the hand-made key."""
import subprocess,random,pathlib,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(pathlib.Path(__file__).parent)); from phon import S
H=pathlib.Path(__file__).resolve().parent.parent
T=dict(l.rstrip('\n').split('\t') for l in open(H/'cipher.tsv',encoding='utf8'))
M=[T[d].lower().replace('.','') for d in('1876-10-15','1876-11-04','1876-12-02')]
K={l.split('\t')[0]:l.split('\t')[1].split('/')[0] for l in open(H/'key.tsv',encoding='utf8')}
(H/'c_all.txt').write_text('\n'.join(M))
random.seed(1); x=[c for m in M for c in m if c!=' ']; random.shuffle(x); it=iter(x)
(H/'c_shuf.txt').write_text('\n'.join(''.join(c if c==' ' else next(it) for c in m) for m in M))
J=[(c,f,s) for f in('c_all.txt','c_shuf.txt') for c in('phon.ns','phon.sp') for s in(1,2)]
def run(j):
    c,f,s=j; return j,subprocess.run([str(H/'scripts/sub.exe'),str(H/'corpus'/c),str(H/f),'25',str(s),'8','0'],capture_output=True,text=True,encoding='latin1').stdout
with ThreadPoolExecutor(4) as p:
    for (c,f,s),o in p.map(run,J):
        k=dict(q.split('=') for q in o.split('key ')[1].split()); g={a:S[ord(b)-97] for a,b in k.items()}
        ok=[a for a in g if g[a]==K[a]]; n=sum(m.count(a) for m in M for a in ok); tot=sum(len(m.replace(' ','')) for m in M)
        print(c,f,'seed',s,o.split('|')[0].split('runs')[1],f'same as hand key: {len(ok)} of {len(g)} signs, {n} of {tot} characters; differs:',{a:g[a]+' (hand '+K[a]+')' for a in g if a not in ok} if len(ok)>12 else '-')
