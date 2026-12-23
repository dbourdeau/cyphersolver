"""Letters and codes of the letter by key.tsv. python3 decrypt.py > decryption.txt ; counts go to stderr.
'x starts an index; [n] open code; <w> code from key v3 or a period gloss; <?w> code proposed from context."""
import os
import re
import sys
from collections import Counter
H = os.path.dirname(os.path.abspath(__file__))
AL = 'abcdefghiklmnopqrstuwxyz'
START = {'A': 5, 'B': 4, 'C': 3}
INDEX = {1: 'A', 2: 'A', 3: 'A', 35: 'B', 36: 'B', 37: 'B', 38: 'B', 30: 'C', 31: 'C', 32: 'C', 39: 'C'}
SPECIAL = {('A', 4): 'ø', ('B', 34): 'ø', ('C', 33): 'ø', ('C', 34): 'a'}
code = {}
for l in open(H + '/key.tsv', encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if f[0] == 'code':
        code[int(f[1])] = (f[2], f[3])
row, count, letters = 'A', Counter(), 0
for l in open(H + '/transcription.txt', encoding='utf-8'):
    label, text = l.strip().split(None, 1)
    out = ''
    for t in re.findall(r'\{[^}]*\}|\d+(?:\|\d+)*', text):
        if t[0] == '{':
            out += ' ' + t + ' '
            continue
        n = int(t.split('|')[0])
        if n >= 100:
            w, src = code.get(n, (None, 'open'))
            count[src] += 1
            out += ' [%d] ' % n if w is None else ' <%s%s> ' % ('?' if src == 'context' else '', w)
        elif n in INDEX:
            row = INDEX[n]
            out += " '"
        else:
            letters += 1
            out += SPECIAL.get((row, n)) or (AL[n - START[row]] if 0 <= n - START[row] < 24 else '?')
    print(label, re.sub(' +', ' ', out).strip())
print('letters', letters, 'codes', dict(count), sum(count.values()), file=sys.stderr)
