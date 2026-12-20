"""Compare my decode with another decode of the same 52 lines.

Usage: python3 compare.py <key_guided_decipherment.txt>
Text left in clear is dropped. Marks of doubt are kept per letter, so agreement can be given for settled letters only.
"""
import difflib, random, re, sys
import decode
NAMES = {'SIGNORIE_VOSTRE': '#', 'SIGNORIA VOSTRA': '#', 'RE_FERRANDO': '$', 'RE FERRANDO': '$'}
def norm(v):
    return NAMES.get(v) or v.lower()
def mine():
    out = {}
    for f in ('signs_recto.txt', 'signs_verso.txt'):
        for name, toks in decode.lines(f):
            s = []
            for t in toks:
                if t[0] in '{[': continue
                base = t[:-1] if t.endswith('?') and t != '?' else t
                v = decode.key.get(base)
                s += [(c, not t.endswith('?')) for c in norm(v.rstrip('*'))] if v else [('.', False)]
            out[name] = s
    return out
def theirs(path):
    out = {}
    for l in open(path):
        if not re.match(r'[RV]\d\d ', l): continue
        name, body = l.rstrip('\n').split(' ', 1)
        body = re.sub(r'\{[^}]*\}', '', body); s = []
        for m in re.finditer(r'\[([^\]]*)\]|([^\[]+)', body):
            if m.group(2): s += [(c, True) for c in norm(m.group(2))]; continue
            v = m.group(1).rstrip('?')
            s += [(c, False) for c in norm(v)] if v and v != '...' else [('.', False)]
        out[name] = s
    return out
def match(a, b):
    """Pairs of positions that line up on the same letter, unread signs excluded."""
    x, y = ''.join(c for c, _ in a), ''.join(c for c, _ in b).replace('.', ' ')
    return [(i + k, j + k) for i, j, n in difflib.SequenceMatcher(None, x, y, autojunk=False).get_matching_blocks() for k in range(n)]
def main(path):
    A, B = mine(), theirs(path); names = sorted(n for n in A if A[n] and B.get(n))
    def score(pair):
        hit = sure = tot = totsure = 0
        for n, m in pair:
            p = match(A[n], B[m]); hit += len(p); tot += sum(c != '.' for c, _ in B[m])
            sure += sum(B[m][j][1] for _, j in p); totsure += sum(s for _, s in B[m])
        return hit / tot, sure / totsure, tot, totsure
    h, s, tot, ts = score([(n, n) for n in names])
    print('lines compared %d' % len(names))
    print('other reading: letters %d, of which settled %d' % (tot, ts))
    print('letters also in mine, same place: all %.3f, settled %.3f' % (h, s))
    rng = random.Random(2324); base = []
    for _ in range(200):
        q = names[:]; rng.shuffle(q); base.append(score(list(zip(names, q)))[:2])
    for i, lab in enumerate(('all', 'settled')):
        v = [b[i] for b in base]; print('  wrong lines paired, %s: mean %.3f, max %.3f' % (lab, sum(v) / 200, max(v)))
    print('\nplaces where both call the letters settled and they differ:')
    for n in names:
        a, b = A[n], B[n]; x, y = ''.join(c for c, _ in a), ''.join(c for c, _ in b)
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            if op != 'equal' and (i2 > i1 or j2 > j1) and all(s for _, s in a[i1:i2]) and all(s for _, s in b[j1:j2]) \
               and (j2 > j1 or (0 < j1 < len(b) and b[j1-1][1] and b[j1][1])):
                print(' ', n, 'mine', x[max(0, i1-6):i1] + '(' + x[i1:i2] + ')' + x[i2:i2+6], '| other', y[max(0, j1-6):j1] + '(' + y[j1:j2] + ')' + y[j2:j2+6])
if __name__ == '__main__': main(sys.argv[1])
