"""Full Kain pipeline on one digit string: parse (all tied best removals) -> solve each -> keep best score.
usage: python3 -E pipeline.py  (library use only; see run_plants.py, run_target.py)"""
import polysolve as P


def candidate_parses(digits, keep_first=False):
    s = digits if keep_first else digits[5:]
    n = len(s)
    res = {}
    for sf in (True, False):
        for p in (0, 1):
            for d in [None] + list(range(n)):
                t = s if d is None else s[:d] + s[d + 1:]
                prs = [t[i:i + 2] for i in range(p, len(t) - 1, 2)]
                v = sum(1 for x in prs if (x[0] if sf else x[1]) not in P.SMALL)
                pairs = tuple(x if sf else x[1] + x[0] for x in prs)
                res.setdefault(pairs, (v, d is not None, sf, p, d))
    vmin = min(v[0] for v in res.values())
    # keep parses with the minimum violations; prefer no removal if it reaches the minimum
    cands = [(k, v) for k, v in res.items() if v[0] == vmin]
    if any(not v[1] for _, v in cands):
        cands = [(k, v) for k, v in cands if not v[1]]
    return [(list(k), dict(violations=v[0], small_first=v[2], start=v[3], removed_digit_at=v[4])) for k, v in cands]


def run(digits, solver, seed, restarts, rounds, keep_first=False):
    best = None
    cands = candidate_parses(digits, keep_first)
    for pairs, info in cands:
        sc, text, mapping = solver.solve(pairs, seed=seed, restarts=restarts, perturb_rounds=rounds)
        if best is None or sc > best[0]:
            best = (sc, text, mapping, info, pairs)
    return best, len(cands)
