"""Does the key have the structure of a real table? Two tests the decipherment between the lines could not build in.
1. Syllables (groups 76-417): do the values stand in alphabetical order? (i = j, u = v)
2. Single letters (groups 16-65): does the same letter return at a distance of exactly 25?
Control: the same values dealt at random to the same groups, 20,000 times, seed 1."""
import pathlib, random
H = pathlib.Path(__file__).resolve().parent
K = [l.split('\t') for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines() if l[:1].isdigit()]
syl = [(int(a[0]), a[1].replace('v', 'u')) for a in K if 76 <= int(a[0]) <= 417]
let = {int(a[0]): a[1] for a in K if int(a[0]) <= 65}
inv = lambda v: sum(v[i] > v[j] for i in range(len(v)) for j in range(i + 1, len(v)))
V = [x[1] for x in syl]; pairs = [(g, g + 25) for g in let if g + 25 in let]
hit = lambda d: sum(d[a] == d[b] for a, b in pairs)
R = random.Random(1); bi, bh = [], []
for _ in range(20000):
    w = V[:]; R.shuffle(w); bi.append(inv(w))
    u = list(let.values()); R.shuffle(u); bh.append(hit(dict(zip(let, u))))
print('syllables:', len(V), 'pairs out of order:', inv(V), 'of', len(V) * (len(V) - 1) // 2, '; shuffled: fewest', min(bi), 'mean %.0f' % (sum(bi) / len(bi)))
print('  out of order:', [(syl[i], syl[j]) for i in range(len(V)) for j in range(i + 1, len(V)) if V[i] > V[j]])
print('letters:', len(let), 'pairs 25 apart:', len(pairs), 'with the same letter:', hit(let), '; shuffled: most', max(bh))
