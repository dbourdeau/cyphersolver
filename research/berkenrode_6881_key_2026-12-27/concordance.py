"""Concordance test: do the values of key.tsv (PR #4457, ajbeling) hold in other letters of Berkenrode?

usage: concordance.py key.tsv cipher.txt clear.txt [name]

RULE (written and hashed before any group of NA 1.01.02 inv. 6881 was set against key.tsv)
- Tested groups: every group of the letter that has a value in key.tsv, taken in order. No group is left
  out after the fact. Unmarked 1-240 (letter section) have no value in key.tsv and are not tested.
  Doubtful shapes (?) are left out of the test.
- The value of each tested group is looked for in the clear copy of the time by the best monotone
  alignment (dynamic programming, maximum number of matched groups; one group matches at most one
  place; the words between are free, but a match may not lie further than WINDOW words from the place
  proportional to the group's rank in the letter).
- A value matches a clear word if, after normalising the spelling, the two are equal, or, for values of
  five letters or more, the first four letters are the same (inflected forms). Values with variants a/b
  match on any of them; words in ( ) are optional.
- Control: 1,000 keys in which the values of the tested groups' key entries are dealt out at random among
  the entries of key.tsv, scored in the same way (seed 2712).
- PASS for a letter: agreement >= 0.75 AND >= best control + 0.25 AND at least 30 tested groups.
- PASS for the volume: every letter with at least 30 tested groups passes, or, if one fails, the failure
  is reported and no value is taken from it.
"""
import re, sys, random, unicodedata
WINDOW = 25
SEED = 2712
N = 1000

def norm(w):
    w = unicodedata.normalize('NFKD', w.lower())
    w = ''.join(c for c in w if c.isalpha())
    w = w.replace('ij', 'y').replace('ae', 'a').replace('ck', 'k').replace('gh', 'g').replace('ue', 'u')
    w = w.replace('c', 'k').replace('z', 's').replace('v', 'f')
    w = re.sub(r'(.)\1+', r'\1', w)
    return re.sub(r'dt$|t$', 'd', w)

def variants(v):
    out = []
    for a in v.split('/'):
        for b in {re.sub(r'\([^)]*\)', '', a), a.replace('(', '').replace(')', '')}:
            t = tuple(x for x in (norm(p) for p in b.replace('-', ' ').split()) if x)
            if t:
                out.append(t)
    return out

def eq(a, b):
    return a == b or (len(a) >= 4 and a[:4] == b[:4])

def load_key(p):
    k = {}
    for l in open(p, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if l.startswith('#') or f[0] == 'group' or len(f) < 2:
            continue
        k[f[0]] = f[1]
    return k

def load_cipher(p):
    return [g for l in open(p, encoding='utf-8') if not l.startswith('#') for g in l.split()]

def load_clear(p):
    t = ' '.join(l for l in open(p, encoding='utf-8') if not l.startswith('#'))
    return [w for w in (norm(x) for x in re.split(r"[\s\-']+", t)) if w]

def score(tested, total, vals, words):
    n = len(words)
    prev = [0] * (n + 1)
    for r, g in tested:
        c = r / total * n
        lo, hi = max(0, int(c - WINDOW)), min(n, int(c + WINDOW) + 1)
        cur = prev[:]
        for j in range(lo, hi):
            for t in vals[g]:
                if j + len(t) <= n and all(eq(a, b) for a, b in zip(t, words[j:j + len(t)])):
                    if prev[j] + 1 > cur[j + len(t)]:
                        cur[j + len(t)] = prev[j] + 1
        for j in range(1, n + 1):
            if cur[j - 1] > cur[j]:
                cur[j] = cur[j - 1]
        prev = cur
    return prev[n]

def main():
    key = load_key(sys.argv[1]); ci = load_cipher(sys.argv[2]); words = load_clear(sys.argv[3])
    name = sys.argv[4] if len(sys.argv) > 4 else sys.argv[2]
    tested = [(i, g.rstrip('-')) for i, g in enumerate(ci) if '?' not in g and g.rstrip('-') in key]
    real = score(tested, len(ci), {g: variants(v) for g, v in key.items()}, words)
    rng = random.Random(SEED); ks = list(key); best = 0; tot = 0
    for _ in range(N):
        vs = [key[k] for k in ks]; rng.shuffle(vs)
        sh = dict(zip(ks, vs))
        s = score(tested, len(ci), {g: variants(sh[g]) for _, g in tested}, words)
        best = max(best, s); tot += s
    n = len(tested)
    a, b = real / max(n, 1), best / max(n, 1)
    ok = n >= 30 and a >= 0.75 and a >= b + 0.25
    print(f'{name}: groups {len(ci)}, clear words {len(words)}, tested {n}, agree {real} = {a:.3f}; '
          f'controls best {b:.3f}, mean {tot/N/max(n,1):.3f}; {"PASS" if ok else ("under 30, not decided" if n < 30 else "FAIL")}')

if __name__ == '__main__':
    main()
