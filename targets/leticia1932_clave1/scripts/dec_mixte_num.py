#!/usr/bin/env python3
"""dec_mixte_num.py CLE.tsv TRANSCRIPTION : texte mêlé (mots clairs + nombres séparés par virgules) -> nombres remplacés par <clair>."""
import sys, re
k = {}
for l in open(sys.argv[1], encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    n, v = l.rstrip('\n').split('\t')[:2]; k[int(n)] = v.strip()
txt = ' '.join(l.rstrip('\n') for l in open(sys.argv[2], encoding='utf-8') if not l.startswith('#'))
def rep(m):
    nums = [int(x) for x in re.findall(r'\d+', m.group(0))]
    return ' <' + ''.join(k.get(n, '‹%d›' % n) if len(k.get(n, 'x')) == 1 or n < 100 else ' ' + k[n] + ' ' for n in nums) + '> '
print(re.sub(r'\d+(?:\s*,\s*\d+)*', rep, txt))
