"""Apply key.tsv to transcription.txt and count what the key reads. Python standard library only.

    python decode.py           writes decryption.txt, the output of the key with nothing corrected
    python decode.py --check   makes it again, compares, checks words.tsv and reading.md against it, and counts

words.tsv, status: key = the key gives every letter of the word; clear text = one or more letters differ or are lost,
and the clear text of the time shows the word; hole = they differ or are lost and it does not."""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
END = ' at the end of a word'


def text(n): return (H / n).read_text(encoding='utf-8')


def table(n): return list(csv.DictReader(text(n).splitlines(), delimiter='\t', quoting=csv.QUOTE_NONE))


def key(): return {r['sign']: r['value'] for r in table('key.tsv')}


def units(K, word):
    """[(sign, value), ...]; one sign has a second value when it ends a word of more than one sign."""
    n = len(word)
    return [(c + END, K[c + END]) if i == n - 1 > 0 and c + END in K else (c, K[c]) for i, c in enumerate(word)]


def decode(K, word): return ''.join(v for _, v in units(K, word))


def docs():
    """{text: [(line, [word or {clear}, ...]), ...]}"""
    out, cur = {}, None
    for l in text('transcription.txt').splitlines():
        if l.startswith('# == '): cur = out.setdefault(l[5:], [])
        elif l and l[0] != '#':
            n, b = l.split(': ', 1); cur.append((n, re.findall(r'\{[^}]*\}|[A-Z0]+|[:.]', b)))
    return out


def cipher(p): return p[0] not in '{:.'


def words(): return {t: [(n, p) for n, ps in L for p in ps if cipher(p)] for t, L in docs().items()}


def output():
    K = key(); o = ['# Output of the key, not corrected, line by line. { } = in clear on the page. ? = no value.']
    for t, L in docs().items():
        o.append('# == ' + t)
        o += [n + ': ' + ' '.join(decode(K, p) if cipher(p) else p for p in ps) for n, ps in L]
    return '\n'.join(o) + '\n'


def readings():
    """{text: reading without the words in clear}"""
    return {p.split('\n', 1)[0].strip(): ' '.join(re.sub(r'\{[^}]*\}|\[\.\.\. \d+\]', ' ', p.split('\n', 1)[1].split('\n\nClear note')[0]).replace(':', ' ').replace(' .', ' ').split())
            for p in re.split(r'(?m)^## ', text('reading.md'))[1:]}


def bare(s): return re.sub(r'(?<!\.)\.(?!\.)', '', s).replace(' ', '')


if __name__ == '__main__':
    if '--check' not in sys.argv:
        (H / 'decryption.txt').write_text(output(), encoding='utf-8'); sys.exit()
    assert text('decryption.txt') == output(), 'decryption.txt differs'
    K, W, R, D = key(), table('words.tsv'), words(), readings(); S = []
    for t in R:
        X = [w for w in W if w['text'] == t]
        assert [(w['line'], w['cipher']) for w in X] == R[t], (t, 'words.tsv does not cover the cipher words')
        for w in X:
            o = decode(K, w['cipher']); r = w['reading'].replace(' ', '')
            assert o == w['key output'], w
            assert (o == r) == (w['status'] == 'key') and ('[...]' in r) == (w['status'] == 'hole') and (w['status'] == 'key' or '[' in r), w
        assert bare(''.join(w['reading'] for w in X)) == bare(D[t]), (t, 'reading.md differs from words.tsv')
        S.append((t, X))
    late = {s for s, r in ((r['sign'], r) for r in table('key.tsv')) if r['from'].startswith('found later')}
    for t, X in S + [('all', W)]:
        n = len(X); k = [w for w in X if w['status'] == 'key']; c = sum(w['status'] == 'clear text' for w in X)
        new = sum(any(u in late for u, _ in units(K, w['cipher'])) for w in k)
        print(f"{t}: {n} cipher words, {sum(len(w['cipher']) for w in X)} signs; {len(k)} straight from the key ({len(k) / n:.3f}), {len(k) - new} without the values found later ({(len(k) - new) / n:.3f}); "
              f"with {c} more that the clear text of the time shows, {len(k) + c} ({(len(k) + c) / n:.3f}); holes {n - len(k) - c}. Key words with no remark on a sign: {sum(not w['note on the signs'] for w in k)}")
