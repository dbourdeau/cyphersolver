"""Undo the documented Indian scribal ciphers on every Devanagari line of the OCR, and keep lines that then look more like language.

python cipher_scan.py <text folder> <out.tsv> [top]

A character 4-gram model is trained on the OCR itself in two halves (odd and even pages); each line is scored only by the half
it is not in. Gain = score after undoing the cipher minus score as printed (log10 per character).
Controls: real lines enciphered with each system (share whose gain passes the threshold). Chance: random swap tables.
"""
import collections, heapq, math, os, random, re, sys
from multiprocessing import Pool

CONS = 'कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसह'
IND = 'अआइईउऊऋएऐओऔ'
MAT = ['', 'ा', 'ि', 'ी', 'ु', 'ू', 'ृ', 'े', 'ै', 'ो', 'ौ']
SYL = re.compile(r'[\u0904-\u0914]|[\u0915-\u0939](?:\u094d[\u0915-\u0939])*[\u093e-\u094c]?')
TOK = re.compile(r'(?:[\u0904-\u0914]|[\u0915-\u0939](?:\u094d[\u0915-\u0939])*[\u093e-\u094c]?)[\u0902\u0903]?')
MIN, MAX = 8, 60


def swap(pairs):
    d = {}
    for a, b in pairs:
        d[a], d[b] = b, a
    return d


def table(d, a_k=False, vowels=False, bindu=False):
    def f(toks):
        out = []
        for t in toks:
            b = ''
            if t[-1] in '\u0902\u0903':
                t, b = t[:-1], t[-1]
            if bindu and b:
                b = '\u0903' if b == '\u0902' else '\u0902'
            if a_k and t[0] in IND:
                t = 'क' + MAT[IND.index(t[0])]
            elif a_k and t[0] == 'क' and '\u094d' not in t:
                t = IND[MAT.index(t[1:])] if t[1:] in MAT else t
            else:
                t = ''.join(d.get(c, c) for c in t)
            if vowels:
                v = swap([('ि', 'ी'), ('ु', 'ू'), ('इ', 'ई'), ('उ', 'ऊ'), ('अ', 'आ'), ('े', 'ै'), ('ो', 'ौ')])
                if t[0] in CONS:
                    t = t[:-1] if t[-1] == 'ा' else t + 'ा' if t[-1] in CONS else t
                t = ''.join(v.get(c, c) for c in t)
            out.append(t + b)
        return out
    return f


MUL = swap([('ख', 'ग'), ('घ', 'ङ'), ('च', 'ट'), ('ञ', 'ण'), ('त', 'प'), ('न', 'म'), ('य', 'श'), ('र', 'ष'), ('ल', 'स')])
MUL2 = {**MUL, **swap([('व', 'ह'), ('ज', 'ड'), ('द', 'ब')])}
KAU = swap(zip('कखगघङचछजझञटठडढणतथ', 'दधनपफबभमयरलवशषसह'))
SAH = swap([('फ', 'ब'), ('भ', 'म'), ('क', 'च'), ('ख', 'छ'), ('ग', 'ज'), ('घ', 'झ'), ('ङ', 'ञ'), ('ट', 'त'), ('ठ', 'थ'),
            ('ड', 'द'), ('ढ', 'ध'), ('ण', 'न'), ('ह', 'य'), ('श', 'व'), ('र', 'स')])
DATASI = 'दतधणकसभवबलमहखगघटअशपठजढपडचयरछथनझफ'
SYSTEMS = {
    'reversed': lambda t: t[::-1],
    'muladeviya': table(MUL, a_k=True),
    'muladeviya+mysore': table(MUL2, a_k=True),
    'kautiliya': table(KAU, vowels=True, bindu=True),
    'kautiliya consonants only': table(KAU),
    'sahadevi': table(SAH),
    'datasi pairs': table(swap(zip(DATASI[0::2], DATASI[1::2]))),
}
for k in range(1, len(CONS)):   # every shift of the consonant row
    SYSTEMS[f'shift {k}'] = table({c: CONS[(i + k) % len(CONS)] for i, c in enumerate(CONS)})
PAIR_SWAP = lambda t: [x for i in range(0, len(t), 2) for x in t[i:i + 2][::-1]]
SYSTEMS['neighbours exchanged'] = PAIR_SWAP
INVERSE = {k: k for k in SYSTEMS}
for k in range(1, len(CONS)):
    INVERSE[f'shift {k}'] = f'shift {len(CONS) - k}'


class LM:
    def __init__(self, lines):
        self.n = [collections.Counter() for _ in range(5)]
        for t in lines:
            s = '^^^' + ''.join(t)
            for i in range(3, len(s)):
                for k in range(5):
                    self.n[k][s[i - k + 1:i + 1] if k else ''] += 1
        self.ctx = [collections.Counter() for _ in range(5)]
        for k in range(1, 5):
            for g, c in self.n[k].items():
                self.ctx[k][g[:-1]] += c

    def score(self, t):
        s, tot = '^^^' + ''.join(t), 0
        for i in range(3, len(s)):
            p = 1 / 80
            for k in range(1, 5):
                g = s[i - k + 1:i + 1]
                p = (self.n[k][g] + 4 * p) / (self.ctx[k][g[:-1]] + 4)
            tot += math.log10(p)
        return tot / max(1, len(s) - 3)


def load(folder):
    rows = []
    for f in sorted(os.listdir(folder)):
        for n, line in enumerate(open(os.path.join(folder, f), encoding='utf-8')):
            segs = re.split(r'[।॥|]+', line)
            for s in dict.fromkeys([line] + segs):
                t = TOK.findall(s)
                if MIN <= len(t) <= MAX:
                    rows.append((f[:-4], n + 1, t))
    return rows


def init(folder):
    global ROWS, LMS
    ROWS = load(folder)
    odd = lambda r: int(r[0][-4:]) % 2
    LMS = {h: LM([r[2] for r in ROWS if odd(r) != h]) for h in (0, 1)}


def work(a):
    lo, hi = a
    out = []
    for f, n, t in ROWS[lo:hi]:
        m = LMS[int(f[-4:]) % 2]
        base = m.score(t)
        for k, fn in SYSTEMS.items():
            u = fn(t)
            out.append((m.score(u) - base, base, k, f, n, ''.join(t), ''.join(u)))
    return heapq.nlargest(300, out)


def control(a):
    """Gain when a real line is enciphered with the system and then tested."""
    name, idx = a
    g = []
    for i in idx:
        f, _, t = ROWS[i]
        m = LMS[int(f[-4:]) % 2]
        c = SYSTEMS[INVERSE[name]](t)
        g.append(m.score(SYSTEMS[name](c)) - m.score(c))
    return name, g


def chance(a):
    seed, idx = a
    r = random.Random(seed)
    c = list(CONS); r.shuffle(c)
    fn = table(swap(zip(c[0::2], c[1::2])))
    return max(LMS[int(ROWS[i][0][-4:]) % 2].score(fn(ROWS[i][2])) - LMS[int(ROWS[i][0][-4:]) % 2].score(ROWS[i][2]) for i in idx)


if __name__ == '__main__':
    folder, outf = sys.argv[1:3]
    top = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    rows = load(folder)
    N = len(rows)
    r = random.Random(1)
    with Pool(int(os.environ.get("JOBS", 4)), init, (folder,)) as p:
        res = [x for part in p.imap_unordered(work, [(i, i + 400) for i in range(0, N, 400)]) for x in part]
        res = heapq.nlargest(3000, res)
        named = [k for k in SYSTEMS if not k.startswith('shift')] + ['shift 1', 'shift 5']
        ctl = p.map(control, [(k, r.sample(range(N), min(N, 300))) for k in named], 1)
        ch = sorted(p.map(chance, [(s, range(N)) for s in range(24)], 1))
    thr = ch[int(len(ch) * .5)]
    print(N, 'lines and segments;', len(SYSTEMS), 'systems')
    print(f'best gain of a random table over all lines: median {thr:.3f}, highest {ch[-1]:.3f}; tables with a gain over 0.4: {sum(x > .4 for x in ch)}/{len(ch)}')
    for k, g in ctl:
        print(f'  control {k:28s} recovered above the chance median: {sum(x > thr for x in g)}/{len(g)}; above 0.4: {sum(x > .4 for x in g)}/{len(g)}')
    res.sort(reverse=True)
    with open(outf, 'w', encoding='utf-8') as o:
        o.write('gain\tas printed\tsystem\tpage\tline\ttext\tundone\n')
        for x in res[:2000]:
            o.write(f'{x[0]:.3f}\t{x[1]:.3f}\t' + '\t'.join(map(str, x[2:])) + '\n')
    print('hits over 0.4 with a natural score (> -1.6) once undone:', sum(x[0] > .4 and x[0] + x[1] > -1.6 for x in res))
    for x in res[:top]:
        print(f'{x[0]:.3f} {x[1]:.2f} {x[2]} {x[3]}:{x[4]} {x[5]} => {x[6]}')
