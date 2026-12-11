"""Test 2 (plan/PLAN.md): does the radical-and-stroke order described upstream for the Hong book hold for H1's codes?

Statistics on a key (code -> character), entries sorted by code:
  A  share of code-adjacent entry pairs whose characters have the same radical (Unihan kRSUnicode, first value);
  B  over all pairs of entries with the same radical and different residual stroke counts, the share whose code
     order agrees with the stroke order.
Null: the key's characters permuted over its codes (10,000 times, seed 20261209).
Primary pass mark (H1, all 218 entries): A and B both above the null maximum, and B >= 0.75.
Secondary (reported, no pass mark of their own): H1 codes >= 0100; upstream grade C codes; the union of H1 and
upstream C. Diagnostics: entries out of place (both code neighbours share a radical that the entry lacks), and the
bracketing entries for the five codes on which the keys disagree.

`python t2_order.py plants` runs the tool check on synthetic keys only (no real data scored).
Otherwise writes results/t2_order.json and prints a summary."""
import json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load_h1, load_key222, load_upstream_key, radicals

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'results')
RS = radicals()
NNULL = 10000


def stats(items):
    """items: list of (code, char) with chars in RS. Returns (A, B, n_adj, n_pairs)."""
    it = sorted(items)
    r = [RS[c] for _, c in it]
    adj = sum(1 for a, b in zip(r, r[1:]) if a[0] == b[0])
    A = adj / (len(r) - 1)
    conc = tot = 0
    by = {}
    for k, (rad, s) in enumerate(r): by.setdefault(rad, []).append((k, s))
    for lst in by.values():
        for x in range(len(lst)):
            for y in range(x + 1, len(lst)):
                if lst[x][1] != lst[y][1]:
                    tot += 1; conc += lst[y][1] > lst[x][1]
    B = conc / tot if tot else 0.0
    return A, B, adj, tot


def test(items, seed=20261209, nnull=NNULL):
    items = [(c, ch) for c, ch in items if ch in RS]
    A, B, adj, tot = stats(items)
    rnd = random.Random(seed); codes = [c for c, _ in items]; chars = [ch for _, ch in items]
    nA = []; nB = []
    for _ in range(nnull):
        rnd.shuffle(chars); a, b, _, _ = stats(list(zip(codes, chars))); nA.append(a); nB.append(b)
    return dict(entries=len(items), A=round(A, 4), adjacent_pairs=len(items) - 1, adjacent_same_radical=adj,
                B=round(B, 4), same_radical_pairs=tot,
                null_A_mean=round(sum(nA) / nnull, 4), null_A_max=round(max(nA), 4),
                null_B_mean=round(sum(nB) / nnull, 4), null_B_max=round(max(nB), 4),
                p_A=(sum(x >= A for x in nA) + 1) / (nnull + 1), p_B=(sum(x >= B for x in nB) + 1) / (nnull + 1),
                passes=bool(A > max(nA) and B > max(nB) and B >= 0.75))


def plants(n=20):
    """Synthetic books: H1's codes, characters drawn from the Unihan set, a random radical sequence, strokes rising
    inside each radical, a front section of 15 entries in random order, 10% of entries swapped at random."""
    H1 = load_h1(); codes = sorted(H1)
    pool = [c for c in RS if 0x4E00 <= ord(c) <= 0x9FFF]
    rec = 0; false = 0
    for s in range(n):
        rnd = random.Random(1000 + s)
        chars = rnd.sample(pool, len(codes))
        order = list(range(1, 215)); rnd.shuffle(order); pos = {r: i for i, r in enumerate(order)}
        front = chars[:15]; rest = sorted(chars[15:], key=lambda c: (pos[RS[c][0]], RS[c][1], rnd.random()))
        seq = front + rest
        for _ in range(len(seq) // 20):          # 10% of entries moved by swapping pairs
            i, j = rnd.randrange(len(seq)), rnd.randrange(len(seq)); seq[i], seq[j] = seq[j], seq[i]
        r = test(list(zip(codes, seq)), seed=s, nnull=1000)
        rec += r['passes']
        shuffled = seq[:]; rnd.shuffle(shuffled)
        r0 = test(list(zip(codes, shuffled)), seed=s, nnull=1000)
        false += r0['passes']
        print(f"plant {s}: A {r['A']} B {r['B']} pass {r['passes']} | shuffled A {r0['A']} B {r0['B']} pass {r0['passes']}")
    print(f'recall {rec}/{n}; false passes on shuffled plants {false}/{n}')


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'plants':
    plants(); sys.exit()

H1 = load_h1(); UP = load_upstream_key(); K222 = load_key222()
upC = {c: v[0] for c, v in UP.items() if v[1] == 'C'}
missing = sorted({ch for ch in H1.values() if ch not in RS})
res = {'unihan_missing': missing}
res['primary_H1'] = test(H1.items())
res['secondary_H1_from_0100'] = test([(c, ch) for c, ch in H1.items() if int(c) >= 100], nnull=2000)
res['secondary_upstream_C'] = test(upC.items(), nnull=2000)
union = dict(upC); union.update({c: ch for c, ch in H1.items() if c not in upC})
res['secondary_union_H1_upC'] = test(union.items(), nnull=2000)
res['verdict'] = 'pass' if res['primary_H1']['passes'] else 'miss'

# diagnostics on H1: out-of-place entries
it = sorted((c, ch) for c, ch in H1.items() if ch in RS)
doubt = {c for c, v in K222.items() if 'DOUBTFUL' in v[2]}
oop = []
for k in range(1, len(it) - 1):
    (c0, a), (c, b), (c1, d) = it[k - 1], it[k], it[k + 1]
    if RS[a][0] == RS[d][0] != RS[b][0]:
        oop.append(dict(code=c, char=b, rad=RS[b], prev=f'{c0} {a} {RS[a]}', next=f'{c1} {d} {RS[d]}',
                        doubtful=c in doubt, upstream=UP.get(c, ('', ''))[0]))
res['out_of_place_H1'] = oop
res['doubtful_codes'] = sorted(doubt)
res['doubtful_out_of_place'] = sorted(o['code'] for o in oop if o['doubtful'])

# bracketing for the five disputed codes, in H1 + upstream C without the five
DIS = ['0144', '0240', '1026', '4152', '5893']
ctx = sorted((c, ch, 'H1' if c in H1 else 'upC') for c, ch in union.items() if c not in DIS and ch in RS)
br = {}
for d in DIS:
    lo = [x for x in ctx if x[0] < d][-3:]; hi = [x for x in ctx if x[0] > d][:3]
    br[d] = dict(H1=H1.get(d), H1_rs=RS.get(H1.get(d)), upstream=UP[d][0], upstream_grade=UP[d][1],
                 upstream_rs=RS.get(UP[d][0]),
                 below=[f'{c} {ch} {RS[ch]} {s}' for c, ch, s in lo], above=[f'{c} {ch} {RS[ch]} {s}' for c, ch, s in hi])
res['disputed_bracketing'] = br
os.makedirs(OUT, exist_ok=True)
json.dump(res, open(os.path.join(OUT, 't2_order.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
for k in ('primary_H1', 'secondary_H1_from_0100', 'secondary_upstream_C', 'secondary_union_H1_upC'):
    print(k, res[k])
print('verdict', res['verdict'], '| unihan missing', missing)
print('out of place:', len(oop), '| of them DOUBTFUL:', res['doubtful_out_of_place'])
for o in oop: print('  ', o)
for d, v in br.items(): print(d, v)
