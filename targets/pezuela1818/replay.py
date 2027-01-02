"""Apply key.tsv to transcription.txt, nothing edited, compare with decryption.txt, and count the reading.
    python targets/pezuela1818/replay.py [--write]
Also the adapter for docs/_replay.py. A word divided over a printed line is joined."""
import pathlib, re, sys, unicodedata
D = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def key():
    return dict(l.split('\t') for l in (D / 'key.tsv').read_text(encoding='utf-8').splitlines()
                if l.strip() and not l.startswith(('#', 'cipher\t')))


def lines():
    return [l.split('\t') for l in (D / 'transcription.txt').read_text(encoding='utf-8').splitlines()
            if l.strip() and not l.startswith('#')]


def words():
    return re.findall(r'[^\W\d_]+', re.sub(r'-\n', '', '\n'.join(s for _, s in lines())).lower())


def mechanical():
    k = key()
    return [('letter', [[(c, k.get(c)) for c in w] for w in words()])]


def reading():
    s = (D / 'reading.md').read_text(encoding='utf-8')
    return {'letter': ' '.join(s.split('<!-- replay -->')[1].split('<!-- /replay -->')[0].replace('—', ' ').split())}


def fold(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isascii() and c.isalpha())


if __name__ == '__main__':
    k = key()
    text = ''.join(i + '\t' + ''.join(k.get(c, c) for c in s.lower()) + '\n' for i, s in lines())
    f = D / 'decryption.txt'
    if '--write' in sys.argv:
        f.write_text('# Decryption: key.tsv applied to transcription.txt letter by letter, nothing edited (replay.py).\n' + text, encoding='utf-8')
    body = ''.join(l + '\n' for l in f.read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    print(text, end=''); print('decryption.txt matches:', body == text)
    r, w = reading()['letter'].split(), words()
    assert len(r) == len(w), (len(r), len(w))
    exact = sum(fold(a) == ''.join(k[c] for c in b) for a, b in zip(r, w))
    print(f'cipher words {len(w)}; given in full by the key {exact} = {exact / len(w):.3f}; with a letter from the printed decipherment {len(w) - exact}')
    assert all(('[' in a) == (fold(a) != ''.join(k[c] for c in b)) for a, b in zip(r, w))
    sys.exit(0 if body == text else 1)
