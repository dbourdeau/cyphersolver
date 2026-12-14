"""alpha_audit.py: alphabetical audit of a Zablocki key TSV (one-part code, wrapped alphabetical order).

Written 3 Dec 2026 by an AI agent (scorer side job). Not checked by a person. Run with python3 -I.
Usage: python3 -I alpha_audit.py KEY.tsv OUT_PREFIX [--wrap 1790] [--seed 20261112] [--shuffles 2000]

What it does
 1. Order model (ADVICE.md A1, measured on key v6): the code is one-part and alphabetical with a wrapped start:
    A-G run from about 1806 to about 3334, then H-Y run from about 22 to 1776 (Z- at 1778). Code order is turned
    into alphabetical order by rank = n - WRAP for n >= WRAP, else n + 10000 (WRAP default 1790).
    Stops, paragraph marks and codes whose value does not start with a letter (numerals) are left out.
    Values are compared in French alphabetical order as used here: lower case, accents stripped, hyphens,
    apostrophes and underscores removed ('-ence' sorts as 'ence', 'de_la' as 'dela').
 2. Neighbour count (the adviser's check): bare-number S/P codes sorted by rank; adjacent pairs in alphabetical
    order; same count with values shuffled (random.Random(seed), N shuffles): mean and maximum.
 3. Out of bracket: the longest non-decreasing run (LIS) of values in rank order over bare-number S/P codes.
    A code that is in NO maximum LIS is out of place. Its bracket = the nearest codes before and after it that belong
    to the reconstructed maximum LIS. Proposed move: drop to T (A14c build step). Candidate readings: codes one digit
    away (3<->5 first, then any other single digit) whose rank falls inside the bracket where the value would fit.
    Lettered codes (2770a) are checked against the same bracket and listed with the note 'lettered' (the letter can
    change the reading, so they are reported, not proposed for a move).
 4. 3/5 twins: pairs of codes in the key that differ only by one 3<->5 digit (same letter). Those with the same
    normalised value are listed with a proposal: merge into the form seen on the 1791 pages (pairs) only when one
    form is seen only on the 1789 pages (v5) and the other on the 1791 pages; otherwise hold.
Outputs: OUT_PREFIX.tsv (proposed moves) and OUT_PREFIX_summary.txt.
"""
import argparse
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zcommon import PUNCT, norm_text, read_key  # noqa: E402


def split_code(c):
    n = int(''.join(ch for ch in c if ch.isdigit()))
    letter = ''.join(ch for ch in c if ch.isalpha())
    return n, letter


def rank(n, wrap):
    return n - wrap if n >= wrap else n + 10000


VOWELS = set('aeiouy')


def is_syllable(k):
    """Head-of-letter syllable: one or two letters (a, de, en, je), or consonant-consonant-vowel (cha, dra, tre, que)."""
    if len(k) <= 2:
        return True
    if len(k) == 3 and k[0] not in VOWELS and k[2] in VOWELS and (k[1] not in VOWELS or k[:2] == 'qu'):
        return True
    return False


SORT_MODE = {'mode': 'plain'}


def sort_key(v, mode=None):
    """plain: French alphabetical order of the normalised value.
    syll: each initial letter opens with a block of syllables (shorter first, then alphabetical), then words.
    syll_ij: as syll with I and J one letter. syll_ij_uv: as syll_ij with U and V one letter."""
    mode = mode or SORT_MODE['mode']
    k = norm_text(v)
    if mode == 'plain' or not k:
        return k
    if 'ij' in mode:
        k = k.replace('j', 'i')
    if 'uv' in mode:
        k = k.replace('v', 'u')
    if is_syllable(k):
        return k[0] + '0' + str(len(k)) + k
    return k[0] + '1' + k


def lis_membership(keys):
    """keys in rank order. Returns (L, f, g, one LIS index list). f[i]=longest non-decreasing ending at i, g[i]=starting at i."""
    n = len(keys)
    f = [1] * n
    prev = [-1] * n
    for i in range(n):
        for j in range(i):
            if keys[j] <= keys[i] and f[j] + 1 > f[i]:
                f[i] = f[j] + 1
                prev[i] = j
    g = [1] * n
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if keys[i] <= keys[j] and g[j] + 1 > g[i]:
                g[i] = g[j] + 1
    L = max(f) if f else 0
    end = max(range(n), key=lambda i: f[i]) if n else -1
    path = []
    while end != -1:
        path.append(end)
        end = prev[end]
    return L, f, g, path[::-1]


def digit_variants(n, only35):
    s = str(n)
    out = []
    for i, ch in enumerate(s):
        if only35:
            if ch in '35':
                out.append(int(s[:i] + ('5' if ch == '3' else '3') + s[i + 1:]))
        else:
            for d in '0123456789':
                if d != ch and not (ch in '35' and d in '35'):
                    t = s[:i] + d + s[i + 1:]
                    if t[0] != '0':
                        out.append(int(t))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('key')
    ap.add_argument('out_prefix')
    ap.add_argument('--wrap', type=int, default=1790)
    ap.add_argument('--seed', type=int, default=20261112)
    ap.add_argument('--shuffles', type=int, default=2000)
    ap.add_argument('--mode', default='auto', help="plain | syll | syll_ij | syll_ij_uv | auto (the mode with the longest run)")
    a = ap.parse_args()
    key = read_key(a.key)

    def usable(c, r):
        if c in PUNCT or r['status'] not in ('S', 'P'):
            return False
        k = sort_key(r['value'])
        return bool(k) and k[0].isalpha()

    sp = [(c, r) for c, r in key.items() if usable(c, r)]
    bare = sorted([(c, r) for c, r in sp if not split_code(c)[1]], key=lambda x: rank(split_code(x[0])[0], a.wrap))
    lettered = [(c, r) for c, r in sp if split_code(c)[1]]
    S = []
    S.append('key: %s   wrap at %d' % (a.key, a.wrap))
    # 2. neighbour count, plain alphabetical order (the adviser's check)
    keys = [sort_key(r['value'], 'plain') for c, r in bare]
    adj = sum(1 for i in range(len(keys) - 1) if keys[i] <= keys[i + 1])
    rng = random.Random(a.seed)
    sh = []
    for _ in range(a.shuffles):
        k2 = list(keys)
        rng.shuffle(k2)
        sh.append(sum(1 for i in range(len(k2) - 1) if k2[i] <= k2[i + 1]))
    S.append('S/P codes with a bare number and a letter value: %d; adjacent pairs in alphabetical order: %d of %d; '
             'shuffled %d times (seed %d): mean %.1f, maximum %d' % (len(bare), adj, len(keys) - 1, a.shuffles, a.seed,
                                                                     sum(sh) / len(sh), max(sh)))
    # 3. LIS: choose the order model
    modes = ['plain', 'syll', 'syll_ij', 'syll_ij_uv']
    lens = {m: lis_membership([sort_key(r['value'], m) for c, r in bare])[0] for m in modes}
    S.append('order models, longest alphabetical run over the bare S/P codes: ' +
             ', '.join('%s %d' % (m, lens[m]) for m in modes))
    mode = max(modes, key=lambda m: (lens[m], -modes.index(m))) if a.mode == 'auto' else a.mode
    SORT_MODE['mode'] = mode
    S.append('order model used: %s' % mode)
    out_by_mode = {}
    for m in modes:
        km = [sort_key(r['value'], m) for c, r in bare]
        Lm, fm, gm, _ = lis_membership(km)
        out_by_mode[m] = {bare[i][0] for i in range(len(km)) if fm[i] + gm[i] - 1 != Lm}
    keys = [sort_key(r['value']) for c, r in bare]
    L, f, g, path = lis_membership(keys)
    in_some = [f[i] + g[i] - 1 == L for i in range(len(keys))]
    path_set = set(path)
    ranks = [rank(split_code(c)[0], a.wrap) for c, r in bare]
    S.append('longest alphabetical run (LIS) over the %d bare S/P codes: %d; codes in no maximum run (out of place): %d'
             % (len(keys), L, in_some.count(False)))
    ref = [(ranks[i], keys[i], bare[i][0], bare[i][1]['value']) for i in path]
    rank_to_code = {rank(split_code(c)[0], a.wrap): c for c in key if not split_code(c)[1]}

    def bracket_at(rk):
        lo = hi = None
        for x in ref:
            if x[0] < rk:
                lo = x
            elif x[0] > rk and hi is None:
                hi = x
        return lo, hi

    def fit_interval(k):
        lo = None
        hi = None
        for x in ref:
            if x[1] <= k:
                lo = x
        for x in ref:
            if x[1] >= k and (lo is None or x[0] > lo[0]):
                hi = x
                break
        return lo, hi

    def candidates(n, k):
        lo, hi = fit_interval(k)
        lor = lo[0] if lo else -10 ** 9
        hir = hi[0] if hi else 10 ** 9
        out = []
        for only35 in (True, False):
            for m in digit_variants(n, only35):
                rm = rank(m, a.wrap)
                if lor < rm < hir and m not in PUNCT:
                    taken = key.get(str(m))
                    out.append('%d%s%s' % (m, '(3/5)' if only35 else '',
                                           '[in key: %s/%s]' % (taken['value'], taken['status']) if taken else ''))
        return out, lo, hi

    rows = []
    for i, (c, r) in enumerate(bare):
        if in_some[i]:
            continue
        n, _ = split_code(c)
        lo, hi = bracket_at(ranks[i])
        cands, flo, fhi = candidates(n, keys[i])
        rows.append(['out_of_bracket', c, r['value'], r['status'], r.get('seen_in', ''),
                     lo[2] if lo else '', lo[3] if lo else '', hi[2] if hi else '', hi[3] if hi else '',
                     'drop to T (A14c); check the group reading',
                     ' '.join(cands[:6]),
                     'value fits between %s (%s) and %s (%s); out of place under %s' % (
                         flo[2] if flo else 'start', flo[3] if flo else '', fhi[2] if fhi else 'end', fhi[3] if fhi else '',
                         ('ALL order models' if all(c in out_by_mode[m] for m in modes) else
                          'models ' + ','.join(m for m in modes if c in out_by_mode[m]) + ' only (model-dependent)'))])
    for c, r in sorted(lettered, key=lambda x: rank(split_code(x[0])[0], a.wrap)):
        n, _ = split_code(c)
        k = sort_key(r['value'])
        lo, hi = bracket_at(rank(n, a.wrap))
        ok = (lo is None or lo[1] <= k) and (hi is None or k <= hi[1])
        if not ok:
            rows.append(['out_of_bracket_lettered', c, r['value'], r['status'], r.get('seen_in', ''),
                         lo[2] if lo else '', lo[3] if lo else '', hi[2] if hi else '', hi[3] if hi else '',
                         'report only (lettered: the letter may change the reading)', '', ''])
    # 4. 3/5 twins
    codes = list(key)
    cset = set(codes)
    twins = []
    for c in codes:
        n, let = split_code(c)
        for m in digit_variants(n, True):
            c2 = '%d%s' % (m, let)
            if c2 in cset and c < c2 and m != n:
                twins.append((c, c2))
    twins = sorted(set(twins), key=lambda p: split_code(p[0])[0])
    same = []
    for c1, c2 in twins:
        r1, r2 = key[c1], key[c2]
        v1, v2 = norm_text(r1['value']), norm_text(r2['value'])
        if v1 and v1 == v2 and r1['value'] != '?' and r1['status'] != 'N' and r2['status'] != 'N':
            same.append((c1, c2))

            def fits(c, r):
                n, _ = split_code(c)
                lo, hi = bracket_at(rank(n, a.wrap))
                k = sort_key(r['value'])
                return (lo is None or lo[1] <= k) and (hi is None or k <= hi[1])
            s1, s2 = r1.get('seen_in', ''), r2.get('seen_in', '')
            if s1 == 'v5' and 'pairs' in s2:
                prop = 'merge %s into %s (1791-hand form); %s seen only on 1789 pages' % (c1, c2, c1)
            elif s2 == 'v5' and 'pairs' in s1:
                prop = 'merge %s into %s (1791-hand form); %s seen only on 1789 pages' % (c2, c1, c2)
            else:
                prop = 'hold: no 1791-hand evidence to choose'
            note = 'alphabetical fit: %s %s, %s %s' % (c1, 'in bracket' if fits(c1, r1) else 'OUT', c2,
                                                      'in bracket' if fits(c2, r2) else 'OUT')
            rows.append(['twin_3_5_same_value', '%s/%s' % (c1, c2), r1['value'], '%s/%s' % (r1['status'], r2['status']),
                         '%s/%s' % (s1, s2), '', '', '', '', prop, '', note])
    S.append('3/5 twin pairs in the key (codes differing only by one 3<->5 digit, same letter): %d; with the same value: %d'
             % (len(twins), len(same)))
    S.append('  same value: ' + ', '.join('%s/%s %s' % (x, y, key[x]['value']) for x, y in same))
    n_oob = sum(1 for r in rows if r[0] == 'out_of_bracket')
    n_oobl = sum(1 for r in rows if r[0] == 'out_of_bracket_lettered')
    S.append('rows in the moves table: %d out of bracket (bare), %d lettered out of bracket (report only), %d twins with one value'
             % (n_oob, n_oobl, len(same)))
    with open(a.out_prefix + '.tsv', 'w', encoding='utf-8') as fo:
        fo.write('# alpha_audit.py on %s (wrap %d). Proposed moves only: nothing in the key is changed by this script.\n' % (a.key, a.wrap))
        fo.write('issue\tcode\tvalue\tstatus\tseen_in\tbracket_lo_code\tbracket_lo_value\tbracket_hi_code\tbracket_hi_value\tproposal\tcandidate_codes\tnote\n')
        for r in rows:
            fo.write('\t'.join(str(x) for x in r) + '\n')
    with open(a.out_prefix + '_summary.txt', 'w', encoding='utf-8') as fo:
        fo.write('\n'.join(S) + '\n')
    print('\n'.join(S))


if __name__ == '__main__':
    main()
