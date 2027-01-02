#!/usr/bin/env python3
"""Compare both letters with the clear text of the register, word by word, and run a control for each.

python3 compare.py [--check]   writes comparison.txt: every place where the words differ
"""
import csv
import difflib
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import count as C
import decode as D
sys.path.remove(str(HERE))
RULES = [('ij', 'i'), ('y', 'i'), ('é', 'e'), ('ö', 'o'), ('ae', 'a'), ('aa', 'a'), ('ee', 'e'), ('oo', 'o'), ('cht', 'gt'), ('z', 's')]


def norm(w):
    w = re.sub(r'[^a-zéö]', '', w.lower())
    for a, b in RULES:
        w = w.replace(a, b)
    return w


TEXT = {C.AUG: ('clear_text.txt', [('147L.16', '147L.28'), ('148R.01', '148R.10')]),
        C.MAR: ('clear_text_march.txt', [('99L.29', '99L.36'), ('99R.01', '99R.30')])}


def clear(doc):
    name, parts = TEXT[doc]
    t = [x.split(': ', 1) for x in (HERE / name).read_text(encoding='utf-8').splitlines() if x[0] != '#']
    t = ' '.join(b for a, b in t if any(p <= a <= q for p, q in parts)) + ' '
    if doc == C.MAR:    # words broken at the line end, and the article written together with the next word
        for a, b in [(', ten, en onder', 'ten, en onder'), ('overge, geeven', 'overgegeven'), ('ge, concludeert', 'geconcludeert'), ('pro, jecten', 'projecten'),
                     ('verschaff,,', 'verschaffen'), ('continua, tie', 'continuatie'), ('preoccu, patie', 'preoccupatie'), ("d'", "d' "), ("'t", 't')]:
            t = t.replace(a, b)
    return [w for w in t.replace("d'een", "d' een").split() if norm(w)]


def same(a, b):
    a, b = [norm(x) for x in a], [norm(x) for x in b]
    dp = [0] * (len(b) + 1)
    for x in a:
        prev = 0
        for j, y in enumerate(b, 1):
            prev, dp[j] = dp[j], prev + 1 if x == y else max(dp[j], dp[j - 1])
    return dp[-1]


def compare(doc):
    cl = clear(doc)
    written, right = [], []
    for kind, value, slip, _ in C.counted(doc):
        if kind != 'word':    # torn away, or part of the word lost
            right += ['*'] * (value if kind == 'gap' else len(value.split()))
            continue
        written += value.split()
        if slip is None:
            right += value.split()
        elif slip['meant_value'] != 'table switch':
            right += [f'[{x}]' for x in slip['meant_value'].split()]
    sm = difflib.SequenceMatcher(None, [norm(x) for x in right], [norm(x) for x in cl], autojunk=False)
    out = [f"{' '.join(right[i:j]) or '-'}\t{' '.join(cl[k:l]) or '-'}" for op, i, j, k, l in sm.get_opcodes() if op != 'equal']
    a, b = same(written, cl), same(right, cl)
    # control: shuffle the values of the word list among the numbers used; the letter tables stay
    key = D.load_key()
    pool = [k for k in key if k[1] == 'code book' and key[k] != 'table switch']
    rng, null = random.Random(1753), []
    real = D.load_key
    for _ in range(500):
        v = [key[k] for k in pool]
        rng.shuffle(v)
        fake = dict(key, **{})
        fake.update(zip(pool, v))
        D.load_key = lambda: fake
        null.append(same([x for kind, val, _, _ in C.counted(doc) if kind == 'word' for x in val.split()], cl))
    D.load_key = real
    print(f'{doc}: clear text: {len(cl)} words; in the same order in the cipher as written: {a}; with the slips put right: {b}')
    print(f'  500 shuffled word lists: mean {sum(null) / 500:.1f}, most {max(null)}')
    return out


def main():
    out = ['# cipher (slips put right, in brackets) against the clear text; spelling put on one footing first; only the differences; * is a torn word']
    for doc in (C.AUG, C.MAR):
        out += [f'# {doc}', 'cipher\tclear text'] + compare(doc)
    txt = '\n'.join(out) + '\n'
    dest = HERE / 'comparison.txt'
    if '--check' in sys.argv:
        assert dest.read_text(encoding='utf-8') == txt
        print('OK compare')
    else:
        dest.write_text(txt, encoding='utf-8')


if __name__ == '__main__':
    main()
