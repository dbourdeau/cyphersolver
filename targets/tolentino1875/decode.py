"""Apply key.tsv to the transcription and count what is read. Python standard library only.

    python decode.py           writes the decryption, the unedited output of the key
    python decode.py --check   makes it again, compares, and checks the word table and the reading against it

"?" = a sign without a value in the key. In the reading a word with [ ] departs from the key or is open: it counts as
a hole. word° (status clear copy, 14 September only) = the letters do not give the word exactly, but the telegram of
21 September 1875 (targets/tolentino1875b) repeats the message and has a clear text of the time; no hole. { } = in clear on the page, not counted. The letter for i also stands for y."""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
DOCS = ('_0906', '_0914')


def text(name): return (H / name).read_text(encoding='utf-8')


def key(): return {l.split('\t')[0]: l.split('\t')[1] for l in text('key.tsv').splitlines()[1:]}


def lines(d): return [l for l in text(f'transcription{d}.txt').splitlines() if l and l[0] != '#']


def body(d): return '\n'.join(lines(d))


def units(s): return re.findall(r'[a-z0-9]', re.sub(r'[{][^}]*[}]|[^a-z0-9{}]', '', s.lower()))


def words(d): return list(csv.DictReader(text(f'words{d}.tsv').splitlines(), delimiter='\t'))


def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z').replace('y', 'i')


def plain(d): return re.sub(r'[{][^}]*[}]', ' ', '\n'.join(l for l in text(f'reading{d}.md').splitlines() if l[:1] != '#'))


def output(d):
    K = key()
    s = ''.join(p if p[:1] == '{' else re.sub(r'[A-Za-z0-9]', lambda m: K.get(m[0].lower(), '?'), p) for p in re.split(r'([{][^}]*[}])', body(d)))
    return '# Output of the key, not corrected. Words in { } stand in clear on the page.\n' + s + '\n'


if __name__ == '__main__':
    for d in DOCS:
        if '--check' not in sys.argv:
            open(H / f'decryption{d}.txt', 'w', encoding='utf-8', newline='\n').write(output(d)); continue
        K, W = key(), words(d)
        assert text(f'decryption{d}.txt') == output(d), 'decryption differs'
        assert [u for w in W for u in units(w['cipher'])] == units(body(d)), 'the word table does not cover the transcription'
        R = re.findall(r'\[[^\]]*\]|[^\W\d_]+°?', plain(d))
        assert len(R) == len(W), (len(R), len(W))
        for w, r in zip(W, R):
            out = ''.join(K.get(u, '?') for u in units(w['cipher']))
            assert out == w['key output'] and fold(r) == fold(w['reading']), (w, r)
            assert (fold(out) == fold(r) and '?' not in out) == (w['status'] == 'read') == ('[' not in r and '°' not in r), (r, out, w['status'])
            assert (w['status'] == 'clear copy') == ('°' in r), (r, w['status'])
        n = sum(w['status'] == 'read' for w in W); k = sum(w['status'] == 'clear copy' for w in W); c = sum(w['status'] == 'read' and not w['letters doubtful on the image'] for w in W)
        print(f"{d.strip('_') or '0921'}: {len(units(body(d)))} signs; {n} of {len(W)} cipher words straight from the key ({n / len(W):.3f}), {k} from the clear text of the time, {len(W) - n - k} holes; without words that hold a doubtful letter {c} of {len(W)}")
