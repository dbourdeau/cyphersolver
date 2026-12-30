"""Apply key.tsv to tokens.tsv, compare with words.tsv run by run, and count the firm words. python check.py"""
from pathlib import Path
H=Path(__file__).resolve().parent
rows=lambda n:[l.split('\t') for l in (H/n).read_text(encoding='utf-8').splitlines()[1:]]
K={r[0]:r[2] if r[1] in('letter','place') else '' for r in rows('key.tsv')}; K['[STRUCK]']='[STRUCK]'
runs={};words={};count={}
for r in rows('tokens.tsv'): runs[r[1],r[2]]=runs.get((r[1],r[2]),'')+''.join(K[t] for t in r[5].split())
for c,a,x,f in rows('words.tsv'):
    words[c,a]=words.get((c,a),'')+x.strip('{}'); n=count.setdefault(c,[0,0]); n[0]+=int(f); n[1]+=1
bad=[k for k in runs if runs[k]!=words[k]]
print('runs that differ from the key output:',bad or 'none')
for c,(f,n) in count.items(): print(c,f,'of',n,f'{100*f/n:.1f}%')
