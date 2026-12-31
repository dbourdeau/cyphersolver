"""Held-out score for R1944 (rule: PREREG-R1944.md).
usage: python measure.py KEY.tsv TRANSCRIPTION.txt CLEAR.txt FIRST_LINE LAST_LINE SEED N"""
import re, random, sys, unicodedata

GROUP = re.compile(r'^(\d{1,3}[=\-~v:+.]?)(\??)$')


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    for a, b in (('ij', 'y'), ('ck', 'k'), ('z', 's'), ('ae', 'a'), ('aa', 'a'), ('ee', 'e'), ('oo', 'o')):
        s = s.replace(a, b)
    return re.sub('[^a-z0-9]', '', s)


def load_key(path):
    key = {}
    for line in open(path, encoding='utf-8'):
        q = line.rstrip('\n').split('\t')
        if q[0] != 'code' and not q[0].startswith('#') and len(q) > 1 and q[1]:
            key[q[0]] = q[1]
    return key


def groups(path, first, last):
    out = []
    for line in open(path, encoding='utf-8'):
        m = re.match(r'L(\d\d)  (.*)', line)
        if m and first <= int(m[1]) <= last:
            for t in m[2].split():
                g = GROUP.match(t)
                if g and not g[2]:
                    out.append(g[1])
    return out


def clear(path):
    text, edges = '', {0}
    for w in open(path, encoding='utf-8').read().split():
        text += norm(w)
        edges.add(len(text))
    return text, edges


def placed(key, gs, text, edges):
    """valued groups, and the most that can stand in the clear in order"""
    n = 0
    best = [0] * (len(text) + 1)          # best[p]: most groups placed with everything before p
    for g in gs:
        v = key.get(g)
        if v is None or v == '<nul>':
            continue
        n += 1
        s = norm(v)
        new = best[:]
        for a in range(len(text) - len(s) + 1):
            b = a + len(s)
            if s and text.startswith(s, a) and (v.startswith('-') or a in edges) and (v.endswith('-') or b in edges):
                new[b] = max(new[b], best[a] + 1)
        for p in range(1, len(new)):
            new[p] = max(new[p], new[p - 1])
        best = new
    return best[-1], n


if __name__ == '__main__':
    key = load_key(sys.argv[1])
    gs = groups(sys.argv[2], int(sys.argv[4]), int(sys.argv[5]))
    text, edges = clear(sys.argv[3])
    k, n = placed(key, gs, text, edges)
    rnd = random.Random(int(sys.argv[6]))
    codes, vals, ctrl = list(key), list(key.values()), []
    for _ in range(int(sys.argv[7])):
        rnd.shuffle(vals)
        a, b = placed(dict(zip(codes, vals)), gs, text, edges)
        ctrl.append(a / b if b else 0.0)
    s = k / n if n else 0.0
    print(f'groups={len(gs)} valued={n} placed={k} score={s:.3f} best_control={max(ctrl):.3f} '
          f'mean_control={sum(ctrl) / len(ctrl):.3f} gap={s - max(ctrl):+.3f}')
