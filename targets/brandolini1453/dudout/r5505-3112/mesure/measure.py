"""Held-out check of DECODE R5505, page 1. Fixed key, one measure, 200 shuffled keys. Nothing is fitted here.
usage: measure.py <transcription> [--dev]     default: held-out lines L29-L38; --dev: L01-L28
Reference: the 'read:' lines of the project's third pass (targets/brandolini1453/passes/read3_R5505.md), made in
December 2026 with a key recovered from ciphertext alone. Only words the project counts as read are scored."""
import os, re, sys, random
H = os.path.dirname(os.path.abspath(__file__))
KEYF = os.path.join(H, 'key_R5505.tsv')
REFS = [os.path.join(H, '..', 'entrees', 'project_read3_R5505.md'),
        os.path.join(H, '..', '..', '..', 'passes', 'read3_R5505.md')]
HELD = ['L%02d' % i for i in range(29, 39)]
DEV = ['L%02d' % i for i in range(1, 29)]
SEED, N = 5505, 200
PHYS = {'L17': 'L16', 'L18': 'L17', 'L19': 'L18', 'L20': 'L19'}   # the project's line ids -> physical lines (its L16 + L17 are one)
G = '_'          # free slot of the reference (unread or conjectured there)


def norm(s):
    s = s.lower().replace('v', 'u').replace('j', 'i')
    s = re.sub(r'[^a-z?]', '', s)
    return re.sub(r'([a-z])\1+', r'\1', s)


def load_key():
    val, kind = {}, {}
    for l in open(KEYF, encoding='utf-8'):
        c, v, k, _ = l.rstrip('\n').split('\t')
        val[c], kind[c] = ('' if v == '-' else v), k
    return val, kind


def rows(path):
    out = []
    for l in open(path, encoding='utf-8'):
        m = re.match(r'(L\d\d)\s+(.*)', l.rstrip())
        if m:
            t = re.sub(r'\{[^}]*\}', ' ', m.group(2)).split()
            out.append((m.group(1), [x[:-2] if x.endswith('~?') else x for x in t if x not in ('/', '|')]))
    return out


def live(rs):
    """rule of the sheet: everything from the star to the three-ringed sign means nothing"""
    toks = [(n, t) for n, r in rs for t in r]
    skip = set()
    for i, (n, t) in enumerate(toks):
        if t == '*':
            j = i + 1
            while j < len(toks) and toks[j][1] not in ('*', 'A'):
                j += 1
            if j < len(toks) and toks[j][1] == 'A':
                skip |= set(range(i, j + 1))
    return [x for i, x in enumerate(toks) if i not in skip]


def decode(rs, val, lines):
    # the Et sign is written 'e' in the project's reading; long names count as one unmatched character
    o = []
    for n, t in live(rs):
        if n in lines:
            v = val.get(t, '?')
            o.append('e' if v == 'et' else v if len(v) < 8 else '?')
    return norm(''.join(o))


def reference(lines):
    f = next(p for p in REFS if os.path.exists(p))
    cur, out = None, []
    for l in open(f, encoding='utf-8'):
        if l.startswith('P2 L01'):
            break
        m = re.match(r'P1 (L\d\d)[ab]?\s*$', l)
        if m:
            cur = PHYS.get(m.group(1), m.group(1))
        if l.startswith('read:') and cur in lines:
            s = re.sub(r'\{[^}]*\}|«[^»]*»', ' ', l[5:])
            s = re.sub(r'\w*<[^>]*>\w*|\w*\[[^\]]*\]\w*',
                       lambda g: ' ' + G * (2 * max(1, len(re.sub(r'[^a-zA-Z]', '', g[0].split(':')[-1]))) + 2) + ' ', s)
            out.append(s)
    r = ''.join(p if p[0] == G else norm(p) for p in re.findall(G + '+|[^' + G + ']+', ''.join(out)) if p)
    return r


def agree(a, r):
    """1 - cost / scored reference letters; a free slot takes any one letter of ours, or none, at no cost"""
    p = [0]
    for y in r:
        p.append(p[-1] + (y != G))
    for x in a:
        q = [p[0] + 1]
        for j, y in enumerate(r, 1):
            q.append(min(p[j] + 1, q[-1] + (y != G), p[j - 1] + (y != G and (x != y or x == '?'))))
        p = q
    return max(0.0, 1 - p[-1] / sum(y != G for y in r))


def shuffled(val, kind, rng):
    v = dict(val)
    for ks in (('letter', 'double'), ('word',)):
        c = sorted(x for x in val if kind[x] in ks)
        w = [val[x] for x in c]
        rng.shuffle(w)
        v.update(zip(c, w))
    return v


if __name__ == '__main__':
    lines = DEV if '--dev' in sys.argv else HELD
    val, kind = load_key()
    ref = reference(lines)
    if '--ref' in sys.argv:
        print('scored letters', sum(y != G for y in ref), 'free slots', ref.count(G))
        sys.exit()
    mine = rows(sys.argv[1])
    got = decode(mine, val, lines)
    a = agree(got, ref)
    rng = random.Random(SEED)
    w = sorted(agree(decode(mine, shuffled(val, kind, rng), lines), ref) for _ in range(N))
    print('lines', lines[0], lines[-1], '| letters ours', len(got), '| scored reference letters', sum(y != G for y in ref))
    print('agreement %.4f | shuffled keys: best %.4f median %.4f | gap to best %.4f' % (a, w[-1], w[N // 2], a - w[-1]))
    print('criterion (>=0.85 and >= best+0.30):', 'MET' if a >= 0.85 and a >= w[-1] + 0.30 else 'NOT MET')
