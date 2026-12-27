"""Control: how many cipher words of 4 letters or more can be an English word (the 20,000 commonest in lang/lexicons/en.json.gz)?
The key against 300 keys with the same letters in another order. python control.py"""
import collections, gzip, json, random, re
from pathlib import Path
H = Path(__file__).resolve().parent
lex = json.load(gzip.open(H.parents[1] / 'lang' / 'lexicons' / 'en.json.gz', 'rt', encoding='utf-8'))
by = collections.defaultdict(list)
for w in [w for w, n in sorted(lex.items(), key=lambda x: -x[1]) if re.fullmatch('[a-z]+', w)][:20000]: by[len(w)].append(w)
key = ''.join(l.split('\t')[1] for l in (H / 'key.tsv').read_text(encoding='utf-8').split('\n')[1:] if l)
text = ' '.join(l.split(' ', 1)[1] for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l[0] != '#')
C = [c for c in re.findall('[a-z]+', text.lower()) if len(c) > 3]
def hits(k): return sum(any(all(k[ord(x) - 97] == y for x, y in zip(w, c)) for w in by[len(c)]) for c in C)
r = random.Random(1); v = []
for _ in range(300):
    k = list(key); r.shuffle(k); v.append(hits(k))
print(f'{hits(key)} of {len(C)} words fit an English word; shuffled keys: mean {sum(v) / 300:.1f}, best {max(v)}')
