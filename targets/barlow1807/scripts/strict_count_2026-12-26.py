"""Headline of scripts/check_2026-12-26.py again without the uncertain changes: (a) without the rows marked "doubt" that change a number,
(b) without any row that changes a number. A word whose decode then no longer gives the reading counts as not read.
(c) The rule of README Conventions, 19 Nov 2026: a cipher word with a supplied letter is a hole, so only words that the key gives in full count.
usage (from targets/barlow1807): python scripts/strict_count_2026-12-26.py"""
import importlib.util, re
sp = importlib.util.spec_from_file_location('c', 'scripts/check_2026-12-26.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
R = m.rows
def count(skip):
    m.rows = lambda f: ([*c[:3], 'sub', c[4], c[4], *c[6:]] if '12-26' in f and c[3] == 'sub' and skip(c) else c for c in R(f))
    good = tot = 0
    for p in m.PAGES:
        it = m.load(p); rd = open(f'reading_2026-12-26/r{p}.txt', encoding='utf8').read().split(); cw = [v for k, v in it if k == 'C']; n = sum(k == 'P' for k, _ in it); good += n; tot += n
        for v, r in zip(cw, rd):
            if r == '-' or re.fullmatch(r'\[\d{4}\]', r): continue
            tot += 1; b = re.sub(r'\[[a-z]+\]', '', re.sub(r'\{([a-z?]*)>[a-z]*\}', r'\1', r)).replace('_', '')
            good += m.norm(b) == m.norm(m.decode(v)) and not re.search(r'\{[a-z?]+>[a-z]+\}', r)
    return f'{good}/{tot} = {100 * good / tot:.1f}%'
print('all rows:', count(lambda c: False)); print('(a) without the "doubt" number changes:', count(lambda c: c[-1] == 'doubt')); print('(b) without any number change:', count(lambda c: True))
W = [r for p in m.PAGES for r in open(f'reading_2026-12-26/r{p}.txt', encoding='utf8').read().split() if r != '-' and not re.fullmatch(r'\[\d{4}\]', r)]
x = sum(not re.search(r'[\[{]', r) for r in W); print(f'(c) cipher words given in full by the key, nothing supplied: {x}/{len(W)} = {100 * x / len(W):.1f}%')
