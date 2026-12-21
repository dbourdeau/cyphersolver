"""Agreement of reader C's strips with the settled transcriptions (whole lines read, target places left out)."""
import difflib,re
from pathlib import Path
R=Path(__file__).resolve().parent.parent; T=R.parent/'flemming_kirchmann_finish2_2026-12-20/wtk/targets/kirchmann1717/transcriptions'
def tr(p,s): return ' '.join(l.rstrip('\n').split('\t')[-1] if 0 else l.split('\t')[3] if len(l.split('\t'))>3 else '' for l in open(T/f'{p}_{s}.tsv') if not l.startswith('run_no')).split()
src={'S1':tr('0068R','c'),'S4':tr('0068R','c'),'S6':tr('0068R','c'),'S2':tr('0056R','final'),'S8':tr('0056R','final'),'S3':tr('0058L','final'),'S7':tr('0058L','final'),'S5':tr('0053L','final')}
tgt={('S1','229'),('S2','228'),('S2','160'),('S3','{36|363|368}'),('S4','259'),('S5','228'),('S6','229'),('S7','x260'),('S8','228')}
eq=n=0
for l in open(R/'numcheck/READ_C.tsv'):
    s,ln,x=l.rstrip('\n').split('\t')
    if s=='strip': continue
    t=[w for w in re.sub(r'\([^)]*\)','',x).replace('W','').split(' . ')]; t=[w.strip(' .') for w in x.replace('W','').split('.')]; t=[w for w in t if re.fullmatch(r'x?\d+|\{[^}]*\}|\?',w)]
    if len(t)<3: continue
    S=src[s]; best=max(range(len(S)),key=lambda i:difflib.SequenceMatcher(a=S[i:i+len(t)],b=t,autojunk=False).ratio()); W=S[best:best+len(t)]
    opt=lambda a:set(a.strip('{}').split('|'))
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(a=W,b=t,autojunk=False).get_opcodes():
        if op=='equal': eq+=i2-i1; n+=i2-i1; continue
        for a,b in zip(W[i1:i2],t[j1:j2]):
            if (s,a) in tgt: print('TARGET',s,ln,a,'->',b); continue
            n+=1; ok=len(opt(a)&opt(b))>0; eq+=ok
            if not ok: print('diff',s,ln,a,b)
print(eq,'of',n,round(eq/n,4))
