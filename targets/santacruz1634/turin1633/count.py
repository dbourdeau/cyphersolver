"""Counts words.tsv (59 words; some rows hold more than one): by the published key, and with the seven sign matches. Usage: python count.py"""
from pathlib import Path
r=[l.split('\t') for l in (Path(__file__).resolve().parent/'words.tsv').read_text(encoding='utf-8').splitlines()[1:]]
n=sum(len(x[1].split()) for x in r);f=lambda c:sum(len(x[1].split()) for x in r if x[c]=='segura')
print(f'{n} cipher words; key alone {f(4)} ({f(4)/n:.1%}); with the sign matches {f(6)} ({f(6)/n:.1%}); with the decipherment of the time {n}')
