"""Apply key.tsv to transcription.txt and count what is read. Python standard library only.

    python decode.py           writes decryption.txt, the unedited output of the key
    python decode.py --check   makes it again, compares, and checks words.tsv and reading.md against it

key.tsv is the reciprocal key of 13 pairs, taken from Galván's telegram of 16 June 1923 (key_telegram.txt).
In reading.md a word in [ ] departs from the key: it counts as a hole. { } = in clear on the page, not counted."""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent


def text(name): return (H / name).read_text(encoding='utf-8')


def key(): return {l.split('\t')[0]: l.split('\t')[1] for l in text('key.tsv').splitlines()[1:] if l.strip()}


def lines(): return [l for l in text('transcription.txt').splitlines() if l and l[0] != '#']


def units(s): return list(re.sub(r'[{][^}]*[}]|[^a-z{}]', '', s))


def words(): return list(csv.DictReader(text('words.tsv').splitlines(), delimiter='\t'))


def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z')


def reciprocal(K): return all(K[K[c]] == c for c in K)


def output():
    K = key()
    body = '\n'.join(''.join(p if p[:1] == '{' else ''.join(K.get(c, '?') if c.isalpha() else c for c in p) for p in re.split(r'([{][^}]*[}])', l)) for l in lines())
    return '# Output of the key, not corrected. Words in { } stand in clear on the page.\n' + body + '\n'


if __name__ == '__main__':
    if '--check' not in sys.argv:
        open(H / 'decryption.txt', 'w', encoding='utf-8', newline='\n').write(output()); sys.exit()
    K, W = key(), words()
    assert len(K) == 26 and reciprocal(K), 'key.tsv is not a reciprocal key of 26 letters'
    assert text('decryption.txt') == output(), 'decryption.txt differs'
    assert [u for w in W for u in units(w['cipher'])] == [u for l in lines() for u in units(l)], 'words.tsv does not cover the transcription'
    R = [w for w in re.sub(r'[{][^}]*[}]', ' ', '\n'.join(l for l in text('reading.md').splitlines() if l[:1] != '#')).split() if fold(w)]
    assert len(R) == len(W), (len(R), len(W))
    for w, r in zip(W, R):
        out = ''.join(K.get(u, '?') for u in units(w['cipher']))
        assert out == w['key output'], w
        assert fold(r) == fold(w['reading']), (r, w['reading'])
        assert (out == fold(r)) == (w['status'] == 'read') == ('[' not in r), (r, out, w['status'])
    n = sum(w['status'] == 'read' for w in W)
    both = sum(w['status'] == 'read' and not w['letters doubtful on the image'] for w in W)
    L = [u for l in lines() for u in units(l)]
    good = sum(K[u] == c for w in W for u, c in zip(units(w['cipher']), fold(w['reading'])))
    print(f"{len(L)} cipher letters, {good} as the key gives them; {n} of {len(W)} cipher words straight from the key ({n / len(W):.3f}), "
          f"{len(W) - n} hole; {both} of {len(W)} if the words that hold a letter of doubtful shape are left out")
