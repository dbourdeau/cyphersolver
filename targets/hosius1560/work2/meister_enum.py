"""Exhaustive structural test of the Meister 1560s design (task 3), no language model.
Design: the alphabet in five vowel-headed groups (a-d, e-h, i-n, o-s, t-z; 4,4,4,5,4 letters), each group written down
one units-digit column on consecutive tens (cyclic start). With one column per group the key has 21 letter cells; with
two columns per group (homophones), 42. For a tokenisation (null removed, groups cut into pairs from the start) the
best possible coverage (pair tokens that fall on a letter cell) is found exhaustively over every column choice, group
order and start. Real coverage is compared with 200 shuffles of the figures (same run lengths).
Orientation: 'tu' (first figure = tens, second = column) and 'ut' (swapped)."""
import itertools, random, json, os, sys, time
from common import runs, shuffle_runs, HERE

SIZES = [4, 4, 4, 5, 4]

def pairs_of(R, null):
    out = []
    for r in R:
        r = [d for d in r if d != null]
        out += [(r[i], r[i + 1]) for i in range(0, len(r) - 1, 2)]
    return out

def best_cover(P, orient, percol):
    # cnt[u][t]: pairs with column u and row t
    cnt = [[0] * 10 for _ in range(10)]
    for a, b in P:
        t, u = (a, b) if orient == 'tu' else (b, a)
        cnt[u][t] += 1
    # best[u][g] = max over start of covered pairs for group g in column u
    best = [[max(sum(cnt[u][(s + k) % 10] for k in range(SIZES[g])) for s in range(10)) for g in range(5)] for u in range(10)]
    top = 0
    if percol == 1:
        for cols in itertools.permutations(range(10), 5):
            v = sum(best[cols[g]][g] for g in range(5))
            if v > top: top = v
    else:   # two columns per group: assign all 10 columns, each group gets 2 (10!/(2!^5) assignments, use DP over columns)
        from functools import lru_cache
        @lru_cache(None)
        def dp(u, need):
            if u == 10: return 0 if all(n == 0 for n in need) else -10**9
            r = -10**9
            for g in range(5):
                if need[g]:
                    nn = list(need); nn[g] -= 1
                    r = max(r, best[u][g] + dp(u + 1, tuple(nn)))
            return r
        top = dp(0, (2, 2, 2, 2, 2))
    return top, len(P)

if __name__ == '__main__':
    lines = []
    for view in ('nom', 'groups'):
        R = runs(view)
        for null in [None, 0, 6, 8, 2, 3]:
            for orient in ('tu', 'ut'):
                for percol in (1, 2):
                    real, n = best_cover(pairs_of(R, null), orient, percol)
                    ctrl = sorted(best_cover(pairs_of(shuffle_runs(R, random.Random(s)), null), orient, percol)[0] for s in range(200))
                    p = sum(1 for c in ctrl if c >= real) / len(ctrl)
                    row = dict(view=view, null=null, orient=orient, cols_per_group=percol, pairs=n, real=real,
                               ctrl_median=ctrl[100], ctrl_max=ctrl[-1], p_ge=round(p, 3))
                    lines.append(row); print(json.dumps(row), flush=True)
    json.dump(lines, open(os.path.join(HERE, 'out', 'meister_enum.json'), 'w'), indent=1)
    with open(os.path.join(HERE, 'WORKLOG_swarm.md'), 'a', encoding='utf-8') as f:
        best = min(lines, key=lambda r: r['p_ge'])
        f.write(f"- {time.strftime('%Y-%m-%d %H:%M')} meister_enum: exhaustive coverage test of the vowel-headed column design, "
                f"{len(lines)} configurations x 200 shuffles; smallest p(control >= real) = {best['p_ge']} ({best})\n")
