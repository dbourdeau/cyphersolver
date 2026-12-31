# Is the key a1 e2 i3 o4 u5 l6 m7 n8 r9 special?  Try every assignment of the nine
# letters a e i o u l m n r to the digits 1-9 (9! = 362880) and count the tokens that
# become words of a French word list.  The plain letters of the notice stay as they are.
# Run from the folder:  python scripts/check.py
# Word list: scripts/words_fr.txt.gz, every word seen at least 3 times in a corpus of
# French books (Flaubert, Dumas and others, Project Gutenberg), accents removed.
import re, itertools, collections, gzip
D = set(gzip.open('scripts/words_fr.txt.gz', 'rt', encoding='utf-8').read().split())
body = open('cipher.txt', encoding='utf-8').read().split('—', 1)[1]
toks = [t.lower() for t in re.findall(r'[A-Za-z0-9]+', body)]
letters = 'aeiolmnru'
dig = '123456789'
coded = [t for t in toks if any(c.isdigit() for c in t)]
hist = collections.Counter(); best = []
true = dict(zip('123456789', 'aeioulmnr'))
for perm in itertools.permutations(letters):
    k = dict(zip(dig, perm))
    n = sum(1 for t in coded if ''.join(k.get(c, c) for c in t) in D)
    hist[n] += 1
    if k == true: tn = n
print('tokens with figures:', len(coded))
print('true key: %d tokens are words' % tn)
k3 = dict(true); 
alt = sum(1 for t in coded if any(''.join(('s' if (c == '3' and m >> i & 1) else k3.get(c, c)) for i, c in enumerate(t)) in D for m in range(1 << len(t))))
print('true key, 3 = i or s: %d tokens are words' % alt)
for n in sorted(hist, reverse=True)[:6]: print(' %2d words: %d keys' % (n, hist[n]))
