#!/usr/bin/env python3
"""Write the last column of key.tsv: how often each sign stands in a word that is read (reading.tsv), out of its uses."""
import csv
from collections import Counter
from words import W
from decode import R, H, val
import re
use = Counter(s for r in R for s in r if s != ':.'); sup = Counter()
for r, w in zip(R, W):
    s = [x for x in r if val(x)]; i = 0
    for a, b in re.findall(r'((?:\[[^\]]*\]|\([^)]*\)|[a-z]+)(?:\.(?:\[[^\]]*\]|\([^)]*\)|[a-z]+))*)(=[^ ]*)?', w):
        n = len(re.findall(r'\[[^\]]*\]|\([^)]*\)|[a-z]+', a))
        if not b: sup.update(s[i:i+n])
        i += n
K = list(csv.DictReader(open(H/'key.tsv', encoding='utf-8'), delimiter='\t'))
with open(H/'key.tsv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('sign\tvalue\tkind\tuses\tin read words\tgrade\n')
    for k in K:
        n = sup[k['sign']]; g = 'sure' if n >= 3 else 'probable' if n else 'proposed'
        if k['kind'] in ('code word', 'null') and k['sign'] not in ('41', 'A', 'D', '72'): g = 'probable' if use[k['sign']] > 1 else 'proposed'
        f.write(f"{k['sign']}\t{k['value']}\t{k['kind']}\t{use[k['sign']]}\t{n}\t{g}\n")
