"""e1_power.py -- what size of naming link could e1 have seen?  Post hoc (not in e1_PREREG.md): it changes no e1
outcome, it sizes the nulls.

T1: upper 95% bound on the share of label tokens that occur in their own page's text beyond the permutation
    expectation = (S - null_mean + 1.645 * null_sd) / label tokens.
T2: a naming link is planted in a share pi of the pairs (one extra exact hit: the plant's name is a label of the
    pharmaceutical page and a word of the herbal page); power = share of 2,000 simulations with p < 0.05.
usage: python e1_power.py   (writes results/e1_power.json)
"""
import json, random, collections, statistics, pathlib
import e1_labels as E
_HERE = pathlib.Path(__file__).resolve().parent
rng = random.Random(1)
meta, pages, same = E.load()
out = {}

# ---- T1
txt = {f: set(w for l in p['lines'] for w in l) for f, p in pages.items()}
elig = [f for f, p in pages.items() if p['labels'] and sum(map(len, p['lines'])) >= 20]
def t1_bound(sel, minlen):
    fs = [f for f in elig if sel(meta[f].get('I'))]
    by = collections.defaultdict(list)
    for f in fs: by[(meta[f].get('I'), meta[f].get('L'), meta[f].get('H'))].append(f)
    strata = [v for v in by.values() if len(v) > 1]
    lab = {f: [w for w in pages[f]['labels'] if len(w) >= minlen] for s in strata for f in s}
    mat = {(a, b): E.hits(lab[a], txt[b]) for s in strata for a in s for b in s}
    S = sum(mat[(f, f)] for s in strata for f in s); n = sum(len(lab[f]) for s in strata for f in s)
    sims = []
    for _ in range(5000):
        t = 0
        for s in strata:
            p = s[:]; rng.shuffle(p); t += sum(mat[(a, b)] for a, b in zip(s, p))
        sims.append(t)
    m = statistics.mean(sims); sd = statistics.pstdev(sims)
    return {'label_tokens': n, 'S': S, 'null_mean': round(m, 2), 'null_sd': round(sd, 2),
            'excess_share': round((S - m) / n, 4), 'upper95_share': round((S - m + 1.645 * sd) / n, 4)}
out['T1_share_of_labels_used_by_own_page_beyond_chance'] = {
    'all_len2': t1_bound(lambda i: True, 2), 'all_len5': t1_bound(lambda i: True, 5),
    'pharma_len2': t1_bound(lambda i: i == 'P', 2), 'bio_len2': t1_bound(lambda i: i == 'B', 2),
    'zodiac_len2': t1_bound(lambda i: i == 'Z', 2)}

# ---- T2
pairs = []
for h, q, unc, raw in same:
    qs = [q] if q in pages else [x for x in (q + '1', q + '2') if x in pages]
    labs = [w for x in qs for w in pages[x]['labels'] if len(w) >= 3]
    if not qs or not labs: continue
    cands = [f for f in pages if f != h and meta[f].get('I') == 'H' and meta[f].get('L') == meta[h].get('L')
             and meta[f].get('H') == meta[h].get('H') and txt[f]]
    pairs.append((E.hits(labs, txt[h]), [E.hits(labs, txt[f]) for f in cands]))
null = sorted(sum(rng.choice(t) for _, t in pairs) for _ in range(20000))
crit = null[int(0.95 * len(null))]            # observed must exceed this for p < 0.05 (approximately)
obs = sum(o for o, _ in pairs)
pw = {}
for pi in (0.25, 0.5, 0.75, 1.0):
    ok = 0
    for _ in range(2000):
        s = obs + sum(1 for _ in pairs if rng.random() < pi)
        ok += (sum(1 for x in null if x >= s) + 1) / (len(null) + 1) < 0.05
    pw[str(pi)] = round(ok / 2000, 3)
out['T2_power_planted_name_link'] = {'pairs': len(pairs), 'observed': obs, 'null_95th_percentile': crit, 'power_by_share_of_pairs': pw}
(_HERE / 'results' / 'e1_power.json').write_text(json.dumps(out, indent=1), encoding='utf-8')
print(json.dumps(out, indent=1))
