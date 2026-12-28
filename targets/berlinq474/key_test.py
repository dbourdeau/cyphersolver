"""Berlin, Ms. or. quart. 474, f. 1r: does one table of signs fit the scribe's own plain text?

Reads signs.txt (cipher words, right to left) and clear.txt (the plain words beside them), sets them sign for letter,
counts conflicts, and repeats the count with the letters shuffled. Output: key_test.txt.
"""
import random, collections, os
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: [l.split() for l in open(os.path.join(H, f), encoding='utf8') if l.strip() and not l.startswith('#')]
signs = [w[1:] for w in rd('signs.txt')]
clear = [w[1] for w in rd('clear.txt')]
assert len(signs) == len(clear)
for s, c in zip(signs, clear):
    assert len(s) == len(c), (s, c)
S = [x for w in signs for x in w]
L = list(''.join(clear))
def agree(S, L):
    d = collections.defaultdict(collections.Counter)
    for a, b in zip(S, L): d[a][b] += 1
    return sum(c.most_common(1)[0][1] for c in d.values())
random.seed(474)
n = 100000; r = []
for _ in range(n):
    random.shuffle(L2 := L[:]); r.append(agree(S, L2))
print(f'{len(S)} signs of {len(set(S))} kinds, {len(set(L))} letters, {len(signs)} words')
print(f'each sign at its commonest value: {agree(S, L)} of {len(S)} agree')
print(f'letters shuffled {n} times: mean {sum(r)/n:.1f}, highest {max(r)}')
