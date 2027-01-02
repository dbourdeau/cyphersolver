"""Apply key.tsv to transcription.txt and count what the key reads. Python standard library only.

    python decode.py           writes decryption.txt, the output of the key with nothing corrected
    python decode.py --check   makes it again, compares, and checks words.tsv and reading.md against it

words.tsv, status: key = the key gives every letter of the word; clear text = one or more letters differ, and the
clear text of the time shows the word; hole = they differ and it does not; filler = letters added to fill the last group."""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent


def text(n): return (H / n).read_text(encoding='utf-8')


def table(n): return list(csv.DictReader(text(n).splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))


def key(): return {(r['code word'], r['alphabet'], r['cipher']): {'-': '', '?': None}.get(r['letter'], r['letter']) for r in table('key.tsv')}


WORDS = {'no. 393': 'FOPURA', 'SP.F.1007': 'FULIRO', 'no. 18': 'RUFILA'}   # text: code word ('-' = none)


def runs():
    """{text: [run, ...]}; a run is a list of cipher signs between clear words, across line and page ends."""
    out, cur = {}, None
    for l in text('transcription.txt').splitlines():
        if l.startswith('# == '):
            cur = out.setdefault(l[5:], [[]])
        elif l and l[0] != '#':
            for p in re.split(r'(\{[^}]*\})', l.split(':', 1)[1]):
                if p[:1] == '{':
                    if cur[-1]: cur.append([])
                else:
                    cur[-1] += re.findall(r'[A-Za-z]', p)
    return {t: [r for r in R if r] for t, R in out.items()}


# Private men named in the telegrams: (text, run, first sign) -> number of signs. Of these words only the first letter is
# written to decryption.txt and words.tsv (the rest as dots), so that the files do not name them (2 January 2027).
PRIVATE = {('no. 393', 1, 0): 8, ('no. 393', 1, 8): 7, ('no. 393', 3, 0): 4, ('no. 393', 9, 2): 7, ('SP.F.1007', 3, 12): 7,
           ('no. 18', 1, 0): 8, ('no. 18', 3, 0): 7, ('no. 18', 9, 38): 8}


def mask(t, n, s):
    """s = output of the key for run n of text t, one letter for each sign."""
    for (a, b, i), k in PRIVATE.items():
        if (a, b) == (t, n): s = s[:i + 1] + '.' * (k - 1) + s[i + k:]
    return s


def value(K, t, i, c):
    w = WORDS[t]
    return K.get((w, str(i % 5 + 1) if ('yes' == 'yes') else '-', c))


def output():
    K = key(); o = ['# Output of the key, not corrected. One line for each run of cipher between clear words. ? = no value. Names of private men: first letter and dots.']
    for t, R in runs().items():
        o.append('# == ' + t)
        o += [mask(t, n, ''.join({None: '?', '': ''}.get(v, v) for v in (value(K, t, i, c) for i, c in enumerate(r)))) for n, r in enumerate(R, 1)]
    return '\n'.join(o) + '\n'


def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z')


def readings():
    """{text: [word, ...]} of the words of reading.md that stand for cipher."""
    out = {}
    for p in re.split(r'(?m)^## ', text('reading.md'))[1:]:
        t, b = p.split('\n', 1); out[t.strip()] = [w for w in re.sub(r'\{[^}]*\}', ' ', b).split() if fold(w)]
    return out


if __name__ == '__main__':
    if '--check' not in sys.argv:
        (H / 'decryption.txt').write_text(output(), encoding='utf-8'); sys.exit()
    assert text('decryption.txt') == output(), 'decryption.txt differs'
    K, W, R, D = key(), table('words.tsv'), runs(), readings()
    for t in R:
        X = [w for w in W if w['text'] == t]; D[t] = iter(D[t])
        for n, r in enumerate(R[t], 1):
            Y = [w for w in X if w['run'] == str(n)]
            assert [c for w in Y for c in w['cipher'].split()] == r, (t, n, 'words.tsv does not cover the run')
            i = 0
            for w in Y:
                u = w['cipher'].split(); o = ''.join({None: '?'}.get(v, v) for v in (value(K, t, i + j, c) for j, c in enumerate(u))); i += len(u)
                private = (t, n, i - len(u)) in PRIVATE
                if private: o = o[0] + '.' * (len(u) - 1)
                assert o == w['key output'], (t, w, o)
                if w['status'] == 'filler': continue
                d = next(D[t]); assert fold(d) == fold(w['reading']), (t, d, w)
                if private: continue   # an initial in the reading; the status was set before the names were shortened
                assert (o == fold(d)) == (w['status'] == 'key') == ('[' not in d), (t, d, w)
        assert next(D[t], None) is None, (t, 'reading.md has more words')
    for t in list(R) + (['all'] if len(R) > 1 else []):
        X = [w for w in W if (t == 'all' or w['text'] == t) and w['status'] != 'filler']; n = len(X); c = lambda f: sum(map(f, X))
        k, o = c(lambda w: w['status'] == 'key'), c(lambda w: w['status'] == 'clear text')
        print(f"{t}: {n} cipher words; {k} straight from the key ({k / n:.3f}); with {o} more that the clear text of the time shows, {k + o} ({(k + o) / n:.3f}); holes {n - k - o}. "
              f"Preferred shapes only: first copy {c(lambda w: w['first copy, preferred shapes'] == '1')}, second copy {c(lambda w: w['second copy, preferred shapes'] == '1')}. "
              f"Key words with no doubtful shape: {c(lambda w: w['status'] == 'key' and not w['holds a doubtful shape'])}"
              + (f". Every value also seen in another word: {c(lambda w: w['every value also seen in another word'] == '1')}" if 'every value also seen in another word' in W[0] else ''))
