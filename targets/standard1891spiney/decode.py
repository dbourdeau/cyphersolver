"""Apply key.tsv to words.tsv (the notice cut into words) and compare with transcription.txt.
Exact = every cipher letter can stand for the plain letter under the key. Writes decryption.txt; --check compares."""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
KEY = {r['cipher']: r['plain'].split('|') for r in csv.DictReader((H / 'key.tsv').open(encoding='utf-8'), delimiter='\t') if r['plain'] != '-'}
WORDS = list(csv.DictReader((H / 'words.tsv').open(encoding='utf-8'), delimiter='\t'))
N_WORDS, N_EXACT, N_IMAGE = 54, 45, 42
letters = lambda s: re.sub('[^a-z]', '', s.lower())


def literal(c):
    """What the key gives for a cipher word; letters with two values in ( )."""
    return ''.join((v[0] if len(v) == 1 else '(%s)' % '/'.join(v)) for v in (KEY.get(x, ['?']) for x in letters(c)))


def exact(c, p):
    c, q = letters(c), letters(p)
    return '[' not in p and len(c) == len(q) and all(y in KEY.get(x, []) for x, y in zip(c, q))


def build():
    page = ''.join(l for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    assert letters(page) == ''.join(letters(w['cipher']) for w in WORDS)
    n = len(WORDS); ok = [exact(w['cipher'], w['reading']) for w in WORDS]
    bad = [w for w, k in zip(WORDS, ok) if not k]
    assert all('[' in w['reading'] for w in bad), bad
    img = sum(k and w['note'].startswith('image') for w, k in zip(WORDS, ok))
    out = ['# What the key gives, word for word; a letter with two values is shown as (i/h).'] + [' '.join(literal(w['cipher']) for w in WORDS)]
    return '\n'.join(out) + '\n', n, sum(ok), img


if __name__ == '__main__':
    t, n, k, img = build()
    f = H / 'decryption.txt'
    if '--check' in sys.argv:
        assert f.read_text(encoding='utf-8') == t and (n, k, k - img) == (N_WORDS, N_EXACT, N_IMAGE), (n, k, img)
    else:
        f.write_text(t, encoding='utf-8')
    print('cipher words %d, exact %d (%.1f%%), without words that rest on a doubtful letter %d; cipher letters %d' % (n, k, 100 * k / n, k - img, sum(len(letters(w['cipher'])) for w in WORDS)))
