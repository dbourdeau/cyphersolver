"""Is the code book alphabetical? Test on words38.tsv (issue #5179).
For words that are plain dictionary entries (no numbers, places, ships, square letters), look for one order of the
letters that puts the groups in the order of the words. Same search with the words dealt out at random.
python order_test.py"""
import itertools, pathlib, random
H = pathlib.Path(__file__).resolve().parent
OUT = {'1', '15 (minutes)', '12 midnight', '240, the seaplane', 'd (square)', 'b (square)', 'Breslau', 'Goeben', 'U 33', 'Bespokoiny',
       'Imperatriza Maria', 'Kara Burnu', 'Bosporus', 'Sunguldak', 'Trapezunt'}
POSTED = 'r m t l a y ö i ä n e b v c s g f q d j z o h u p ü x k'.split()
def norm(v): return v.lower().replace('feindl. uboot', 'uboot').replace('in ordnung', 'ordnung').replace('ß', 'ss').replace('ä', 'a').replace('ö', 'o').replace('ü', 'u')
R = [l.split('\t') for l in (H / 'words38.tsv').read_text(encoding='utf-8').splitlines() if l and l[0] != '#'][1:]
G = [g for g, v, _ in R if v not in OUT]; V = [norm(v) for g, v, _ in R if v not in OUT]
def pairs(V): return [(a, b) if x < y else (b, a) for (a, x), (b, y) in itertools.combinations(zip(G, V), 2) if x != y]
def bad(o, prs):
    p = {c: i for i, c in enumerate(o)}; z = {g: [p.get(c, 99) for c in g] for g in G}
    return sum(not z[a] < z[b] for a, b in prs)
def fit(V, tries=3, steps=2500):
    prs = pairs(V); best = 10 ** 6
    for _ in range(tries):
        o = POSTED[:]; random.shuffle(o); s = bad(o, prs)
        for _ in range(steps):
            q = o[:]; c = q.pop(random.randrange(len(q))); q.insert(random.randrange(len(o)), c); t = bad(q, prs)
            if t <= s: o, s = q, t
        best = min(best, s)
    return best
random.seed(1)
print(len(G), 'words,', len(pairs(V)), 'pairs')
print('posted order: wrong pairs', bad(POSTED, pairs(V)))
print('best order found for the real list: wrong pairs', fit(V))
c = []
for _ in range(25): W = V[:]; random.shuffle(W); c.append(fit(W))
print('best order found for 25 shuffled lists: wrong pairs, least', min(c), 'middle', sorted(c)[12])
