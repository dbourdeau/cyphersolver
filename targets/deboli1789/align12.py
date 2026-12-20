"""Rebuild the key on the eleven aligned pairs plus the 15 May 1789 pair (c046/p039), cut in two (19 Dec 2026).

The 15 May cipher (1,441 groups) carries only part of its clear letter: decoded with key_pass.tsv, its first part
matches clear letters 0-2,440 ("Gdym na wczorayszey konferencyi ... odpowiedział mi, że ..."), its second part clear
letters from about 7,650 to the end ("... może tak mówić w oczy WKMci, a za oczy ..."); the middle of the clear letter
(about 5,200 letters) has no cipher. The cut is found here by locating the decoded text in the clear text, and each half
is aligned as its own pair with align.align. Same passes, anchor rule and order check as align.py main().

usage: python align12.py [--out key_12.tsv] [--leave c106_1789-12-18] [--no046]   (--leave drops one pair, for a held-out key)
"""
import argparse, collections, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import align as A  # noqa: E402
from decode import load_key  # noqa: E402

PAIRS = [('c001_1789-01-06', 'p002_1789-01-06'), ('c041_1789-05-01', 'p035_1789-05-01'),
         ('c045_1789-05-12', 'p038_1789-05-12'), ('c101_1789-12-04', 'p100_1789-12-04'),
         ('c102_1789-12-08', 'p101_1789-12-08'), ('c103_1789-12-11', 'p102_1789-12-11'),
         ('c105_1789-12-15', 'p103_1789-12-15'), ('c106_1789-12-18', 'p105_1789-12-18'),
         ('c107_1789-12-22', 'p417-114_1789-12-22'), ('c108_1789-12-25', 'p417-115_1789-12-25'),
         ('c109_1789-12-29', 'p417-116_1789-12-29')]


def split046(key):
    toks = A.read_cipher(os.path.join(HERE, 'transcription', 'c046_1789-05-15.txt'))
    text = A.read_clear(os.path.join(HERE, 'clear', 'p039_1789-05-15.txt'))
    vals = [key.get(v, key.get(v.rstrip('abcez'), '?')) for v, _, _ in toks]
    # last token whose decoded 10 letters still sit in the first part of the clear text, first one in the last part
    pos, p = [], 0
    for v in vals:
        pos.append(p)
        p += len(v)
    s = ''.join(vals)
    h1, h2 = [], []
    for i, q in enumerate(pos):
        w = s[q:q + 10]
        if '?' in w or len(w) < 10:
            continue
        f = text.find(w)
        if 0 <= f < 3000:
            h1.append((i, f))
        elif f >= 6000:
            h2.append((i, f))
    first2 = min(i for i, f in h2)
    h1 = [(i, f) for i, f in h1 if i < first2]
    last1 = max(h1)[0]
    mid = (last1 + first2) // 2 + 1
    c1 = max(f for i, f in h1) + 80
    c2 = dict(h2)[first2] - 80
    print(f'c046 cut at token {mid} of {len(toks)}; clear 0-{c1} and {c2}-{len(text)}', file=sys.stderr)
    return [(toks[:mid], text[:c1]), (toks[mid:], text[c2:])]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='key_12.tsv')
    ap.add_argument('--leave', default='')
    ap.add_argument('--iters', type=int, default=6)
    ap.add_argument('--no046', action='store_true', help='leave the 15 May pair out (the eleven pairs only)')
    ap.add_argument('--boundary', type=int, default=1860)
    a = ap.parse_args()
    key0 = load_key(os.path.join(HERE, 'key_pass.tsv'))
    pairs = [(A.read_cipher(os.path.join(HERE, 'transcription', c + '.txt')),
              A.read_clear(os.path.join(HERE, 'clear', p + '.txt'))) for c, p in PAIRS if c != a.leave]
    if not a.no046:
        pairs += split046(key0)
    seed = dict(A.SEED)
    for line in open(os.path.join(HERE, 'seed.tsv'), encoding='utf-8'):
        p = line.rstrip('\n').split('\t')
        if len(p) >= 2 and p[0] and not p[0].startswith('#') and p[1] != '?':
            seed[p[0]] = p[1]
    anchors = dict(seed)
    for it in range(a.iters):
        order = A.Order(anchors, a.boundary)
        seen = collections.defaultdict(collections.Counter)
        tot = 0
        for toks, text in pairs:
            c, out, left = A.align(toks, text, order)
            tot += c
            for (v, loc, unsure), s in out:
                seen[v][s] += 1
        new = dict(seed)
        for v, cnt in seen.items():
            s, k = cnt.most_common(1)[0]
            if s and k >= 2 and k / sum(cnt.values()) >= 0.6:
                new[v] = s
            elif cnt[''] >= 5 and cnt[''] / sum(cnt.values()) >= 0.2 and max((y for x, y in cnt.items() if x), default=0) <= 3:
                new[v] = ''
        for hi in (False, True):
            run = sorted((A.num(v), v, s) for v, s in new.items() if (A.num(v) >= a.boundary) == hi and v not in seed and s)
            for idx, (n, v, s) in enumerate(run):
                prev = run[:idx][-2:]
                nxt = run[idx + 1:idx + 3]
                bad = sum(1 for _, _, p in prev if p > s) + sum(1 for _, _, q in nxt if q < s and not s.startswith(q))
                if bad >= 3:
                    new.pop(v, None)
        print(f'pass {it}: cost {tot:.0f}, anchors {len(anchors)} -> {len(new)}', file=sys.stderr)
        if new == anchors:
            break
        anchors = new
    with open(os.path.join(HERE, a.out), 'w', encoding='utf-8') as f:
        f.write('# group\tvalue\tcount\talternatives\n')
        for v in sorted(seen, key=lambda v: (A.num(v), v)):
            cnt = seen[v]
            s, k = cnt.most_common(1)[0]
            f.write(f'{v}\t{s}\t{k}/{sum(cnt.values())}\t{" ".join(f"{x or "-"}:{y}" for x, y in cnt.most_common()[1:])}\n')


if __name__ == '__main__':
    main()
