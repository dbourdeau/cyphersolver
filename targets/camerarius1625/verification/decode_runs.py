#!/usr/bin/env python3
"""Decode Camerarius number runs with the nineteenth-century table on Uppsala UB E 379 G (DECODE R5037, f. 1r).

Usage:
  python3 decode_runs.py test  runs_glossed.tsv     # agreement with the glosses written on the copies, plus shuffled keys
  python3 decode_runs.py decode runs_bare.tsv       # decode bare runs (no gloss column used)

Runs file: tab-separated, header row; columns record, page, run, numbers (comma-separated; '?' for an unread
number), gloss (glossed file only), context (the clear words around the run, optional).
Score (test): matched letters / gloss letters, by difflib alignment after folding j->i, v->u, w->u, ae/oe kept.
Pass mark (frozen in PLAN.md): pooled score >= 0.85 and above the maximum of 1000 shuffled keys.
Standard library only.
"""
import csv, difflib, random, sys, os

HERE = os.path.dirname(os.path.abspath(__file__))


def load_key(path=os.path.join(HERE, 'key_R5037.tsv')):
    with open(path) as f:
        return {int(r['number']): r['letter'] for r in csv.DictReader(f, delimiter='\t')}


def fold(s):
    s = s.lower()
    out = []
    for ch in s:
        if ch == 'j':
            ch = 'i'
        elif ch in 'vw':
            ch = 'u'
        if ch.isalpha():
            out.append(ch)
    return ''.join(out)


def decode(nums, key):
    out = []
    for t in nums.split(','):
        t = t.strip()
        if not t:
            continue
        try:
            out.append(key.get(int(t), '?'))
        except ValueError:
            out.append('?')
    return ''.join(out)


def score(dec, gloss):
    a, b = fold(dec), fold(gloss)
    m = sum(bl.size for bl in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks())
    return m, len(b)


def read(path):
    with open(path) as f:
        return list(csv.DictReader(f, delimiter='\t'))


def main():
    mode, path = sys.argv[1], sys.argv[2]
    key = load_key()
    rows = read(path)
    if mode == 'decode':
        for r in rows:
            print('\t'.join([r['record'], r['page'], r['run'], r['numbers'], decode(r['numbers'], key).replace('u', 'u')]))
        return
    tot_m = tot_n = 0
    for r in rows:
        d = decode(r['numbers'], key)
        m, n = score(d, r['gloss'])
        tot_m += m
        tot_n += n
        print('\t'.join([r['record'], r['page'], r['run'], d, r['gloss'], '%d/%d' % (m, n)]))
    real = tot_m / tot_n if tot_n else 0
    rng = random.Random(20261214)
    nums = sorted(key)
    letters = [key[n] for n in nums]
    null = []
    for _ in range(1000):
        rng.shuffle(letters)
        k2 = dict(zip(nums, letters))
        mm = nn = 0
        for r in rows:
            m, n = score(decode(r['numbers'], k2), r['gloss'])
            mm += m
            nn += n
        null.append(mm / nn)
    null.sort()
    print('RESULT pooled %.3f (%d/%d letters, %d runs); shuffled keys max %.3f p99 %.3f median %.3f; pass mark 0.85 and > max: %s'
          % (real, tot_m, tot_n, len(rows), null[-1], null[989], null[500], 'PASS' if real >= 0.85 and real > null[-1] else 'MISS'))


if __name__ == '__main__':
    main()
