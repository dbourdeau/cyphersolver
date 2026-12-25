"""Rebuild the mechanical decode of the Van Beuningen 1653 passages from key.tsv and transcription.txt.

    python decode.py            # prints each passage's words, and the tier counts of the 2 Dec passage

Standard library only. Word codes (113, 127, 134, 144, 157, 170) give a whole word; letter groups give a letter.
"""
import os, collections
H = os.path.dirname(os.path.abspath(__file__))
key = {}
for ln in open(os.path.join(H, 'key.tsv'), encoding='utf-8').read().splitlines()[1:]:
    g, v, tier, _ = ln.split('\t')
    key[int(g)] = (v, tier)
counts = collections.Counter()
for ln in open(os.path.join(H, 'transcription.txt'), encoding='utf-8').read().splitlines():
    if ln.startswith('#') or not ln.strip():
        continue
    name, groups = ln.split('\t')
    words = []
    for w in groups.replace('...', ' ').split(':'):
        w = ' '.join(x for x in w.split() if not x.startswith('{') and not x.endswith('}')).strip()
        if not w:
            continue
        out = ''
        for g in w.replace(' ', ',').split(','):
            if not g.isdigit():
                if '?' in g:  # a figure under a blot: left unread
                    out += '?'
                continue
            v, tier = key.get(int(g), ('?', 'none'))
            out += v if len(v) <= 2 else ' ' + v + ' '
            if name.startswith('2dec'):
                counts[tier] += 1
        words.append(out.strip())
    print(name, ' | '.join(words))
print('2 Dec passage, groups by tier:', dict(counts), 'total', sum(counts.values()))
