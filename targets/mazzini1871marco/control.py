"""Control for the crib: groups 1-7 were read against an address found in clear in another letter. If the match were
chance, numbers that occur twice would not get the same letter twice. Count the repeats that agree, then do the same with
200,000 sets of random Italian words of the same lengths (lexicon of targets/medici1460_2353/verification). Seed 1871."""
import random, re, unicodedata
from pathlib import Path
HERE = Path(__file__).resolve().parent
norm = lambda x: ''.join(c for c in unicodedata.normalize('NFD', x.lower()) if 'a' <= c <= 'z')
groups = [re.findall(r'\d+', l.split(' ', 2)[2]) for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
ADDRESS = 'gius pozzi farmacia ponte porta venezia milan'.split()
NOTE = 'gius possi farmacia ponte porta venezia milan'.split()   # with the double s that Mazzini's note explains
lex = {}
for w in sorted({norm(l.split()[0]) for l in (HERE.parent / 'medici1460_2353/verification/lexicon_it.txt').read_text(encoding='utf-8').splitlines() if l.strip() and l[0] != '#'}):
    lex.setdefault(len(w), []).append(w)
def agree(words):
    key, rep, ok = {}, 0, 0
    for g, w in zip(groups, words):
        for n, c in zip(g, w):
            if n in key: rep += 1; ok += key[n] == c
            else: key[n] = c
    return ok, rep, key
ok, rep, key = agree(NOTE)
print(f'address with possi: {ok} of {rep} repeats agree; with pozzi: {agree(ADDRESS)[0]}')
rng = random.Random(1871)
null = [agree([rng.choice(lex[len(g)]) for g in groups[:7]])[0] for _ in range(200000)]
print(f'200,000 random word sets: mean {sum(null)/len(null):.2f}, max {max(null)}, as good as the address: {sum(x >= ok for x in null)}')
for g, w in zip(groups[7:], ('sic', 'fatti')):
    print(w, '-> letters already fixed by the address:', ''.join(c if key.get(n) == c else '.' for n, c in zip(g, w)), '| contradicted:', sum(n in key and key[n] != c for n, c in zip(g, w)))
