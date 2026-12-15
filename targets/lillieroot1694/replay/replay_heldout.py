"""Own replay (not the contributor's script) for Viktor Kvant's Lillieroot 1694 deposit (issue #1376). The Dutch pages carry a
cipher-group-by-unit reading in the `tolkning` column of his transcription (one unit per group). From the three training pages
(322_L, 322_R, 323_L) this builds a table group -> most frequent unit, applies it to the held-out leaf 324 and counts the groups
it has seen and the units that agree with the reading on the page; it also counts the line types and tokens of all five pages.
Units are compared as written (case folded), so no spelling is normalised. Run from the repository root:
python -I targets/lillieroot1694/replay/replay_heldout.py"""
import collections
K = 'targets/lillieroot1694/contributor_kvant/'
def rows(page):
    out = []
    for l in list(open(K + 'D/%s.tsv' % page, encoding='utf-8'))[1:]:
        p = l.rstrip('\n').split('\t')
        out.append((p[0], p[2].split(), p[3].split() if len(p) > 3 else []))
    return out
tot = 0
for pg in ('322_L', '322_R', '323_L', '323_R', '324'):
    r = rows(pg); n = sum(len(x[1]) for x in r); tot += n
    aligned = sum(1 for x in r if len(x[1]) == len(x[2]))
    print(pg, 'lines', len(r), 'tokens', n, 'lines whose reading has one unit per group', aligned)
print('tokens in all five pages', tot)
tab = collections.defaultdict(collections.Counter)
for pg in ('322_L', '322_R', '323_L'):
    for _, g, u in rows(pg):
        if len(g) == len(u):
            for a, b in zip(g, u):
                tab[a.strip('?')][b.lower()] += 1
seen = ok = n = 0
bad = []
for _, g, u in rows('324'):
    if len(g) != len(u):
        continue
    for a, b in zip(g, u):
        n += 1
        a = a.strip('?')
        if a in tab:
            seen += 1
            if tab[a].most_common(1)[0][0] == b.lower():
                ok += 1
            else:
                bad.append((a, tab[a].most_common(1)[0][0], b))
print('training table: %d groups' % len(tab))
print('held-out 324: %d groups aligned, %d seen in training (%.1f%%), %d with the same unit as the page (%.1f%% of seen)'
      % (n, seen, 100.0 * seen / n, ok, 100.0 * ok / seen))
print('disagreements (group, table, page):', bad)
