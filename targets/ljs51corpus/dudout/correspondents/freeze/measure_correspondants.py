#!/usr/bin/env python3
"""LJS 51: are sign alphabets shared within one correspondent's pieces? ONE measurement, frozen before it is run.

    python3 -I measure_correspondants.py <src_dir> <gel_dir> > RESULT.json

<src_dir> holds Daniel's keys_eye/*.json (commit ff183e6da8). <gel_dir> holds tokens.py and CORRESPONDANTS.tsv.
Definitions are in PREREG.md. Seed 1010, 2000 draws. Brice Dudout, 29 Nov 2026 (MIT).
"""
import glob, itertools, json, os, random, re, statistics, sys

SRC, GEL = sys.argv[1], sys.argv[2]
sys.path.insert(0, GEL)
from tokens import token  # noqa: E402

SEED, NDRAW, MIN_SHARED = 1010, 2000, 3
ARABIC = re.compile(r'[ء-ي]')


def folio_index(cid):
    m = re.match(r'(\d+)([rv])', cid)
    return 2 * (int(m.group(1)) - 1) + (1 if m.group(2) == 'v' else 0)


def load_chain(path, with_letters):
    d = json.load(open(path))
    key = d.get('key') or {}
    tok = {}
    for s in d.get('shapes') or []:
        if not isinstance(s, dict):
            continue
        t, kind = token(s.get('description'))
        if t is None or (kind == 'L' and not with_letters):
            continue
        counts = {l: c for l, c in (key.get(s.get('label')) or {}).items() if ARABIC.search(l)}
        if not counts:
            continue
        top = max(counts.values())
        tok.setdefault(t, set()).update(l for l, c in counts.items() if c == top)
    return tok


def pair_score(a, b):
    shared = set(a) & set(b)
    if len(shared) < MIN_SHARED:
        return None
    return statistics.mean(len(a[t] & b[t]) / len(a[t] | b[t]) for t in shared)


groups, excl = {}, set()
for line in open(os.path.join(GEL, 'CORRESPONDANTS.tsv'), encoding='utf-8'):
    if line.startswith('#') or not line.strip():
        continue
    g, c = line.split('\t')[:2]
    if g == 'EXCL':
        excl.add(c)
    else:
        groups.setdefault(g, []).append(c)


def run(with_letters, min_gap=0):
    chains = {}
    for p in glob.glob(os.path.join(SRC, 'keys_eye', '*.json')):
        cid = os.path.basename(p)[:-5]
        if cid in excl:
            continue
        t = load_chain(p, with_letters)
        if t:
            chains[cid] = t
    ids = sorted(chains)
    S = {}
    for a, b in itertools.combinations(ids, 2):
        if min_gap and abs(folio_index(a) - folio_index(b)) < min_gap:
            continue
        s = pair_score(chains[a], chains[b])
        if s is not None:
            S[(a, b)] = S[(b, a)] = s

    def delta(member, others):
        within = [S[p] for p in itertools.combinations(member, 2) if p in S]
        between = [S[(a, b)] for a in member for b in others if (a, b) in S]
        if not within or not between:
            return None, None, None, 0, 0
        w, bt = statistics.mean(within), statistics.mean(between)
        return w - bt, w, bt, len(within), len(between)

    out = {}
    # primary: MUT10 vs the rest of the pool; null = random subsets of the same size
    for g, members in groups.items():
        mem = [c for c in members if c in chains]
        rest = [c for c in ids if c not in mem]
        d, w, bt, nw, nb = delta(mem, rest)
        rng = random.Random(SEED)
        null = []
        for _ in range(NDRAW):
            draw = rng.sample(ids, len(mem))
            dd = delta(draw, [c for c in ids if c not in draw])[0]
            if dd is not None:
                null.append(dd)
        p = (1 + sum(x >= d for x in null)) / (1 + len(null)) if d is not None else None
        out[g] = dict(n_chains=len(mem), delta=d, within=w, between=bt, n_within_pairs=nw, n_between_pairs=nb,
                      null_mean=statistics.mean(null) if null else None, null_max=max(null) if null else None,
                      p_one_sided=p, n_null=len(null))
    # secondary: all labelled groups, label permutation among labelled chains
    lab = {c: g for g, v in groups.items() for c in v if c in chains}
    L = sorted(lab)

    def multi(labels):
        same, diff = [], []
        for a, b in itertools.combinations(L, 2):
            if (a, b) in S:
                (same if labels[a] == labels[b] else diff).append(S[(a, b)])
        return statistics.mean(same) - statistics.mean(diff), statistics.mean(same), statistics.mean(diff), len(same), len(diff)

    d, w, bt, ns, nd = multi(lab)
    rng = random.Random(SEED)
    vals = [lab[c] for c in L]
    null = []
    for _ in range(NDRAW):
        rng.shuffle(vals)
        null.append(multi(dict(zip(L, vals)))[0])
    out['ALL_GROUPS'] = dict(n_chains=len(L), delta=d, within=w, between=bt, n_within_pairs=ns, n_between_pairs=nd,
                             null_mean=statistics.mean(null), null_max=max(null),
                             p_one_sided=(1 + sum(x >= d for x in null)) / (1 + len(null)), n_null=len(null))
    out['_pool'] = dict(n_chains=len(ids), n_scored_pairs=len(S) // 2)
    return out


res = {'seed': SEED, 'n_draws': NDRAW, 'min_shared_tokens': MIN_SHARED,
       'primary_geometric_tokens': run(False),
       'secondary_with_letter_tokens': run(True),
       'secondary_pairs_at_least_10_pages_apart': run(False, min_gap=10)}
json.dump(res, sys.stdout, ensure_ascii=False, indent=1)
