#!/usr/bin/env python3
"""Test of the State Department code sheet (NARA M97 roll 13 frames 1056-1057, upstream
targets/morris1813/beling/key/codebook_M97_13_transcription.csv, unchanged) against the clerk's
decipherment of John Quincy Adams's No. 55 (22 June 1811), per ../TEST_PLAN.md.

    python3 run_test.py > TEST_RESULT.txt   (from this folder; the key path defaults to the upstream sheet)

Standard library only. Part 1 (verdict): frame 0103 block 2 + 0104 left vs clerk_block2.txt, the seven
target groups on 0104L line 8 removed. Part 2 (supporting): 0103 block 1 vs clerk_block1.txt.
Detail per number goes to TEST_DETAIL_part{1,2}_{A,B}.tsv."""
import csv, difflib, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = HERE
SEED, NCTRL, MARK, TOL, MIN1 = 20261123, 1000, 0.85, 0.40, 60
AFTER_MATCH, AFTER_MISS, AFTER_HOLE = 2, 14, 30


def norm(s):
    return re.sub(r'[^a-z]', '', s.lower()).replace('j', 'i').replace('v', 'u')


def load_key(path):
    key = {}
    for r in csv.DictReader(open(path, encoding='utf8')):
        rd = r['reading'].strip()
        if not rd or rd == '[blank]':
            continue
        m = re.search(r'\[([^\]]*)\]', rd)
        if m:
            alts = [a.strip('?') for a in m.group(1).split('/')]
            vs = [norm(rd[:m.start()] + a + rd[m.end():]) for a in alts]
        else:
            vs = [norm(rd)]
        key[int(r['code_number'])] = [v for v in vs if v]
    return key


def parse(path):
    """-> {label: [token dict]} ; token: kind num/word/hole, cands, doubt."""
    out = {}
    for line in open(path, encoding='utf8'):
        if line.startswith('#'):
            if 'Notes' in line:
                break
            continue
        m = re.match(r'(0103B[12]|0104L) (L\d+):\s*(.*)', line)
        if not m:
            continue
        toks = []
        for t in m.group(3).split():
            if t in ('—', '-', '–'):
                continue
            if t == 'GAP' or t == '[?]' or re.fullmatch(r'[\dx]+[\^+_]*\??', t) and 'x' in t:
                toks.append({'kind': 'hole', 'raw': t})
                continue
            core = t.replace('^', '').replace('+', '').replace('_', '')
            if re.fullmatch(r'[A-Za-z]+\??', core):
                toks.append({'kind': 'word', 'raw': t, 'word': norm(core), 'doubt': True})
                continue
            parts = [p for p in core.replace('?', '').split('/') if p]
            if all(p.isdigit() for p in parts) and parts:
                toks.append({'kind': 'num', 'raw': t, 'cands': [int(p) for p in parts],
                             'doubt': ('?' in t or '/' in t)})
            else:
                toks.append({'kind': 'hole', 'raw': t})
        out[f'{m.group(1)} {m.group(2)}'] = toks
    return out


def stream(tr, block):
    labels = [k for k in tr if k.startswith(block)]
    labels.sort(key=lambda k: int(k.split('L')[-1]))
    return labels


def scored_flags(trA, trB, labels):
    """Per label, mark tokens of A and B scored where same number in same place, neither doubtful."""
    for lab in labels:
        a, b = trA.get(lab, []), trB.get(lab, [])
        ka = [str(t['cands'][0]) if t['kind'] == 'num' else '#' for t in a]
        kb = [str(t['cands'][0]) if t['kind'] == 'num' else '#' for t in b]
        for t in a + b:
            t['scored'] = False
        sm = difflib.SequenceMatcher(None, ka, kb, autojunk=False)
        for blk in sm.get_matching_blocks():
            for i in range(blk.size):
                ta, tb = a[blk.a + i], b[blk.b + i]
                if ta['kind'] == 'num' and tb['kind'] == 'num' and not ta['doubt'] and not tb['doubt'] \
                        and ta['cands'][0] == tb['cands'][0]:
                    ta['scored'] = tb['scored'] = True


def _occ(letters, r, cache={}):
    k = (letters, r)
    if k not in cache:
        out, i = [], letters.find(r)
        while i >= 0:
            out.append(i)
            i = letters.find(r, i + 1)
        cache[k] = out
    return cache[k]


def _winmax(arr, limit):
    """out[q] = max(arr[q-limit..q])"""
    from collections import deque
    out, dq = [0] * len(arr), deque()
    for q, v in enumerate(arr):
        while dq and arr[dq[-1]] <= v:
            dq.pop()
        dq.append(q)
        if dq[0] < q - limit:
            dq.popleft()
        out[q] = arr[dq[0]]
    return out


def _reads(t, key):
    if t['kind'] == 'num':
        rs = set()
        for c in t['cands']:
            rs.update(key.get(c, []))
        return rs, AFTER_MISS, 1
    if t['kind'] == 'word':
        return {t['word']}, AFTER_MISS, 0
    return set(), AFTER_HOLE, 0


def align(tokens, letters, key, want=True):
    """Monotone alignment maximising matched numbers with bounded skipping (free leading skip).
    Returns (best count, set of matched token indices or None)."""
    L = len(letters)
    prev = [0] * (L + 1)
    hist = []
    for t in tokens:
        reads, limit, gain = _reads(t, key)
        new = _winmax(prev, limit)
        for r in reads:
            if not r:
                continue
            for p in _occ(letters, r):
                v = prev[p]
                if v < 0:
                    continue
                q = p + len(r)
                for s in range(AFTER_MATCH + 1):
                    if q + s <= L and v + gain > new[q + s]:
                        new[q + s] = v + gain
        if want:
            hist.append(prev)
        prev = new
    best = max(prev)
    if not want:
        return best, None
    q = prev.index(best)
    matched, cur = set(), prev
    for i in range(len(tokens) - 1, -1, -1):
        t, pv, v = tokens[i], hist[i], cur[q]
        reads, limit, gain = _reads(t, key)
        found = None
        for r in sorted(reads):
            for s in range(AFTER_MATCH + 1):
                p = q - s - len(r)
                if r and p >= 0 and letters.startswith(r, p) and pv[p] + gain == v:
                    found = p
                    break
            if found is not None:
                break
        if found is not None and gain:
            matched.add(i)
            q = found
        elif found is not None:
            q = found
        else:
            q = next(p for p in range(q, max(-1, q - limit - 1), -1) if pv[p] == v)
        cur = pv
    return best, matched


def clerk_segments(path):
    txt = ''.join(l for l in open(path, encoding='utf8') if not l.startswith('#'))
    txt = re.sub(r'[\[\]]', '', txt)
    return [norm(s) for s in txt.split('GAP')]


def build(tr, block_spec):
    """Number stream as list of segments of tokens. block_spec: list of (labels, gutter_hole)."""
    segs, cur = [], []
    for labels, gutter in block_spec:
        for lab in labels:
            toks = tr.get(lab, [])
            for t in toks:
                if t.get('target'):
                    if cur:
                        segs.append(cur)
                    cur = []
                    segs.append(None)  # break
                    continue
                cur.append(t)
            if gutter:
                cur.append({'kind': 'hole', 'raw': 'gutter'})
    segs.append(cur)
    # collapse consecutive breaks
    out, last_none = [], False
    for s in segs:
        if s is None:
            if not last_none:
                out.append(None)
            last_none = True
        else:
            if out and out[-1] is not None:
                out[-1].extend(s)
            else:
                out.append(s)
            last_none = False
    return [s for s in out if s is not None]


def score(segs, clerk, key, detail=None):
    tot = hit = 0
    if len(segs) != len(clerk):
        raise SystemExit(f'segment count mismatch {len(segs)} vs {len(clerk)}')
    for seg, letters in zip(segs, clerk):
        _, m = align(seg, letters, key)
        for i, t in enumerate(seg):
            if t['kind'] == 'num' and t.get('scored'):
                tot += 1
                ok = i in m
                hit += ok
                if detail is not None:
                    detail.append((t['raw'], '|'.join(key.get(t['cands'][0], ['-'])), 'AGREE' if ok else 'miss'))
    return hit, tot


def mark_target(tr, other):
    lab = '0104L L8'
    toks = tr.get(lab, [])
    idx = next((i for i, t in enumerate(toks) if t['kind'] == 'num' and 229 in t['cands']), None)
    note = ''
    if idx is None:
        idx = next((i for i, t in enumerate(other.get(lab, [])) if t['kind'] == 'num' and 229 in t['cands']))
        note = ' (located from the other transcription)'
    for t in toks[idx:idx + 7]:
        t['target'] = True
    return [t['raw'] for t in toks[idx:idx + 7]], note


def main():
    key = load_key(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', '..', 'morris1813', 'beling', 'key', 'codebook_M97_13_transcription.csv'))
    trA = parse(os.path.join(ROOT, 'trans_A', 'transcription_A.txt'))
    trB = parse(os.path.join(ROOT, 'trans_B', 'transcription_B.txt'))
    b1 = stream(trA, '0103B1')
    b2 = stream(trA, '0103B2')
    l4 = stream(trA, '0104L')
    scored_flags(trA, trB, b1 + b2 + l4)
    tA, nA = mark_target(trA, trB)
    tB, nB = mark_target(trB, trA)
    print('Target groups (0104L line 8), A:', ' '.join(tA) + nA)
    print('Target groups (0104L line 8), B:', ' '.join(tB) + nB)
    c2 = clerk_segments(os.path.join(ROOT, 'clerk', 'clerk_block2.txt'))
    c1 = clerk_segments(os.path.join(ROOT, 'clerk', 'clerk_block1.txt'))
    parts = {
        1: ([(b2, False), (l4, True)], c2),
        2: ([(b1, False)], c1),
    }
    res = {}
    for pn, (spec, clerk) in parts.items():
        for base, tr in (('A', trA), ('B', trB)):
            det = []
            h, t = score(build(tr, spec), clerk, key, det)
            res[(pn, base)] = (h, t)
            with open(os.path.join(ROOT, f'TEST_DETAIL_part{pn}_{base}.tsv'), 'w', encoding='utf8') as f:
                f.write('token\tsheet_reading\tresult\n')
                for d in det:
                    f.write('\t'.join(d) + '\n')
        rng = random.Random(SEED + pn)
        nums, vals = list(key.keys()), list(key.values())
        segs = build(trA, spec)
        mx = 0.0
        for _ in range(NCTRL):
            v = vals[:]
            rng.shuffle(v)
            k2 = dict(zip(nums, v))
            h, t = score(segs, clerk, k2)
            mx = max(mx, h / t if t else 0)
        res[(pn, 'ctrl')] = mx
    for pn in (1, 2):
        (ha, ta), (hb, tb), mx = res[(pn, 'A')], res[(pn, 'B')], res[(pn, 'ctrl')]
        sa, sb = ha / ta if ta else 0, hb / tb if tb else 0
        if mx > TOL:
            v = 'INCONCLUSIVE'
        elif pn == 1 and ta < MIN1:
            v = 'NOT ENOUGH DATA'
        else:
            v = 'PASS' if sa >= MARK and sb >= MARK and sa > mx else 'MISS'
        print(f'Part {pn}: base A {ha}/{ta} = {sa:.3f}; base B {hb}/{tb} = {sb:.3f}; '
              f'largest of {NCTRL} shuffled controls {mx:.3f} (tolerance {TOL}); mark {MARK}: {v}'
              + ('' if pn == 1 else '  [supporting, not the verdict]'))
        res[(pn, 'v')] = v
    if res[(1, 'v')] == 'NOT ENOUGH DATA':
        ha = res[(1, 'A')][0] + res[(2, 'A')][0]; ta = res[(1, 'A')][1] + res[(2, 'A')][1]
        hb = res[(1, 'B')][0] + res[(2, 'B')][0]; tb = res[(1, 'B')][1] + res[(2, 'B')][1]
        mx = max(res[(1, 'ctrl')], res[(2, 'ctrl')])
        v = 'PASS' if ha / ta >= MARK and hb / tb >= MARK and ha / ta > mx else 'MISS'
        print(f'Pooled: base A {ha}/{ta} = {ha/ta:.3f}; base B {hb}/{tb} = {hb/tb:.3f}: {v}')
        res[(1, 'v')] = v
    print('VERDICT:', res[(1, 'v')])


if __name__ == '__main__':
    main()
