"""key.tsv = the frozen key plus the values settled after the held-out test, with counts over all 46 runs."""
from collections import Counter
from common import HERE, load_key, parts
new = {'19': ('p', 'image 51: upbryta (gloss opbryta) and på nytt'), '88': ('z', 'image 51: ragoczi, bartzai'),
       'XC': ('y', 'image 51: widhlyftigare, beskylla'),
       '52': ('y', 'image 51: nytt, bryta; image 52: ypna. The frozen value ö came from the one training place, where the gloss spells öpna'),
       'a': ('a', 'three places: alliest, ahr, war; the frozen value e followed the gloss spelling elliest'),
       '3': ('w', 'frozen as u, because the fit does not tell u, v and w apart; w in the gloss'),
       'DS': ('w', 'frozen as u, for the same reason; w in the gloss'),
       '32': ('?', 'open: once, 52L03 öst[32]rikisk, where the word wants e; probably a slip for 37. The frozen value r is wrong')}
f = load_key('key_frozen.tsv'); n = Counter(x for v in parts().values() for x in v)
order = lambda x: (not x.isdigit(), int(x) if x.isdigit() else 0, x)
rows = ['sign\tvalue\tseen\tsource']
for x in sorted(n, key=order):
    v, why = new.get(x, (f.get(x, '?'), 'frozen key (images 50 and 52)'))
    rows.append(f'{x}\t{v}\t{n[x]}\t{why}')
(HERE / 'key.tsv').write_bytes(('\n'.join(rows) + '\n').encode('utf-8'))
print(len(n), 'signs,', sum(n.values()), 'places')
