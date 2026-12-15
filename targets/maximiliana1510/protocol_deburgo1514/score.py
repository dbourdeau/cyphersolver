"""The one decode and the one measure of the de Burgo 1514 blind-pack protocol (PROTOCOL.md, steps 5 and 6).

usage:
  python score.py <mapped.txt>            decode the agreed, mapped transcription with key_values.tsv and score it
  python score.py --control               build the synthetic positive control (control_synthetic.txt) and score it
  python score.py --control-score         score the frozen control_synthetic.txt (no rebuild)

mapped.txt: one manuscript line per line, "C01 L01<TAB>group group ...", every group written in the signs of
key_signs_shapes.tsv joined by '·' (middle dot); '?' = a position with no 2-of-N agreement or no mapping; clear-script
words in ⟨⟩ are skipped.

Decode: each sign gives every value key_values.tsv lists for it (all combinations of a group, at most 256; a group
with more counts as a miss). Measure M: share of groups of two or more signs (unknown signs included, as misses)
for which some combination's consonant skeleton (build_freeze.skeleton) is in lexicon_la_skeleton.tsv. Word signs
(et, pro, Maiestas Vestra ...) are single groups and are not counted. Control: the value sets of the letter signs
shuffled among the letter signs, 200 times, seed 1514, same measure. Bar (PROTOCOL.md): M >= best control + 0.15 and
z >= 4 against the 200 controls."""
import itertools, os, random, re, statistics, sys

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from build_freeze import skeleton  # noqa: E402

SEP = '·'
SEED, NCTRL, MARGIN, ZMIN = 1514, 200, 0.15, 4.0


def load_values():
    V, kind = {}, {}
    for l in open(os.path.join(H, 'key_values.tsv'), encoding='utf-8'):
        if l.startswith('#') or l.startswith('kind\t'):
            continue
        k, s, v = l.rstrip('\n').split('\t')
        V[s] = v.split('|'); kind[s] = k
    return V, kind


def load_lex():
    S = set()
    for l in open(os.path.join(H, 'lexicon_la_skeleton.tsv'), encoding='utf-8'):
        if l.startswith('#') or l.startswith('skeleton\t'):
            continue
        S.add(l.split('\t', 1)[0])
    return S


def groups(path):
    G = []
    for l in open(path, encoding='utf-8'):
        if l.startswith('#') or '\t' not in l:
            continue
        for g in re.sub('⟨[^⟩]*⟩', ' ', l.split('\t', 1)[1]).split():
            G.append(g.split(SEP))
    return G


def measure(G, V, kind, lex):
    hit = n = 0
    for g in G:
        if len(g) == 1 and kind.get(g[0]) == 'word':
            continue
        if len(g) < 2:
            continue
        n += 1
        opts = [V.get(s) for s in g]
        if any(o is None for o in opts):
            continue
        tot = 1
        for o in opts:
            tot *= len(o)
        if tot > 256:
            continue
        if any(skeleton(''.join(c)) in lex for c in itertools.product(*opts)):
            hit += 1
    return hit / n if n else 0.0, n


def run(path):
    V, kind = load_values(); lex = load_lex(); G = groups(path)
    real, n = measure(G, V, kind, lex)
    letters = [s for s in V if kind[s] == 'letter']
    rng = random.Random(SEED)
    ctrl = []
    for _ in range(NCTRL):
        vals = [V[s] for s in letters]; rng.shuffle(vals)
        W = dict(V); W.update(zip(letters, vals))
        ctrl.append(measure(G, W, kind, lex)[0])
    mu, sd = statistics.mean(ctrl), statistics.pstdev(ctrl) or 1e-9
    z = (real - mu) / sd
    ok = real >= max(ctrl) + MARGIN and z >= ZMIN
    print(f'{os.path.basename(path)}: {n} groups of 2+ signs; M = {real:.3f}; controls: best {max(ctrl):.3f}, '
          f'mean {mu:.3f}, sd {sd:.3f}; z = {z:.1f}; bar (best + {MARGIN}, z >= {ZMIN}): {"MET" if ok else "NOT MET"}')
    return ok


def build_control():
    """A synthetic de Burgo text: Latin from the la-letters corpus (lines 20001 on, a stretch the lexicon also counts),
    one key sign per letter, vowels after the first letter of a word dropped with probability 0.5, et as the word sign,
    letters the key has no sign for and 10% of the signs replaced by '?', 5% by another sign: about 1,500 groups."""
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(H))))
    from lang import corpora, lm
    V, kind = load_values()
    by = {}
    for s, vs in V.items():
        if kind[s] == 'letter':
            for v in vs:
                if len(v) == 1:
                    by.setdefault(v, []).append(s)
    et = [s for s in V if V[s] == ['et']][0]
    rng = random.Random(SEED)
    words = lm.norm(corpora.text(['la-latlib-letters']), 'latin').split()[20000:21500]
    signs = [s for s in V if kind[s] == 'letter']
    out, line = [], []
    for w in words:
        if w == 'et':
            g = [et]
        else:
            g = []
            for i, ch in enumerate(w):
                if i and ch in 'aeiou' and rng.random() < 0.5:
                    continue
                s = rng.choice(by[ch]) if ch in by else '?'
                r = rng.random()
                if r < 0.10:
                    s = '?'
                elif r < 0.15:
                    s = rng.choice(signs)
                g.append(s)
        line.append(SEP.join(g))
        if len(line) == 12:
            out.append(line); line = []
    with open(os.path.join(H, 'control_synthetic.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# Synthetic positive control (score.py --control, seed 1514): la-letters words 20001-21500 enciphered with\n')
        f.write('# key_values.tsv, vowels dropped at 0.5, 10% unknown and 5% wrong signs. Not from the blind pack.\n')
        for i, l in enumerate(out, 1):
            f.write(f'X01 L{i:02d}\t' + ' '.join(l) + '\n')


if __name__ == '__main__':
    if sys.argv[1:] == ['--control']:
        build_control(); run(os.path.join(H, 'control_synthetic.txt'))
    elif sys.argv[1:] == ['--control-score']:
        run(os.path.join(H, 'control_synthetic.txt'))
    else:
        run(sys.argv[1])
