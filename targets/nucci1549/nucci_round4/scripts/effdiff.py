"""Disagreements between A and B after the tokeniser's own cleaning (first reading of [x/y] kept, dashes and low dots dropped). Claude Opus 5.5."""
import re,sys,difflib
def clean(s):
    s=re.sub(r'\{[^}]*\}','',s); s=re.sub(r'\[([0-9?])/[^\]]*\]',r'\1',s); s=re.sub(r'\[corr:[^>]*>([^\]]*)\]',r'\1',s)
    s=re.sub(r'\[del:[^\]]*\]','',s); s=re.sub(r'\[\?(\d+)\]',lambda m:'?'*int(m.group(1)),s); s=re.sub(r'\[[^\]]*\]','?',s); return re.sub('[^0-9?^]','',s)
def rd(p): return {m.group(1):clean(m.group(2)) for l in open(p) for m in [re.match(r'^([LV]\d+):(.*)',l)] if m}
pg=sys.argv[1]; A=rd(f'transcripts/A_{pg}.txt'); B=rd(f'transcripts/B_{pg}.txt'); n=0
for k in A:
    a,b=A[k],B.get(k,'')
    for op,a0,a1,b0,b1 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if op=='equal': continue
        n+=1; print(f'{pg} {k} #{n}: ...{a[max(0,a0-8):a0]} [A:{a[a0:a1] or "-"} | B:{b[b0:b1] or "-"}] {a[a1:a1+8]}...  A pos {a0}/{len(a)}')
print(f'# {n} effective disagreements',file=sys.stderr)
