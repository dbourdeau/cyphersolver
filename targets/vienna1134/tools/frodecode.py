"""Rank candidate readings of doubtful Old French words in the Cod. 1134 charm hand (hand 2) with fro-1200.

Adapted from tools/classdecode.py. Instead of fixed shape classes, every letter of a word marked for expansion
is expanded to its census confusions (readings/g2_census.md), each alternative with a log-penalty taken from the
measured pair accuracy (l/d 87%, l/t 81%, t/s ~80%, o/e 73%, e/d near chance). Candidates are ranked by
    fro-1200 conditional log-probability in the line context
  + the census penalty of every substituted letter
  + a lexicon bonus (word frequency in the fro-1200 corpora, recipe collections and lexicon file).

python tools/frodecode.py <file> [--top 6] [--lex readings/lex_fro.txt]
  file rows:  c179 L09 | token token ... (only the second field is used)
  token syntax:
    plain word         taken as read (no expansion), e.g.  garir
    #word              expand: every letter to its census confusions, e.g.  #doit
    [x/y/z]            inside a word: explicit alternatives, first = census class (no penalty on the first)
    ?                  any letter (flat penalty)
    :                  i;  ~ after a vowel: '', n or m;  p~: par/per/por/pre;  7: et;  Y: s (alt l, f)
Prints the best joint reading of each line and the top candidates for each expanded word.
"""
import sys, os, re, math, argparse, collections, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))
from lang import lm

# census confusions: letter -> [(alternative, log-penalty)]
P_STRONG, P_MID, P_WEAK = -1.9, -1.4, -0.8
CONF = {
    'l': [('t', P_MID), ('d', P_STRONG), ('s', P_MID)],
    't': [('l', P_MID), ('s', P_MID), ('c', P_MID)],
    's': [('t', P_MID), ('f', P_MID), ('l', P_MID)],
    'f': [('s', P_WEAK)],
    'e': [('d', P_WEAK), ('o', -1.0)],
    'd': [('e', P_WEAK), ('l', P_STRONG)],
    'o': [('e', -1.0)],
    'a': [('r', P_MID)],
    'n': [('u', P_MID)],
    'u': [('n', P_MID)],
    'v': [('n', P_MID)],
    'c': [('t', P_MID)],
    'b': [('h', P_MID)],
    'g': [('d', P_STRONG)],
}
ANY = 'abcdefghilmnopqrstuvx'
P_ANY = -2.5
P_ALT = -0.7      # an explicit [x/y] alternative other than the first


def positions(word, expand):
    """word -> list of option lists [(string, penalty)]"""
    out, i = [], 0
    while i < len(word):
        ch = word[i]
        if ch == '[':
            j = word.index(']', i)
            alts = word[i + 1:j].split('/')
            out.append([(a, 0.0 if k == 0 else P_ALT) for k, a in enumerate(alts)])
            i = j + 1
            continue
        if ch == '?':
            out.append([(c, P_ANY) for c in ANY])
        elif ch == ':':
            out.append([('i', 0.0)])
        elif ch == 'Y':
            out.append([('s', 0.0), ('l', P_MID), ('f', P_MID)])
        elif ch == '~':
            if out and out[-1][0][0] == 'p':
                out[-1] = [('par', 0.0), ('per', 0.0), ('por', 0.0), ('pre', 0.0)]
            else:
                out.append([('', 0.0), ('n', 0.0), ('m', -0.3)])
        elif ch == "'":
            pass
        else:
            c = 'u' if ch == 'v' else ch
            opts = [(c, 0.0)]
            if expand:
                prev = out[-1][0][0] if out else ''
                for a, p in CONF.get(ch, []):
                    if ch == 'a' and a == 'r' and prev == 'o':
                        p = 0.0           # Z after o = r rotunda
                    opts.append((a, p))
            out.append(opts)
        i += 1
    return out


class Scorer:
    def __init__(self, model, lexfiles):
        self.m = lm.load(model)
        self.idx = self.m.index
        self.k = self.m.order
        self.cache = {}
        self.freq = collections.Counter()
        reg = json.load(open(os.path.join(lm.HERE, 'models.json'), encoding='utf-8'))[model]
        from lang import corpora
        for sid in set(reg['sources']):
            t = lm.norm(open(corpora.fetch(sid), encoding='utf-8').read(), 'early')
            self.freq.update(t.split())
        self.lex = set()
        for f in lexfiles:
            for w in open(f, encoding='utf-8'):
                w = lm.norm(w.split('#')[0].strip(), 'early')
                if w:
                    self.lex.add(w)

    def lp(self, s):
        """total conditional log-prob of string s (first k-1 chars are context)"""
        if s in self.cache:
            return self.cache[s]
        x = self.m.encode(s)
        v = self.m.score_idx(x)
        self.cache[s] = v
        return v

    def bonus(self, w):
        b = 0.0
        if w in self.lex:
            b += 3.0
        n = self.freq.get(w, 0)
        if n:
            b += min(4.0, 1.0 + 0.6 * math.log(n))
        return b

    def cond(self, ctx, w):
        ctx = (' ' * self.k + ctx)[-(self.k - 1):]
        return self.lp(ctx + w + ' ') - 0.0

    def word_cands(self, ctx, token, width=300):
        expand = token.startswith('#')
        word = token.lstrip('#')
        pos = positions(word, expand)
        beam = [('', 0.0)]
        c0 = (' ' * self.k + ctx + ' ')[-(self.k - 1):]
        for opts in pos:
            nb = []
            for s, p in beam:
                for a, q in opts:
                    t = s + a
                    nb.append((t, p + q))
            # prune by LM of prefix + penalty
            nb = sorted(set(nb), key=lambda z: -(z[1] + self.lp(c0 + z[0])))[:width]
            beam = nb
        out = {}
        for s, p in beam:
            sc = self.lp(c0 + s + ' ') + p + self.bonus(s)
            if s not in out or out[s] < sc:
                out[s] = sc
        return sorted(((v, s) for s, v in out.items()), reverse=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file')
    ap.add_argument('--model', default='fro-1200')
    ap.add_argument('--top', type=int, default=6)
    ap.add_argument('--lex', nargs='*', default=[])
    ap.add_argument('--beam', type=int, default=30)
    a = ap.parse_args()
    S = Scorer(a.model, a.lex)
    for row in open(a.file, encoding='utf-8'):
        if '|' not in row or row.startswith('#'):
            continue
        tag, tr = [x.strip() for x in row.split('|')[:2]]
        toks = tr.split()
        beam = [(0.0, '')]
        alts = []
        for t in toks:
            if t == '7':
                t = 'et'
            nb = []
            first = None
            for s, txt in beam[:a.beam]:
                cands = S.word_cands(txt[-8:], t)[:12]
                if first is None:
                    first = cands
                for v, c in cands:
                    nb.append((s + v, (txt + ' ' + c).strip()))
            beam = sorted(nb, reverse=True)[:a.beam]
            if t.startswith('#') or '?' in t or '[' in t:
                alts.append((t, first[:a.top]))
        print(tag, '=>', beam[0][1])
        for t, cs in alts:
            print('    %-16s %s' % (t, '  '.join('%s(%.1f)' % (c, v) for v, c in cs)))
        sys.stdout.flush()


if __name__ == '__main__':
    main()
