"""Group the signs of Penn LJS 51 into shapes shared across ciphers.

python targets/ljs51corpus/shapes/cluster.py [--feat cnn] [--thr 0.80] [--sheet]

One prototype per sign (cipher + label): the mean embedding of its occurrences (feat_<feat>.npy from features.py or
train.py). Average-linkage agglomeration on cosine similarity with a cannot-link rule: two groups are never merged if
that would put two different signs of the same cipher together (a cipher's labels are distinct signs by definition).
Merging stops at similarity --thr. Writes output/ljs51/shapes/clusters_<feat>.json and, with --sheet, contact sheets
(output/ljs51/shapes/sheet_<feat>_NN.png: one row per shape, its signs in cipher order) for review by eye.
"""
import json, os, sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from features import OUT, prototypes, gold


def arg(name, default, cast=str):
    return cast(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


def agglomerate(P, cip, thr):
    n = len(P)
    S = (P @ P.T).astype(np.float32)
    np.fill_diagonal(S, -np.inf)
    nc = cip.max() + 1
    M = np.zeros((n, nc), bool)
    M[np.arange(n), cip] = True
    S[cip[:, None] == cip[None, :]] = -np.inf
    size = np.ones(n)
    alive = np.ones(n, bool)
    members = {i: [i] for i in range(n)}
    while True:
        k = np.argmax(S)
        a, b = divmod(k, n)
        if S[a, b] < thr:
            break
        # merge b into a
        row = (size[a] * S[a] + size[b] * S[b]) / (size[a] + size[b])
        size[a] += size[b]
        M[a] |= M[b]
        members[a] += members.pop(b)
        alive[b] = False
        blocked = (M @ M[a]) > 0
        row[blocked | ~alive] = -np.inf
        row[a] = -np.inf
        S[a] = row; S[:, a] = row
        S[b] = -np.inf; S[:, b] = -np.inf
    return list(members.values())


def fit(P, ids, i):
    """cosine of sign i to the mean of the other members of ids"""
    rest = [x for x in ids if x != i]
    c = P[rest].mean(0)
    return float(P[i] @ c / (np.linalg.norm(c) + 1e-9))


def prune(groups, P, cip, thr, join, small=0.76):
    """Take out of each group, worst first, every sign whose fit to the rest is under thr (average linkage lets a sign
    in on the strength of a few close members; review on the sheets found most such signs wrong). A sign taken out joins
    the group it fits best if that fit is at least join, the group has no sign of its cipher, and every member still
    fits; otherwise it stands alone."""
    groups = [list(g) for g in groups]
    out = []
    changed = True
    while changed:
        changed = False
        for g in groups:
            if len(g) < 2:
                continue
            f = [fit(P, g, i) for i in g]
            j = int(np.argmin(f))
            if f[j] < (small if len(g) <= 3 else thr):   # in a group of 2-3 the rest is one or two signs: ask more
                out.append(g.pop(j)); changed = True
    moved = 0
    for i in out:
        best, bf = None, join
        for gi, g in enumerate(groups):
            if not g or any(cip[x] == cip[i] for x in g):
                continue
            c = P[g].mean(0)
            v = float(P[i] @ c / (np.linalg.norm(c) + 1e-9))
            if v >= bf and all(fit(P, g + [i], x) >= thr for x in g + [i]):
                best, bf = gi, v
        if best is None:
            groups.append([i])
        else:
            groups[best].append(i); moved += 1
    groups = [g for g in groups if g]
    return groups, moved, len(out) - moved


def apply_review(groups, keys, cip, rev, name):
    """Apply a review by eye (review_make.py): each reviewed shape is found again as the group holding most of its
    members at review time; its 'keep' signs stay, each 'new' list becomes a group, the rest stand alone; then merges and
    moves, never putting two signs of one cipher together. Divider pieces stand alone."""
    pos = {tuple(k): i for i, k in enumerate(keys)}
    where = lambda: {i: gi for gi, g in enumerate(groups) for i in g}
    ids = lambda lst: {pos[tuple(m)] for m in lst if tuple(m) in pos}
    later, out, lost, lost_ids = [], 0, 0, []
    for s in rev['shapes']:
        mem = ids(s['members'])
        w = where()
        cnt = {}
        for i in mem:
            cnt[w[i]] = cnt.get(w[i], 0) + 1
        gi, n = max(cnt.items(), key=lambda kv: kv[1]) if cnt else (None, 0)
        # found again: the group holding most of its members, if that is half of them, or if the group is made only of
        # reviewed members (a shape that has partly come apart since, e.g. after the sign list changed)
        if gi is None or not (n >= len(mem) / 2 or (n >= 2 and set(groups[gi]) <= mem)):
            lost += 1; lost_ids.append(s['shape']); continue
        g = set(groups[gi])
        keep = ids(s['keep']) & g
        news = [ids(nl) & g for nl in s['new']]
        rest = g - keep - set().union(*news) if news else g - keep
        groups[gi] = sorted(keep)
        groups += [sorted(nl) for nl in news if nl]
        groups += [[i] for i in sorted(rest)]
        out += len(rest)
        if s.get('merge_with') or s.get('move'):
            later.append(s)
    for s in later:
        w = where()
        def home(lst):
            c = {}
            for i in ids(lst):
                c[w[i]] = c.get(w[i], 0) + 1
            return max(c, key=c.get) if c else None
        if s.get('merge_with'):
            a, b = home(s['members']), home(s['merge_with'])
            if a is not None and b is not None and a != b and not ({cip[i] for i in groups[a]} & {cip[i] for i in groups[b]}):
                groups[b] = sorted(groups[b] + groups[a]); groups[a] = []
        for k, target in s.get('move', []):
            i, b = pos.get(tuple(k)), home(target)
            if i is None or b is None or cip[i] in {cip[x] for x in groups[b]}:
                continue
            a = w[i]
            groups[a] = [x for x in groups[a] if x != i]
            groups[b] = sorted(groups[b] + [i])
            w = where()
    for p in rev.get('pull', []):              # signs taken out of wherever they are, to make a shape of their own
        mem = ids(p['signs'])
        if len({cip[i] for i in mem}) < len(mem):
            continue
        groups = [[x for x in g if x not in mem] for g in groups] + [sorted(mem)]
    moved = 0
    for mv in rev.get('moves', []):            # a sign moved into another shape (approved merges), if its cipher is not there
        i = pos.get(tuple(mv['sign']))
        w = where()
        c = {}
        for x in ids(mv['into']):
            if x != i:
                c[w[x]] = c.get(w[x], 0) + 1
        if i is None or not c:
            continue
        b = max(c, key=c.get)
        if b == w[i] or cip[i] in {cip[x] for x in groups[b]}:
            continue
        groups[w[i]] = [x for x in groups[w[i]] if x != i]
        groups[b] = sorted(groups[b] + [i])
        moved += 1
    if rev.get('moves'):
        print(f'  moves: {moved} of {len(rev["moves"])} applied')
    for k in rev.get('dividers', []):
        i = pos.get(tuple(k))
        w = where()
        if i is not None and len(groups[w[i]]) > 1:
            groups[w[i]] = [x for x in groups[w[i]] if x != i]; groups.append([i])
    groups = [g for g in groups if g]
    print(f'review {name}: {len(rev["shapes"])} shapes, {out} signs taken out, {lost} shapes not found again'
          + (f' ({", ".join(map(str, lost_ids))})' if lost_ids else '')
          + (f', {len(rev["pull"])} pulled out as shapes of their own' if rev.get('pull') else ''))
    return groups


def main():
    feat = arg('--feat', 'cnn')
    thr = arg('--thr', 0.8, float)
    occ = json.loads((OUT / 'occ.json').read_text(encoding='utf-8'))
    F = np.load(OUT / f'feat_{feat}.npy')
    keys, P, rows = prototypes(occ, F)
    ciphers = sorted({k[0] for k in keys})
    cid = {c: i for i, c in enumerate(ciphers)}
    cip = np.array([cid[k[0]] for k in keys])
    groups = agglomerate(P, cip, thr)
    prune_thr = arg('--prune', 0.70, float)
    if prune_thr > 0:
        groups, moved, alone = prune(groups, P, cip, prune_thr, arg('--join', 0.75, float), arg('--small', 0.76, float))
        print(f'prune {prune_thr} (groups of 2-3: {arg("--small", 0.76, float)}): {moved} signs moved to a better group, {alone} left on their own')
    for rv in sorted(Path(__file__).parent.glob('review_*.json')):
        if '--no-review' not in sys.argv:
            groups = apply_review(groups, keys, cip, json.loads(rv.read_text(encoding='utf-8')), rv.name)
    # gold check: share of gold pairs that end up in one group, and of gold-group members grouped with no other gold group
    G = json.loads((Path(__file__).parent / 'gold.json').read_text(encoding='utf-8'))['groups']
    where = {}
    for gi, g in enumerate(groups):
        for i in g:
            where[keys[i]] = gi
    together = total = 0
    mixed = 0
    for name, mem in G.items():
        ids = [where.get(tuple(m)) for m in mem]
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                total += 1; together += ids[i] == ids[j]
    gold_of = {tuple(m): name for name, mem in G.items() for m in mem}
    pairs = 0
    for name, mem in G.items():
        for m in mem:
            g = groups[where[tuple(m)]]
            others = {gold_of.get(keys[i]) for i in g} - {None, name}
            mixed += bool(others); pairs += 1
    out = []
    for g in groups:
        g = sorted(g, key=lambda i: (keys[i][0], keys[i][1]))
        letters = {}
        for i in g:
            for o in rows[keys[i]]:
                let = occ[o]['letter']
                if let:
                    letters[let] = letters.get(let, 0) + 1
        out.append({'signs': [list(keys[i]) for i in g], 'ciphers': len({keys[i][0] for i in g}),
                    'occurrences': int(sum(len(rows[keys[i]]) for i in g)),
                    'cohesion': float(np.mean(P[g] @ P[g].mean(0))) if len(g) > 1 else 1.0,
                    'letters': dict(sorted(letters.items(), key=lambda kv: -kv[1]))})
    out.sort(key=lambda r: (-r['ciphers'], -r['occurrences']))
    multi = [r for r in out if r['ciphers'] > 1]
    print(f'{feat} thr {thr}: {len(out)} groups, {len(multi)} shared by 2+ ciphers, holding '
          f'{sum(len(r["signs"]) for r in multi)} of {len(keys)} signs; largest {out[0]["ciphers"]} ciphers; '
          f'gold pairs together {together}/{total}, gold signs in a group with another gold shape {mixed}/{pairs}')
    (OUT / f'clusters_{feat}.json').write_text(json.dumps({'feat': feat, 'thr': thr, 'groups': out}, ensure_ascii=False), encoding='utf-8')
    if '--sheet' in sys.argv:
        sheet(out, occ, rows, feat)


def sheet(out, occ, rows, feat, per=40, cols=24):
    from PIL import Image, ImageDraw
    multi = [r for r in out if r['ciphers'] > 1]
    for p in range(0, len(multi), per):
        chunk = multi[p:p + per]
        im = Image.new('L', (40 + cols * 34, len(chunk) * 36), 40)
        d = ImageDraw.Draw(im)
        for r, g in enumerate(chunk):
            d.text((2, r * 36 + 10), str(p + r), fill=255)
            for j, (c, l) in enumerate(g['signs'][:cols]):
                o = occ[rows[(c, l)][0]]
                t = Image.open(OUT / 'occ' / o['file']).resize((32, 32))
                im.paste(t, (40 + j * 34, r * 36 + 2))
        im.save(OUT / f'sheet_{feat}_{p // per:02d}.png')


if __name__ == '__main__':
    main()
