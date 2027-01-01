"""Counts words_81.tsv and words_82.tsv: a word is sure when the last column says segura (key, letter rule and published code words). Usage: python count.py"""
from pathlib import Path
H=Path(__file__).resolve().parent;A=B=0
for n in ('81','82'):
    r=[l.split('\t') for l in (H/f'words_{n}.tsv').read_text(encoding='utf-8').splitlines()[1:]]
    s=sum(x[5]=='segura' for x in r);A+=s;B+=len(r);print(f'1418,{n}: {s} of {len(r)} cipher words ({s/len(r):.1%}); holes: '+' '.join(x[1] for x in r if x[5]!='segura'))
print(f'both: {A} of {B} ({A/B:.1%})')
