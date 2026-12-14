"""Resolve a shape-class transliteration of the Cod. 1134 charm hand with a language model.

A transliteration line is written word by word in class codes: a lowercase letter is a sign whose value is
certain; an UPPERCASE code is a sign known only up to a class of confusable letters (CLASSES below); '?' is
an unread sign (any letter); ':' is i; '9' is con/cum; '~' is an abbreviation mark (kept, not expanded).
Each word is expanded to every reading its classes allow, scored with a character n-gram model from lang/
(plus a bonus for words in the lexicon), and a beam over the line keeps the best joint readings.

python tools/classdecode.py <model> <file> [--top 3] [--lex lexicon.txt]
  file: rows 'c182 L05 | CLASS TRANSLITERATION' (only the second field is used).
Prints, per line: the best reading, and for each word its top alternatives with scores.
"""
import sys, os, re, itertools, math, argparse
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))
from lang import lm

CLASSES = {
    'A': 'ar',      # Z sign: a, or r rotunda after o
    'E': 'edo',     # the bowl-with-stem group: e (short stem), d (tall stem), o by some readers
    'L': 'ltsf',    # tall stems: l small hook, t bar at x-height, s big flag, f Y/F arms
    'N': 'nu',      # stem + diagonal: n or u/v
    'R': 'r&',      # 4 sign: r (x-height, descender) or et (& = et, standalone)
    'G': 'gh',      # loop over z-foot vs narrow zigzag
    'C': 'ct',      # c / t confusion reported in another pass
    'O': 'og',      # 9-shape: o (small) or g (descender), lectionary hand
    '?': 'abcdefghilmnopqrstux',
}
SPECIAL = {':': 'i', '9': 'con'}


def expand(word, cap=4000):
    parts = []
    for ch in word:
        if ch in CLASSES:
            parts.append(list(CLASSES[ch]))
        elif ch in SPECIAL:
            parts.append([SPECIAL[ch]])
        elif ch == '~':
            parts.append([''])
        else:
            parts.append([ch])
    n = 1
    for p in parts:
        n *= len(p)
    if n > cap:
        return None
    out = set()
    for combo in itertools.product(*parts):
        out.add(''.join(combo).replace('&', 'et'))
    return sorted(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('model'); ap.add_argument('file')
    ap.add_argument('--top', type=int, default=3); ap.add_argument('--lex')
    ap.add_argument('--beam', type=int, default=40)
    ap.add_argument('--corpus', nargs='*', help='text files for a word-frequency prior')
    a = ap.parse_args()
    m = lm.load(a.model)
    scheme = {'la': 'latin'}.get(a.model, 'early')
    lex = set()
    import collections, glob
    uni = collections.Counter()
    for f in a.corpus or []:
        for w in re.findall(r'[a-z]+', lm.norm(open(f, encoding='utf-8', errors='ignore').read()[:30000000], scheme)):
            uni[w] += 1
    N = sum(uni.values()) or 1
    if a.lex:
        lex = {w.strip().lower() for w in open(a.lex, encoding='utf-8') if w.strip()}

    def tot(t):
        x = m.encode(lm.norm(t, scheme))
        return m.score_idx(x)

    def wscore(prefix, w):
        pre = (prefix or 'et') + ' '
        prior = math.log((uni[w] + 0.1) / N) + 12 if uni else 0.0
        return tot(pre + w + ' et') - tot(pre + 'et') + (4.0 if w in lex else 0.0) + 0.5 * prior

    for row in open(a.file, encoding='utf-8'):
        if '|' not in row or row.startswith('#'):
            continue
        f = [x.strip() for x in row.split('|')]
        tag, tr = f[0], f[1]
        words = [w for w in re.split(r'\s+', tr) if w]
        beam = [(0.0, '')]
        alts = []
        for w in words:
            if not re.search(r'[A-Z?]', w):
                cands = [w.replace(':', 'i').replace('9', 'con').replace('~', '')]
            else:
                cands = expand(w)
                if cands is None:
                    cands = ['[' + w + ']']
            scored = sorted(((wscore('', c), c) for c in cands), reverse=True)[:12]
            alts.append((w, scored[:a.top]))
            nb = []
            for s, txt in beam:
                ctx = txt[-12:]
                for _, c in scored:
                    nb.append((s + wscore(ctx, c), (txt + ' ' + c).strip()))
            beam = sorted(nb, reverse=True)[:a.beam]
        print(tag, '=>', beam[0][1])
        for w, sc in alts:
            if re.search(r'[A-Z?]', w):
                print('    %-14s %s' % (w, '  '.join('%s(%.1f)' % (c, s) for s, c in sc)))


if __name__ == '__main__':
    main()
