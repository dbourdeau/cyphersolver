"""Word-pattern solver for very short one-sign-one-letter lines with word breaks, and its matched control.

    python pattern_solver.py build            word and word-pair counts from the DTA prints of 1470-1610 (cached, git-ignored)
    python pattern_solver.py solve            the two sign lines of this folder
    python pattern_solver.py control N SEED   N real German lines of the same word lengths, random keys, same solver

Letters are folded as in lang/lm.py 'early' (j=i, v=u, umlauts and sharp s opened). A solution gives every sign one letter and
no letter to two signs. Score: sum of log word-pair probabilities with back-off to single words. An unknown word is not allowed,
so the solver can only find what the word list holds.
"""
import sys, os, re, json, math, random, collections, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
from lang import lm, corpora
CACHE = os.path.join(HERE, 'words_de1500.json')
LINES = {
    # one character per sign; written from the image before solving. '.' inside a word = sign left free
    'lichtenthal77': ['LZ', 'KJ929IT', '+JO', 'ZCL', 'LJO', '9JC', 'XCL9O'],
    'lichtenthal77_free6': ['LZ', 'KJ929IT', '+JO', 'ZCL', 'LJO', '.JC', 'XCL9O'],
    'heidelberg844': ['8#', '2TR', 'YT9AGTR', 'VIS', '2TR', 'HTFT9HO9IS', 'O8YTR'],
    'heidelberg844_free33': ['8#', '2TR', 'YT.AGTR', 'VIS', '2TR', 'HTFT9HO9IS', 'O8YTR'],
}

def corpus():
    for r in corpora._roots() + [ROOT.split(os.sep + '.claude' + os.sep)[0]]:   # a worktree inside the main checkout
        p = os.path.join(r, 'lang', 'corpora', 'de-dta-1470-1610.txt')
        if os.path.exists(p): return p
    sys.exit('corpus de-dta-1470-1610 not on disk: python -m lang.corpora de-dta-1470-1610')

def build():
    p = corpus()
    uni, bi = collections.Counter(), collections.Counter()
    with open(p, encoding='utf-8', errors='replace') as fh:
        for line in fh:
            w = lm.norm(line, 'early').split()
            uni.update(w); bi.update(zip(w, w[1:]))
    uni = {w: c for w, c in uni.items() if c >= 3 and len(w) <= 14}
    bi = {a + ' ' + b: c for (a, b), c in bi.items() if c >= 2 and a in uni and b in uni}
    json.dump({'uni': uni, 'bi': bi}, open(CACHE, 'w', encoding='utf-8'))
    print(len(uni), 'words', len(bi), 'pairs')

class Solver:
    def __init__(self):
        d = json.load(open(CACHE, encoding='utf-8')); self.uni, self.bi = d['uni'], d['bi']
        self.N = sum(self.uni.values()); self.by = collections.defaultdict(list)
        for w, c in self.uni.items(): self.by[self.pat(w)].append((c, w))
        for v in self.by.values(): v.sort(reverse=True)
        self.bylen = collections.defaultdict(list)
        for w, c in self.uni.items(): self.bylen[len(w)].append((c, w))
    @staticmethod
    def pat(w):
        m = {}; return tuple(m.setdefault(ch, len(m)) for ch in w)
    def cands(self, word):
        if '.' not in word: return self.by.get(self.pat(word), [])
        out = []
        for c, w in self.bylen[len(word)]:
            m = {}; ok = True
            for s, ch in zip(word, w):
                if s == '.': continue
                if m.setdefault(s, ch) != ch: ok = False; break
            if ok and len(set(m.values())) == len(m): out.append((c, w))
        return sorted(out, reverse=True)
    def lu(self, w): return math.log(self.uni[w] / self.N)
    def score(self, ws):
        s = self.lu(ws[0])
        for a, b in zip(ws, ws[1:]):
            c = self.bi.get(a + ' ' + b, 0)
            s += math.log(0.6 * c / self.uni[a] + 0.4 * self.uni[b] / self.N)
        return s
    def solve(self, words, beam=4000, top=8):
        n = len(words); C = [self.cands(w) for w in words]
        first = min(range(n), key=lambda k: len(C[k]) if len(set(words[k])) >= 4 else 1e9)
        order = [first]; known = set(words[first]) - {'.'}; left = set(range(n)) - {first}
        while left:
            i = min(left, key=lambda k: (len(set(words[k]) - known - {'.'}), -len(words[k])))
            order.append(i); left.discard(i); known |= set(words[i]) - {'.'}
        states = [(0.0, {}, {})]
        for i in order:
            idx = collections.defaultdict(list); w = words[i]; new = []
            shared = [p for p, s in enumerate(w) if s != '.' and any(s in st[1] for st in states[:1])]
            for c, cw in C[i]: idx[tuple(cw[p] for p in shared)].append((self.lu(cw), cw))
            for sc, key, asg in states:
                k = tuple(key[w[p]] for p in shared)
                used = set(key.values())
                for l, cw in idx.get(k, ()):
                    nk = {}; ok = True
                    for s, ch in zip(w, cw):
                        if s == '.' or s in key: continue
                        if ch in used: ok = False; break
                        nk[s] = ch
                    if ok: new.append((sc + l, {**key, **nk}, {**asg, i: cw}))
            new.sort(key=lambda t: -t[0]); states = new[:beam]
            if not states: return []
        res = {}
        for sc, key, asg in states:
            ws = tuple(asg[i] for i in range(n)); res[ws] = self.score(ws)
        return sorted(res.items(), key=lambda t: -t[1])[:top]

def control(S, n, seed, lens):
    """Real word runs of the given lengths, taken from the corpus, each under a random key."""
    rnd = random.Random(seed); p = corpus()
    size = os.path.getsize(p); runs = []
    with open(p, 'rb') as fh:
        t0 = time.time()
        while len(runs) < n and time.time() - t0 < 25:
            fh.seek(rnd.randrange(size - 400000)); w = lm.norm(fh.read(400000).decode('utf-8', 'replace'), 'early').split()
            hits = [w[i:i + 7] for i in range(len(w) - 7) if all(abs(len(w[i + j]) - lens[j]) <= 1 for j in range(7))
                    and abs(sum(map(len, w[i:i + 7])) - sum(lens)) <= 2 and all(x in S.uni for x in w[i:i + 7])]
            rnd.shuffle(hits); runs += hits[:4]
    al = 'abcdefghijklmnopqrstuvwxyz'
    exact = words_ok = tot = 0; rows = []
    for ws in runs[:n]:
        k = dict(zip(al, rnd.sample(al, 26))); enc = [''.join(k[c] for c in w) for w in ws]
        # leave-one-out: the run's own pairs are removed once, so that it does not vouch for itself
        saved = {}
        for a, b in zip(ws, ws[1:]):
            q = a + ' ' + b
            if q in S.bi: saved.setdefault(q, S.bi[q]); S.bi[q] -= 1
        r = S.solve(enc); S.bi.update(saved)
        best = r[0][0] if r else ('',) * 7
        ok = sum(a == b for a, b in zip(best, ws)); exact += ok == 7; words_ok += ok; tot += 7
        rows.append({'truth': ' '.join(ws), 'found': ' '.join(best), 'words_right': ok, 'margin': round(r[0][1] - r[1][1], 2) if len(r) > 1 else None})
    return {'lengths': lens, 'n': len(rows), 'whole_line_right': exact, 'words_right': words_ok, 'words': tot, 'rows': rows}

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); cmd = sys.argv[1]
    if cmd == 'build': build()
    elif cmd == 'solve':
        S = Solver(); out = {}
        for k, ws in LINES.items():
            t = time.time(); r = S.solve(ws); out[k] = [{'text': ' '.join(a), 'score': round(b, 2)} for a, b in r]
            print(k, round(time.time() - t, 1), 's'); [print('   ', x['score'], x['text']) for x in out[k]]
        json.dump(out, open(os.path.join(HERE, 'solve_result.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    else:
        S = Solver(); name, n, seed = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
        r = control(S, n, seed, [len(w) for w in LINES[name]])
        json.dump(r, open(os.path.join(HERE, f'control_{name}.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
        print(name, r['n'], 'lines; whole line right', r['whole_line_right'], '; words right', r['words_right'], 'of', r['words'])
        for x in r['rows'][:6]: print('  ', x)
