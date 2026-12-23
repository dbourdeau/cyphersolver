"""Candidate values for the unread groups of a Deboli cipher letter (19 Dec 2026).

For each group marked open in reading/<stem>.tsv, list what it can stand for:
  - its own key row: the main value and the other strings the aligner saw for it (`alternatives` in key_pass.tsv);
  - the groups one misreading away that have a key row: one digit changed (the pairs the transcribers flag as hard to
    tell apart in this hand, 0/8, 3/5, 1/7, 6/0/8, 9/4, cost low; any other digit, cost higher), the letter under the
    group dropped or changed, 11 read for a u-shaped 4 and back, one digit added or dropped, two digits swapped.
Each candidate is scored with the pl-1790 language model (order 6, no spaces) on a window of the decoded text around
it, plus a length allowance, minus the cost of the misreading. Two passes of coordinate ascent over the open groups.

Output: reading/<stem>.cand.tsv (index, line, group, current value, best candidates with source and margin) and, with
--show, each line with the open groups replaced by the best candidate in <>.

This is a reading aid, not a reading: a candidate enters reading/<stem>.fix.tsv only after it is read in context by
hand. The control (--control) measures the method on a paired letter with a key that leaves that pair out.

usage: python emend.py c042_1789-05-10 [--show]
       python emend.py --control c106_1789-12-18 --key key_loo106.tsv --align align_c106_1789-12-18.txt
"""
import argparse, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, ROOT)
from align import read_cipher  # noqa: E402
from lang import lm  # noqa: E402

CONF = {frozenset(p) for p in [('0', '8'), ('3', '5'), ('1', '7'), ('6', '0'), ('6', '8'), ('9', '4'), ('3', '8'),
                               ('5', '6'), ('2', '7'), ('9', '0'), ('4', '1')]}


def load_full(path):
    """group -> (main value, [other strings], count string); same filter as decode.load_key for the main value."""
    full = {}
    for line in open(path, encoding='utf-8'):
        if line.startswith('#'):
            continue
        p = line.rstrip('\n').split('\t')
        if len(p) < 3 or p[1] == '?':
            continue
        k = int(p[2].split('/')[0]) if '/' in p[2] else int(p[2] or 0)
        if not p[1] and k < 3:
            continue
        alts = []
        if len(p) > 3 and p[3]:
            for a in p[3].split():
                s, _, c = a.rpartition(':')
                if s and s != '-':
                    alts.append(s)
        full[p[0]] = (p[1], alts, p[2])
    return full


def clean(s):
    return re.sub(r'[^a-z]', '', s.lower())


def variants(g, full):
    """(group, cost, how) for groups one misreading away from g that have a non-empty key value."""
    m = re.match(r'(\d+)([a-z]*)$', g)
    if not m:
        return []
    d, suf = m.groups()
    out = {}

    def add(nd, ns, cost, how):
        for cand in ([nd + ns] if ns else [nd]):
            if cand != g and cand in full and full[cand][0]:
                if cand not in out or out[cand][0] > cost:
                    out[cand] = (cost, how)
    # suffix letter dropped or changed
    if suf:
        add(d, '', 0.5, 'letter under dropped')
    for L in 'abcez':
        if L != suf:
            add(d, L, 1.0 if suf else 1.5, f'letter {L} under')
    for i, c in enumerate(d):
        for e in '0123456789':
            if e == c or (i == 0 and e == '0'):
                continue
            cost = 1.0 if frozenset((c, e)) in CONF else 2.5
            add(d[:i] + e + d[i + 1:], suf, cost, f'digit {i + 1} {c}->{e}')
            add(d[:i] + e + d[i + 1:], '', cost + 0.5, f'digit {i + 1} {c}->{e}, letter dropped')
    for i in range(len(d)):
        if len(d) > 1:
            add(d[:i] + d[i + 1:], suf, 3.0, f'digit {i + 1} dropped')
        for e in '0123456789':
            add(d[:i] + e + d[i:], suf, 3.0, f'digit {e} added at {i + 1}')
    add(d.replace('11', '4', 1), suf, 1.0, '11->4') if '11' in d else None
    add(d.replace('4', '11', 1), suf, 1.0, '4->11') if '4' in d else None
    for i in range(len(d) - 1):
        if d[i] != d[i + 1]:
            add(d[:i] + d[i + 1] + d[i] + d[i + 2:], suf, 2.0, f'digits {i + 1}-{i + 2} swapped')
    return [(k, v[0], v[1]) for k, v in out.items()]


def candidates(g, full):
    base = re.sub(r'[a-z]+$', '', g)
    own = g if g in full else (base if base in full else None)
    c = []
    if own:
        mv, alts, _ = full[own]
        if mv:
            c.append((clean(mv), 0.0, own, 'key'))
        for a in alts[:4]:
            if clean(a) and clean(a) != clean(mv):
                c.append((clean(a), 0.7, own, 'key alternative'))
    for k, cost, how in variants(g, full):
        c.append((clean(full[k][0]), cost, k, how))
    seen, out = set(), []
    for v, cost, k, how in sorted(c, key=lambda x: x[1]):
        if (v, k) not in seen and v:
            seen.add((v, k))
            out.append((v, cost, k, how))
    return out


def solve(vals, open_idx, full, toks, m, lam=1.6, bonus=1.75, win=18, passes=2):
    """vals: list of current strings per token (open ones start as key value or ''). Returns {i: ranked list}."""
    cur = list(vals)
    ranked = {}
    for _ in range(passes):
        for i in open_idx:
            cands = candidates(toks[i], full)
            if not cands:
                ranked[i] = []
                continue
            left = ''.join(cur[max(0, i - 12):i])[-win:]
            right = ''.join(cur[i + 1:i + 13])[:win]
            sc = []
            for v, cost, k, how in cands:
                s = m.score(left + v + right) - m.score(left + right) * 0 + bonus * len(v) - lam * cost
                sc.append((s, v, cost, k, how))
            base = m.score(left + right)
            sc.sort(reverse=True)
            ranked[i] = [(s - base, v, cost, k, how) for s, v, cost, k, how in sc]
            cur[i] = sc[0][1]
    return ranked, cur


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('stem')
    ap.add_argument('--key', default='key_pass.tsv')
    ap.add_argument('--show', action='store_true')
    ap.add_argument('--control', action='store_true')
    ap.add_argument('--align')
    ap.add_argument('--lam', type=float, default=1.6)
    ap.add_argument('--exclude', default='p105', help='control: clear text left out of the LM (prefix of clear/*.txt)')
    ap.add_argument('--synthetic', type=float, default=0.0,
                    help='control: misread this share of the correctly keyed groups by one confusable digit, then recover')
    a = ap.parse_args()
    full = load_full(os.path.join(HERE, a.key))
    if a.control:
        return control(a, full, control_lm(a.exclude))
    m = lm.load('pl-1790', order=6, spaces=False)
    rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(HERE, 'reading', a.stem + '.tsv'), encoding='utf-8')
            if not l.startswith('#')]
    toks = [r[2] for r in rows]
    vals = [('' if r[4] in ('null', 'open') else clean(r[3])) for r in rows]
    open_idx = [int(r[0]) for r in rows if r[4] == 'open']
    for i in open_idx:  # start each open group at its key value (it may be right after all)
        c = candidates(toks[i], full)
        vals[i] = c[0][0] if c and c[0][1] == 0 else ''
    ranked, cur = solve(vals, open_idx, full, toks, m, lam=a.lam)
    with open(os.path.join(HERE, 'reading', a.stem + '.cand.tsv'), 'w', encoding='utf-8') as f:
        f.write('# index\tline\tgroup\tkey value\tbest candidates (value=group:how:score), score = LM gain over leaving it out\n')
        for i in open_idx:
            r = rows[i]
            best = ' | '.join(f'{v}={k}:{how}:{s:.1f}' for s, v, cost, k, how in ranked[i][:5])
            f.write(f'{i}\t{r[1]}\t{r[2]}\t{r[3]}\t{best}\n')
    if a.show:
        line, buf, i0 = None, [], 0
        os_ = set(open_idx)
        for i, r in enumerate(rows + [[str(len(rows)), None, '', '', '']]):
            if r[1] != line:
                if buf:
                    print(f'{line} [{i0}]: ' + ''.join(buf))
                line, buf, i0 = r[1], [], i
            if r[1] is None:
                break
            if i in os_:
                b = ranked[i][0] if ranked[i] else None
                buf.append('<' + (f'{b[1]}:{b[3]}' if b else '{' + r[2] + '}') + '>')
            else:
                buf.append(vals[i])


def control_lm(exclude):
    """pl-1790 rebuilt without the clear text of the held-out pair."""
    import glob
    from lang import corpora
    from lang.build_pl1790 import respell
    base = respell(corpora.text(['pl-gutenberg']))
    clear = []
    for f in sorted(glob.glob(os.path.join(HERE, 'clear', '*.txt'))):
        if os.path.basename(f).startswith(exclude):
            continue
        lines = [l for l in open(f, encoding='utf-8') if not l.startswith('#')]
        clear.append(re.sub(r'\[struck:[^\]]*\]|\[\?\]', ' ', ''.join(lines)))
    text = lm.norm(base + '\n' + '\n'.join(clear) * 3, 'modern', spaces=False)
    return lm.SparseLM.build(text, 6, lm.alphabet('modern', spaces=False))


def control(a, full, m):
    """Paired letter: open = tokens whose key value (key without this pair) differs from the aligned clear string."""
    toks, truth = [], []
    for line in open(os.path.join(HERE, a.align), encoding='utf-8'):
        if line.startswith('#') or ':' not in line:
            continue
        for t in line.split(':', 1)[1].split():
            g, _, s = t.partition('=')
            toks.append(g)
            truth.append('' if s == '-' else clean(s))
    vals, open_idx = [], []
    if a.synthetic:
        import random
        rnd = random.Random(1789)
        pairs = [tuple(p) for p in CONF]
        orig = list(toks)
        for i, (g, t) in enumerate(zip(toks, truth)):
            c = candidates(g, full)
            kv = c[0][0] if c and c[0][1] == 0 else ''
            vals.append(kv)
            if kv and kv == t and len(kv) >= 2 and rnd.random() < a.synthetic:
                d = re.match(r'\d+', g).group()
                spots = [(j, e) for j, ch in enumerate(d) for p in pairs if ch in p for e in p if e != ch and not (j == 0 and e == '0')]
                if not spots:
                    continue
                j, e = rnd.choice(spots)
                toks[i] = d[:j] + e + d[j + 1:] + g[len(d):]
                c2 = candidates(toks[i], full)
                vals[i] = c2[0][0] if c2 and c2[0][1] == 0 else ''
                open_idx.append(i)
        truth = [clean(full[o][0]) if o in full else t for o, t in zip(orig, truth)]
    else:
        for i, (g, t) in enumerate(zip(toks, truth)):
            c = candidates(g, full)
            kv = c[0][0] if c and c[0][1] == 0 else ''
            vals.append(kv)
            if t and kv != t and not (kv and (t.startswith(kv) or kv.startswith(t))):
                open_idx.append(i)
    ranked, cur = solve(vals, open_idx, full, toks, m, lam=a.lam)
    n = len(open_idx)
    hit = top3 = kept = keephit = 0
    for i in open_idx:
        t = truth[i]
        r = ranked[i]
        ok = lambda v: v == t or (len(v) >= 2 and (t.startswith(v) or v.startswith(t)))
        if r and ok(r[0][1]):
            hit += 1
        if any(ok(x[1]) for x in r[:3]):
            top3 += 1
        if r and r[0][2] > 0 and (len(r) == 1 or r[0][0] - r[1][0] > 2.0):
            kept += 1
            keephit += ok(r[0][1])
    print(f'control {a.stem}: {n} groups ' + ('misread on purpose' if a.synthetic else 'whose key value is not the aligned string'))
    print(f'  best candidate right: {hit} ({100 * hit / n:.1f}%); right among top 3: {top3} ({100 * top3 / n:.1f}%)')
    print(f'  emendations (best is a misreading variant, margin > 2): {kept}, right {keephit}')


if __name__ == '__main__':
    main()
