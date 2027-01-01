"""Counts words.tsv: a word is sure when class (b) is sure, but V.m. (sign 1x) is a hole; the row "nobles y" holds two words. Usage: python count.py"""
from pathlib import Path
r=[l.split('\t') for l in (Path(__file__).resolve().parent/'words.tsv').read_text(encoding='utf-8').splitlines()[1:]]
n=sum(len(x[1].split()) for x in r);s=sum(len(x[1].split()) for x in r if x[3]=='sure' and not x[0].startswith('1x'))
print(f'{s} of {n} cipher words ({s/n:.1%}), {n-s} holes')
