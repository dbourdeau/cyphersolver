"""finalize.py: classify rows still '?' after hand judgements: P = reads only if the key restarts at this word (or another phase); N = not read.
Adds the clerk's gloss (98A) as a note. Rows already judged are left alone."""
import sys,glob,os,re
sys.path.insert(0,'code'); from tiers import alts,LEX
from decode import dec_run
for f in sorted(glob.glob('reading/R_*.tsv')):
    id=f[10:-4]; L=open(f).read().rstrip('\n').split('\n'); gl=[]
    src=[p for p in (f'settled/M3_{id}.txt',f'settled/M_{id}.txt',f'settled/S_{id}.txt') if os.path.exists(p)]
    if src:
        for l in open(src[0]):
            if l.startswith('^ glosses: '): gl+=l[11:].rstrip('\n').split(' | ')
    for i in range(1,len(L)):
        c=L[i].split('\t')
        if c[3]!='?': continue
        g=gl[i-1] if i-1<len(gl) else ''
        if id.startswith('S1803'): continue
        simp=lambda x: re.sub(r'[^a-z]','',x.lower().replace('ij','y').replace('j','i'))
        if g and g!='=' and simp(c[4])==simp(g) and len(simp(g))>1:
            c[3]='R' if len(alts(c[1]))==1 else 'B'; c[5]='not in the lexicon; decode equals the clerk\'s word letter for letter'
            L[i]='\t'.join(c[:6]); continue
        ok=[(ph,dec_run([a],ph)[0]) for ph in range(4) for a in alts(c[1]) if dec_run([a],ph)[0] in LEX and len(a)>2]
        if ok: c[3],c[4],c[5]='P',ok[0][1],f'reads {ok[0][1]} only with the key at another position than the run gives; clerk: {g}'
        else: c[3],c[5]='N',f'no listed reading gives a word; clerk: {g}' if g else 'no listed reading gives a word'
        L[i]='\t'.join(c[:6])
    open(f,'w').write('\n'.join(L)+'\n')
