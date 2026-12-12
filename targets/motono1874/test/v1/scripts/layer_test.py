"""Frozen second-layer tests for two Okuma-papers ciphers (Waseda University Library).

Target A: i14_a4582 (Motono, London, 6 Nov 1874): 82 figure groups (97110000 left out of scoring). The clerk's red
kana (period decipherment) are the 1874 grid values (grid_1874.tsv); they do not read at sight. Families F0-F6 below
test whether a simple extra layer turns the figures into Japanese.
Target B: i14_a4670: 49 katakana (2 doubtful). Families G1-G3: the 1877 Army reversed-iroha tables, iroha Caesar
shifts, and kana-to-kana maps derived from the 1874 grid.

Score S: mean log2 bigram probability (add-0.5) of the decoded text, signs decomposed into base kana + voicing mark,
trained on the upstream kana-telegram corpus minus every fifth run (held out for plants).
Coverage W: share of signs covered by greedy longest matches of the frozen lexicon (words of 2+ signs).

usage: python3 -I layer_test.py <workdir> plants|run
  plants: tool check only (synthetic plants from held-out corpus runs); does not decode the targets.
  run:    plants, then 1000-shuffle nulls, then the targets; writes results to <workdir>/results/.
"""
import sys, math, random, unicodedata, json, itertools, pathlib, collections

WD = pathlib.Path(sys.argv[1]); MODE = sys.argv[2]
RNG = random.Random(18741106)
DAK, HAN = '゙', '゚'

def nfd(s):
    return unicodedata.normalize('NFD', s.replace('゛', DAK).replace('゜', HAN))
def nfc(s):
    return unicodedata.normalize('NFC', s)

# ---------- grid ----------
GRID = {}; GRIDREAD = {}
for l in open(WD/'transcription/grid_1874.tsv', encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    n, sign, reading = l.rstrip('\n').split('\t')
    GRID[(int(n[0]), int(n[1]))] = sign; GRIDREAD[(int(n[0]), int(n[1]))] = reading
KANA2CELL = {}
for cell, r in GRIDREAD.items():
    if len(r) == 1 and cell[0] <= 8: KANA2CELL[r] = cell
ORDER45 = 'イロハニホヘトチリヌルヲワカヨタレソツネナラムウンノクヤマケフコエテアサキユメミシヒモセス'
IROHA44 = 'イロハニホヘトチリヌルヲワカヨタレソツネナラムウノクヤマケフコエテアサキユメミシヒモセス'
ARMY_SEQ = 'ヘホニハロイスセモヒシミメユキサアテエコフケマヤクノウムラナネツソレタヨカワヲルヌリチト'
assert len(ORDER45) == 45 and len(IROHA44) == 44 and len(ARMY_SEQ) == 44 and sorted(ARMY_SEQ) == sorted(IROHA44)

# ---------- language model ----------
# Training: Fukuzawa, Gakumon no susume (Aozora Bunko 47061, converted to katakana by the system tokenizer) minus its
# last tenth, plus the upstream kana-telegram plaintexts minus every fifth line, the telegram lines weighted x5.
# Held out (plants only): the last tenth of Gakumon and every fifth telegram line.
gak = [l.strip() for l in open(WD/'work/lm/corpus_gakumon.txt', encoding='utf-8') if l.strip()]
tel = [l.strip() for l in open(WD/'work/lm/corpus_telegram.txt', encoding='utf-8') if l.strip()]
cut = int(len(gak) * 0.9)
train = gak[:cut] + [r for i, r in enumerate(tel) if i % 5] * 5
held = gak[cut:] + [r for i, r in enumerate(tel) if i % 5 == 0]
tri = collections.Counter(); big = collections.Counter(); uni = collections.Counter(); ctx2 = collections.Counter(); ctx1 = collections.Counter()
for r in train:
    s_ = '^^' + nfd(r)
    for i in range(2, len(s_)):
        a, b, c = s_[i - 2], s_[i - 1], s_[i]
        tri[(a, b, c)] += 1; ctx2[(a, b)] += 1; big[(b, c)] += 1; ctx1[b] += 1; uni[c] += 1
NUNI = sum(uni.values())
VOC = sorted(set(uni) | set(nfd(ORDER45)) | {DAK, HAN, '?'})
V = len(VOC)
def lp(a, b, c):
    p1 = (uni[c] + 0.5) / (NUNI + 0.5 * V)
    p2 = big[(b, c)] / ctx1[b] if ctx1[b] else 0.0
    p3 = tri[(a, b, c)] / ctx2[(a, b)] if ctx2[(a, b)] else 0.0
    return math.log2(0.6 * p3 + 0.3 * p2 + 0.1 * p1)
NTOK = [1]
def S(text):
    """log2 probability of the decoded text per cipher token (NTOK[0] tokens)"""
    s_ = '^^' + nfd(text)
    return sum(lp(s_[i - 2], s_[i - 1], s_[i]) for i in range(2, len(s_))) / NTOK[0]
LEX = sorted({w for l in open(WD/'freeze/lexicon_ja_telegram.txt', encoding='utf-8') if not l.startswith('#')
              for w in l.split() if len(w) >= 2}, key=len, reverse=True)
def W(text):
    t = nfc(text); i = 0; cov = 0
    while i < len(t):
        for w in LEX:
            if t.startswith(w, i):
                cov += len(w); i += len(w); break
        else:
            i += 1
    return cov / max(1, len(t))

# ---------- target A: figures ----------
def tokens_A():
    toks = []
    for l in open(WD/'transcription/a4582_settled.txt', encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        g = l.split('\t')[1]
        if g == '97110000': continue
        toks.append(g)
    return toks
def cell_of(g):
    return (int(g[0]), int(g[1])), g.endswith('00') and len(g) == 4
def read_cell(c, voiced):
    r = GRIDREAD.get(c, '?')
    return r + (DAK if voiced else '')
def famA():
    """yield (name, function token->text)"""
    out = []
    for o in (0, 1):
        for k in range(81):
            def f(g, o=o, k=k):
                (a, b), v = cell_of(g)
                c, r = (a, b) if o == 0 else (b, a)
                if not (1 <= c <= 9 and 1 <= r <= 9): return '?'
                idx = ((c - 1) * 9 + (r - 1) - k) % 81
                return read_cell((idx // 9 + 1, idx % 9 + 1), v)
            out.append(('F1 orient%d linshift%d' % (o, k), f))
        for a_, b_ in itertools.product(range(9), range(9)):
            if a_ == 0 and b_ == 0: continue
            def f(g, o=o, a_=a_, b_=b_):
                (a, b), v = cell_of(g)
                c, r = (a, b) if o == 0 else (b, a)
                if not (1 <= c <= 9 and 1 <= r <= 9): return '?'
                return read_cell(((c - 1 - a_) % 9 + 1, (r - 1 - b_) % 9 + 1), v)
            out.append(('F2 orient%d colshift%d rowshift%d' % (o, a_, b_), f))
        for comp in ((1, 0), (0, 1), (1, 1)):
            def f(g, o=o, comp=comp):
                (a, b), v = cell_of(g)
                a = 10 - a if comp[0] else a; b = 10 - b if comp[1] else b
                c, r = (a, b) if o == 0 else (b, a)
                if not (1 <= c <= 9 and 1 <= r <= 9): return '?'
                return read_cell((c, r), v)
            out.append(('F6 orient%d complement%s' % (o, comp), f))
    for k in range(1, 45):
        def f(g, k=k):
            (a, b), v = cell_of(g)
            r = read_cell((a, b), False)
            base = nfd(r)[0] if r else '?'
            vm = nfd(r)[1:] if len(nfd(r)) == 2 else ''
            if len(r) == 1 and base in ORDER45:
                r = ORDER45[(ORDER45.index(base) - k) % 45] + vm
            return r + (DAK if v else '')
        out.append(('F4 irohashift%d' % k, f))
    return out
def orders(toks):
    rows = [toks[i:i + 10] for i in range(0, len(toks), 10)]
    yield 'as written', toks
    yield 'reversed', toks[::-1]
    yield 'columns top-down left-right', [r[j] for j in range(10) for r in rows if j < len(r)]
    yield 'columns top-down right-left', [r[j] for j in range(9, -1, -1) for r in rows if j < len(r)]
    yield 'boustrophedon', [t for i, r in enumerate(rows) for t in (r if i % 2 == 0 else r[::-1])]

def decodeA(toks, f):
    return ''.join(f(g) for g in toks)

# ---------- target B: kana ----------
def tokens_B():
    s = []
    for l in open(WD/'transcription/a4670_settled.txt', encoding='utf-8'):
        if l.startswith('C'):
            s += l.rstrip('\n').split('\t')[1].split()
    return s
def split_v(k):
    d = nfd(k); return d[0], d[1:]
def famB():
    out = []
    for s_ in range(44):
        def f(k, s_=s_):
            b, v = split_v(k)
            if b in ARMY_SEQ: return IROHA44[(ARMY_SEQ.index(b) - s_) % 44] + v
            return k
        out.append(('G1 army1877 rotation%d' % s_, f))
    for k_ in range(1, 45):
        def f(k, k_=k_):
            b, v = split_v(k)
            if b in ORDER45: return ORDER45[(ORDER45.index(b) - k_) % 45] + v
            return k
        out.append(('G2 iroha45 shift%d' % k_, f))
    for k_ in range(1, 44):
        def f(k, k_=k_):
            b, v = split_v(k)
            if b in IROHA44: return IROHA44[(IROHA44.index(b) - k_) % 44] + v
            return k
        out.append(('G2 iroha44 shift%d' % k_, f))
    for o in (0, 1):
        for a_, b_ in itertools.product(range(9), range(9)):
            if o == 0 and a_ == 0 and b_ == 0: continue
            def f(k, o=o, a_=a_, b_=b_):
                b, v = split_v(k)
                if b not in KANA2CELL: return k
                c, r = KANA2CELL[b]
                if o: c, r = r, c
                c, r = (c - 1 - a_) % 9 + 1, (r - 1 - b_) % 9 + 1
                return GRIDREAD.get((c, r), '?') + v
            out.append(('G3 grid orient%d colshift%d rowshift%d' % (o, a_, b_), f))
    out.append(('G0 identity', lambda k: k))
    return out
def decodeB(toks, f):
    return ''.join(f(k) for k in toks)

# ---------- plants ----------
def encode_plain_A(plain):
    """plain kana -> grid figure groups (col-first); voiced sign missing from grid -> base + 00"""
    out = []
    for ch in nfc(plain):
        if ch in KANA2CELL: c = KANA2CELL[ch]; out.append('%d%d' % c); continue
        b, v = split_v(ch)
        if b in KANA2CELL and v: c = KANA2CELL[b]; out.append('%d%d00' % c)
    return out
def best_of(fam, toks, dec):
    best = None; u = set(toks); NTOK[0] = len(toks)
    for name, f in fam:
        m = {g: f(g) for g in u}
        t = ''.join(m[g] for g in toks); sc = S(t)
        if best is None or sc > best[0]: best = (sc, name, t)
    return best

def plantsA(fam, n=20, L=82):
    """encipher held-out text with a random family member's inverse: find cipher groups g with f(g) == plain sign"""
    ok = 0; rep = []
    pool = ''.join(held)
    for i in range(n):
        st = RNG.randrange(0, max(1, len(pool) - 200))
        plain = nfc(pool[st:st + 200])
        name, f = RNG.choice(fam)
        # build inverse table of f over all 2-digit groups (and 4-digit voiced forms)
        inv = {}
        for a, b in itertools.product(range(1, 10), range(1, 10)):
            for g in ('%d%d' % (a, b), '%d%d00' % (a, b)):
                inv.setdefault(nfc(f(g)), g)
        toks = []
        for ch in plain:
            if ch in inv: toks.append(inv[ch])
            if len(toks) == L: break
        sc, bn, bt = best_of(fam, toks, decodeA)
        ok += (bn == name) or (bt == decodeA(toks, f))
        rep.append((name, bn, round(sc, 3)))
    return ok, n, rep

def plantsB(fam, n=20, L=49):
    ok = 0; rep = []
    pool = ''.join(held)
    for i in range(n):
        st = RNG.randrange(0, max(1, len(pool) - 120))
        plain = [c for c in nfc(pool[st:st + 120])][:L]
        name, f = RNG.choice(fam)
        inv = {}
        for k in set(ORDER45) | set(nfc(x + DAK) for x in 'カキクケコサシスセソタチツテトハヒフヘホ') | set(nfc(x + HAN) for x in 'ハヒフヘホ'):
            inv.setdefault(nfc(f(k)), k)
        toks = [inv.get(c, c) for c in plain]
        sc, bn, bt = best_of(fam, toks, decodeB)
        ok += (bn == name) or (bt == decodeB(toks, f))
        rep.append((name, bn, round(sc, 3)))
    return ok, n, rep

def null(fam, toks, dec, n=1000, k=1):
    """each replicate = best family score over k independent shuffles (k = number of reading orders tried on the target)"""
    vals = []
    for i in range(n):
        b = -1e9
        for j in range(k):
            t = toks[:]; RNG.shuffle(t)
            b = max(b, best_of(fam, t, dec)[0])
        vals.append(b)
    vals.sort(); return vals

def main():
    res = {}
    FA, FB = famA(), famB()
    pa = plantsA(FA); pb = plantsB(FB)
    res['plants_A'] = pa; res['plants_B'] = pb
    print('plants A recall %d/%d' % pa[:2]); print('plants B recall %d/%d' % pb[:2])
    for r in pa[2] + pb[2]: print('  plant', r)
    if MODE != 'run':
        return
    tA, tB = tokens_A(), tokens_B()
    nA = null(FA, tA, decodeA, k=5); nB = null(FB, tB, decodeB, k=1)
    p99A, p99B = nA[int(0.99 * len(nA)) - 1], nB[int(0.99 * len(nB)) - 1]
    res['null_A'] = {'p99': p99A, 'max': nA[-1], 'median': nA[len(nA) // 2]}
    res['null_B'] = {'p99': p99B, 'max': nB[-1], 'median': nB[len(nB) // 2]}
    outA = []; NTOK[0] = len(tA)
    for oname, ot in orders(tA):
        for name, f in FA:
            t = decodeA(ot, f); outA.append((S(t), W(t), oname, name, nfc(t)))
        t = decodeA(ot, lambda g: read_cell(*cell_of(g))); outA.append((S(t), W(t), oname, 'F0 identity (clerk)', nfc(t)))
    outA.sort(reverse=True)
    outB = []; NTOK[0] = len(tB)
    for name, f in FB:
        t = decodeB(tB, f); outB.append((S(t), W(t), 'as written', name, nfc(t)))
    outB.sort(reverse=True)
    rd = WD/'results'; rd.mkdir(exist_ok=True)
    with open(rd/'A_ranked.tsv', 'w', encoding='utf-8') as fo:
        fo.write('S\tW\torder\tfamily_member\ttext\n')
        for r in outA: fo.write('%.4f\t%.3f\t%s\t%s\t%s\n' % r)
    with open(rd/'B_ranked.tsv', 'w', encoding='utf-8') as fo:
        fo.write('S\tW\torder\tfamily_member\ttext\n')
        for r in outB: fo.write('%.4f\t%.3f\t%s\t%s\t%s\n' % r)
    res['A_top'] = outA[:5]; res['B_top'] = outB[:5]
    res['A_identity'] = [r for r in outA if r[3].startswith('F0') and r[2] == 'as written']
    res['B_identity'] = [r for r in outB if r[3].startswith('G0')]
    json.dump(res, open(rd/'summary.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('null A p99 %.4f max %.4f | null B p99 %.4f max %.4f' % (p99A, nA[-1], p99B, nB[-1]))
    for r in outA[:8]: print('A', '%.4f %.3f' % r[:2], r[2], '|', r[3], '|', r[4])
    print('A clerk', res['A_identity'])
    for r in outB[:8]: print('B', '%.4f %.3f' % r[:2], r[2], '|', r[3], '|', r[4])
    print('B identity', res['B_identity'])

if __name__ == '__main__':
    main()
