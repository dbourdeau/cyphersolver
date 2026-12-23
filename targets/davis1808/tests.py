"""python tests.py > tests.txt. Three tests of the key; random parts use a fixed seed.
1. Order: does the value of a number fall between the values of its two neighbours in the number line? Against shuffled values.
2. Leave out: the words deciphered on one text (or on one film frame), read with values taken from the other texts (frames) only. Against shuffled values.
   (Where a word is cut into its numbers was settled on all the words together, so this tests consistency, not a blind guess.)
3. The bare third copy of the letter of 10 September 1809 (frame 0770R, dated the 11th), read without frame 0772R, against the decipherment on 0772R."""
import random, re
import replay
random.seed(1809)
fold = lambda s: re.sub(r'[^a-z]', '', s.lower())
al = [r.split('\t') for r in (replay.HERE / 'alignment.tsv').read_text(encoding='utf-8').splitlines()[1:]]
K = {int(r[0]): fold(r[1]) for r in replay.rows() if r[2] == 'G'}; N = sorted(K)


def between(v): return sum(a <= b <= c or a >= b >= c for a, b, c in zip(v, v[1:], v[2:]))
def letter(v): return sum(a[0] == b[0] for a, b in zip(v, v[1:]))


vals = [K[n] for n in N]
for name, f, m in (('value between its neighbours', between, len(vals) - 2), ('same first letter as the next number', letter, len(vals) - 1)):
    null = []
    for _ in range(10000):
        w = vals[:]; random.shuffle(w); null.append(f(w))
    print(f'1. {name}: {f(vals)} of {m}; shuffled: mean {sum(null) / len(null):.1f}, highest of 10,000 {max(null)}')
NUM = {'18': 'eighteen', '10': 'ten', '000': 'thousand', 'le(tter)': 'letter', 'govern(or)': 'governor', 'bashaws': "bashaw's"}
G = [r for r in al if r[6]]


def leave(fold_of, shuffle=False):
    right = other = unseen = 0; miss = set()
    for part in sorted({fold_of(r) for r in G}):
        seen = sorted({n for r in G if fold_of(r) != part for n in replay.split(r[3])[0]}, key=int)
        v = [K[int(n)] for n in seen]
        if shuffle: random.shuffle(v)
        k = dict(zip(seen, v))
        for r in G:
            if fold_of(r) != part: continue
            u = replay.units(r[3], k)
            if any(x is None for _, x in u): unseen += 1; continue
            got = fold(''.join(x for _, x in u)); ok = got == fold(NUM.get(r[6], r[6])); right += ok; other += not ok
            if not ok: miss.add((r[3], got, r[6]))
    return right, other, unseen, sorted(miss)


for name, f in (('text', lambda r: r[0]), ('film frame', lambda r: r[1][:4])):
    a, b, c, miss = leave(f); sh = [leave(f, True)[0] for _ in range(100)]
    print(f'2. one {name} left out at a time: {len(G)} words deciphered on the page; {c} hold a number not seen elsewhere; of the other {a + b}, {a} come out as the clerk wrote them, {b} do not {[m[1] + " / " + m[2] for m in miss]}; with shuffled values at most {max(sh)}')
k = {n: K[int(n)] for r in G if r[1] != '0772R' for n in replay.split(r[3])[0]}
right = tot = 0; un = []
for ln in (replay.HERE / 'second_copy_0770R.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    code, _, over = ln.split('\t'); u = replay.units(code, k); tot += 1
    if any(x is None for _, x in u): un.append(over); continue
    right += fold(''.join(x for _, x in u)) == fold(over)
print(f'3. frame 0770R: {tot} words; {right} read as the clerk has them on 0772R; {len(un)} hold a number found only there {un}')
