"""Second question: do the glossed words of 1899 that are NOT in the frozen key fall where the book's order puts them?
python3 order.py KEY WORDS
The book runs through the iroha as its code words run through the alphabet. A new word is right if the first kana of its
gloss (7th column of WORDS, written by the copyist who has not seen the key) lies, in iroha order, between the first kana
of the nearest key entries (classes G, A; numbers '#' set aside) before and after it, both ends included."""
import bisect, random, sys, unicodedata
I = 'イロハニホヘトチリヌルヲワカヨタレソツネナラムウヰノオクヤマケフコエテアサキユメミシヱヒモセス'
ALT = {'オ': 'オヲ', 'ヲ': 'オヲ', 'イ': 'イヰ', 'ヰ': 'イヰ', 'エ': 'エヱ', 'ヱ': 'エヱ'}
def bare(k): return unicodedata.normalize('NFD', k)[:1]
K = [l.split('\t') for l in open(sys.argv[1], encoding='utf-8').read().splitlines()[1:]]
known = {x[0] for x in K}
B = sorted((x[0], I.find(x[3])) for x in K if x[2] in ('G', 'A') and x[3] in I)
new = {}
for l in open(sys.argv[2], encoding='utf-8').read().splitlines()[1:]:
    t, r, w, suf, g, fl, kana = (l.split('\t') + [''] * 7)[:7]
    w = w.split('>')[-1].strip().lower()
    if g and fl == '' and kana and w not in known: new.setdefault(w, bare(kana.strip()))
SKIP = {'equissimo', 'proscrever', 'alcovitar', 'acarreto'}   # published by Tomokiyo, seen before this rule
new = {w: k for w, k in new.items() if w not in SKIP}
def ok(w, k):
    i = bisect.bisect(B, (w, -1)); lo = B[i - 1][1] if i else 0; hi = B[i][1] if i < len(B) else len(I) - 1
    return any(min(lo, hi) <= I.find(c) <= max(lo, hi) for c in ALT.get(k, k) if c in I)
W = sorted(new); hit = [w for w in W if ok(w, new[w])]
print(f'new glossed words {len(W)}; in the expected interval {len(hit)}')
rnd = random.Random(18990101); v = [new[w] for w in W]; c = []
for _ in range(200):
    rnd.shuffle(v); c.append(sum(ok(w, k) for w, k in zip(W, v)))
if W: print(f'200 shuffles of the glosses: best {max(c)}, mean {sum(c)/200:.1f}')
for w in W: print('  ', w, new[w], 'in' if w in hit else 'OUT')
