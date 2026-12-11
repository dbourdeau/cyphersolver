"""build_key_loo.py: RE-IMPLEMENTATION of the key v6 build rule, for leave-one-despatch-out dry runs.

Written 3 Dec 2026 by an AI agent (scorer side job). Not checked by a person.
scripts/build_v6.py was NOT opened (outside the files this job may read). The rule below was re-derived from
key/key_v6_report.txt, the key_v6.tsv header and the evidence column, and is accepted only because it reproduces
key_v6.tsv exactly when fed all three sources (python3 -I build_key_loo.py --verify).

Rule as re-implemented:
 - Tokens used for values: conf S, P or T with a value other than '?', group not unsure ('?' after the group).
   Left out (as in the report's token counts): conf N, conf X, value '?', unsure groups.
 - Tokens flagged [sub] in key_v6 evidence (v5 subscript readings, from subscripts_v2.tsv, which this job may not
   read; the flag is taken from the evidence column of key_v6.tsv) are used ONLY when the code has no other usable token.
 - Values agree when equal after lower-casing, stripping accents and removing hyphens.
 - Score of a value = sum over its tokens of weight (S 3, P 2, T 1) plus 1 for each token from the 1791 pairs.
   Highest score wins; ties go to the value seen first (v5 file order, then pairs file order).
   The value written is the first token's spelling in that group.
 - Status: S if the winning value has two or more tokens and at least one has conf S; P if two or more tokens and
   none S; T if one token; N if the code was seen but no usable token.
Output: a key TSV with the same columns as key_v6.tsv (other_values, evidence kept short).
"""
import argparse
import sys
import os
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zcommon import parse_align, read_key, strip_accents  # noqa: E402

ZB = '<workdir>/zablocki1780/'
W = {'S': 3, 'P': 2, 'T': 1}


def vnorm(v):
    return strip_accents(v.lower()).replace('-', '')


def sub_contexts(key_v6_path):
    subs = set()
    for row in read_key(key_v6_path).values():
        for e in row['evidence'].split(' ; '):
            if '[sub]' in e:
                subs.add(e.split('[')[0])
    return subs


def build(tokens, subs):
    by = defaultdict(list)
    order = []
    for t in tokens:
        if t['unsure']:
            continue
        if t['code'] not in by:
            order.append(t['code'])
        by[t['code']].append(t)
    key = {}
    for code in order:
        toks = by[code]
        us = [t for t in toks if t['conf'] in W and t['value'] != '?']
        main = [t for t in us if t['ctx'] not in subs]
        if not us:
            key[code] = ('?', 'N', len(toks), '', toks)
            continue
        if not main:
            key[code] = (us[0]['value'], 'T', len(toks), '', toks)
            continue
        g = defaultdict(list)
        gorder = []
        for t in main:
            k = vnorm(t['value'])
            if k not in g:
                gorder.append(k)
            g[k].append(t)

        def sc(k):
            return sum(W[t['conf']] + (1 if t['source'] == 'pairs' else 0) for t in g[k])
        best = max(gorder, key=sc)  # max() keeps the first of equal scores
        L = g[best]
        st = 'T' if len(L) < 2 else ('S' if any(t['conf'] == 'S' for t in L) else 'P')
        others = '|'.join(k for k in gorder if k != best)
        key[code] = (L[0]['value'], st, len(toks), others, toks)
    return key


def write_key(key, path, note):
    with open(path, 'w', encoding='utf-8') as f:
        f.write('# %s\n' % note)
        f.write('# Built by build_key_loo.py (re-implementation of the key v6 rule; see its docstring).\n')
        f.write('code\tvalue\tstatus\tn_seen\tother_values\tsource\tseen_in\tevidence\n')
        for code, (v, st, n, oth, toks) in key.items():
            srcs = sorted(set(t['source'] for t in toks))
            seen = 'pairs+v5' if len(srcs) == 2 else srcs[0]
            ev = ' ; '.join('%s[%s/%s]' % (t['ctx'], t['value'], t['conf']) for t in toks)
            f.write('%s\t%s\t%s\t%d\t%s\town\t%s\t%s\n' % (code, v, st, n, oth, seen, ev))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--verify', action='store_true', help='build from v5 + all pairs and compare with key_v6.tsv')
    ap.add_argument('--pairs', nargs='*', default=None, help='despatch numbers from align_v6_pairs.txt to include')
    ap.add_argument('--out', help='output key TSV')
    a = ap.parse_args()
    subs = sub_contexts(ZB + 'key/key_v6.tsv')
    v5 = parse_align(ZB + 'transcription/align_A_v5.txt', 'v5')
    pr = parse_align(ZB + 'transcription/align_v6_pairs.txt', 'pairs')
    if a.verify:
        key = build(v5 + pr, subs)
        ref = read_key(ZB + 'key/key_v6.tsv')
        diffs = []
        for code in sorted(set(ref) | set(key), key=lambda c: (int(''.join(ch for ch in c if ch.isdigit())), c)):
            r = ref.get(code)
            k = key.get(code)
            if r is None or k is None:
                diffs.append((code, 'missing', r and r['value'], k and k[0]))
                continue
            if r['status'] != k[1] or vnorm(r['value']) != vnorm(k[0]) or r['value'] != k[0]:
                diffs.append((code, r['value'], r['status'], k[0], k[1]))
        from collections import Counter
        print('codes rebuilt %d, key_v6 %d, status counts rebuilt %s' % (len(key), len(ref), dict(Counter(v[1] for v in key.values()))))
        print('differences (value spelling or status) %d' % len(diffs))
        for d in diffs:
            print('  ', d)
        return 0 if not diffs else 1
    sel = [t for t in pr if t['unit'] in set(a.pairs or [])]
    key = build(v5 + sel, subs)
    write_key(key, a.out, 'LOO key: v5 + pairs %s. Dry run on training data only.' % ','.join(a.pairs or []))
    from collections import Counter
    print('%s: %d codes %s' % (a.out, len(key), dict(Counter(v[1] for v in key.values()))))
    return 0


if __name__ == '__main__':
    sys.exit(main())
