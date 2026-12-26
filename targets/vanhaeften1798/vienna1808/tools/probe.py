# Probe and leave-one-letter-out runs for the Vienna key (see PROBE-27.md). Run from tools/.
import sys, random, collections
KEY='../key-stage1.tsv'
rows=[l.rstrip('\n').split('\t') for l in open(KEY) if not l.startswith('#') and l.strip()]
open('/tmp/_unused','w') if False else None
def seedfile(path, keep):
    with open(path,'w') as f:
        for g,t,c,ev in rows:
            if keep(g,c,ev): f.write(f"{g} {t} {1.0 if c=='X' else 0.7}\n")
seedfile('seed-probe.tsv', lambda g,c,ev: True)
sys.argv=['x','seed-probe.tsv']
src=open('align.py').read()
exec(src.split('res={}')[0])
fn=src[src.index('def align(G,W):'):src.index('res={}')]
fn=fn.replace('S[0][0]=0','for _q in range(n+1): S[_q][0]=0').replace('out=[]; i,j=n,m','out=[]; i,j=max(range(n+1),key=lambda q:S[q][m]),m').replace('    if FREE: j=max(range(m+1),key=lambda q:S[n][q])\n','').replace('while i or j:','while j:').replace('def align(','def align2(')
exec(fn)
def ok(t,w,p,k):
    if k==1: return t==w or (len(t)>=2 and t in w)
    if p==0: return w.startswith(t)
    if p==k-1: return w.endswith(t)
    return t in w
def load(path):
    d={}
    for l in open(path):
        g,t,w=l.split(); kind='w'
        if t.startswith('-') and t.endswith('-'): kind='m'
        elif t.endswith('-'): kind='p'
        elif t.startswith('-'): kind='s'
        d[g]=(norm(t.strip('-')),float(w),kind)
    return d
def measure(G,W,sd):
    global seed; seed=sd
    al,sc=align2(G,W)
    direct=lfl=0; sound=[]
    for e in al:
        if e[0] not in('w','ph'): continue
        ws=e[2].split(); w=''.join(ws); k=len(e[1])
        hit=any(g in sd and ok(sd[g][0],w,p,k) for p,g in enumerate(e[1]))
        direct+=len(ws)*hit
        if all(g in sd for g in e[1]):
            sp=''.join(sd[g][0] for g in e[1])
            if sp==w: lfl+=len(ws)
            elif hit: sound.append(e[2]+'<-'+'+'.join(sd[g][0] for g in e[1]))
    return direct,lfl,len(W),sound,al
full=load('seed-probe.tsv')
G27=groups('no27-cipher.txt'); W27=words('no27-decipher.txt')
tok=sum(g in full for g in G27)
d,l,n,snd,al=measure(G27,W27,full)
print(f'No 27: {len(G27)} groups, {n} words. Token reuse {tok}/{len(G27)} = {tok/len(G27):.0%}. Direct {d}/{n} = {d/n:.1%}. Letter for letter {l}/{n} = {l/n:.1%}.')
print('  by sound or part:',', '.join(snd))
ctrl=[]
for k in range(5):
    Gs=G27[:]; random.Random(k).shuffle(Gs); ctrl.append(measure(Gs,W27,full)[0])
print('  control (5 shuffles of No 27 groups), direct:',ctrl,f'mean {sum(ctrl)/5/n:.1%}')
src_size={'13':359,'55':195,'62':739}
for X in ('62','13','55'):
    seedfile('seed-loo.tsv', lambda g,c,ev,X=X: any(e.split(':')[0]!=X for e in ev.split()))
    sd=load('seed-loo.tsv'); G,W=L[X]
    d,l,n,_,_=measure(G,W,sd); di,li,_,_,_=measure(G,W,full)
    srcn=sum(v for k,v in src_size.items() if k!=X)
    print(f'held out No {X}: key from {srcn} groups ({len(sd)} values): direct {d/n:.1%}, letter for letter {l/n:.1%}; same letter with the full key: direct {di/n:.1%}, lfl {li/n:.1%}; token reuse {sum(g in sd for g in G)/len(G):.0%}')
with open('../no27-align-probe.tsv','w') as f:
    f.write('# No 27 aligned with the stage-one key as it stood (probe, see PROBE-27.md). columns: first group index, groups, word(s), K if a key value fits\n')
    for e in al:
        if e[0] in('w','ph'):
            w=e[2].replace(' ',''); k=len(e[1])
            f.write(f"{e[3]}\t{' '.join(e[1])}\t{e[2]}\t{'K' if any(g in full and ok(full[g][0],w,p,k) for p,g in enumerate(e[1])) else ''}\n")
        elif e[0]=='skip': f.write(f"-\t-\t{e[2]}\ts\n")
        else: f.write(f"{e[3]}\t{e[1][0]}\t-\tn\n")
