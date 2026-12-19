"""Reproduce the internal A111 comparison before te was admitted to the published key."""
from collections import Counter
from random import Random
from replay import table, units


def split(group):
    typed = group.lstrip('-').replace('ae', 'ä').replace('ue', 'ü').replace('oe', 'ö')
    return ['üv' if u == 'uv' else u for u in units(typed) if u != 'oo']


def samples():
    groups = []
    dropped = skipped = 0
    for row in table('a111.tsv'):
        primary = split(row['A111'])
        parallel = split(row['B55'])
        if row['B55'].startswith('-'):
            parallel = [None] * (len(primary) - len(parallel)) + parallel
        gloss = row['gloss'].replace('_', '')
        if len(primary) != len(gloss):
            skipped += 1
            continue
        group = []
        for i, (u, c) in enumerate(zip(primary, gloss)):
            if c == '?':
                continue
            if i < len(parallel) and parallel[i] not in (None, u):
                dropped += 1
                continue
            group.append((u, c.replace('й', 'и')))
        if group:
            groups.append(group)
    assert (dropped, skipped, len(groups), sum(map(len, groups))) == (67, 2, 71, 148)
    return groups


def comparison(later):
    # These pluralities include singletons. They are not the editorial key.
    votes = {r['unit']: Counter({p[0]: int(p[1:]) for p in r['earlier_gloss_counts'].split()})
             for r in table('comparison.tsv')}
    if later:
        relays = [r for r in table('glosses.tsv') if r['location'].startswith('relay (')]
        assert len(relays) == 15
        for r in relays:
            assert r['part/page'] in {'2/2', '2/3', '2/13', '2/14'}
            votes.setdefault(r['units'], Counter())[r['gloss']] += 1
    values = {}
    for unit, counts in votes.items():
        top = counts.most_common(2)
        if len(top) == 1 or top[0][1] > top[1][1]:
            values[unit] = top[0][0]
    assert len(values) == 94 and 'te' not in values
    return values


def check():
    groups = samples()
    eligible = [group for group in groups if len(group) >= 2]

    def exact(key):
        return sum(all(key.get(u, '').replace('й', 'и') == c for u, c in group) for group in eligible)

    for later in (False, True):
        key = comparison(later)
        pairs = [(u, c) for group in groups for u, c in group if u in key]
        correct = sum(key[u].replace('й', 'и') == c for u, c in pairs)
        hits = exact(key)
        assert (correct, len(pairs), hits, len(eligible)) == (139, 146 + later, 45, 53)
        print('With relays' if later else 'Before relays',
              f'{correct}/{len(pairs)} covered letters, {hits}/{len(eligible)} multi-unit groups ({hits/len(eligible):.1%})')
        for seed in (666, 2026):
            rng = Random(seed)
            column = list(key.values())
            reached = 0
            for _ in range(2000):
                rng.shuffle(column)
                reached += exact(dict(zip(key, column))) >= hits
            print(f'Seed {seed}: {reached}/2000 shuffles reached {hits}')
            assert reached == 0


if __name__ == '__main__':
    check()
