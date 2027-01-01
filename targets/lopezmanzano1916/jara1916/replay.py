"""Adapter for docs/_replay.py: key.tsv on the numbers of telegrams A and B, against the cipher passages (between the
double brackets) of texts/reading_a.md and texts/reading_b.md. Word limits from words.txt, as in count_words.py."""
import pathlib, re
D = pathlib.Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {'44': ['com']}   # con is written com before p: compañías
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.tsv', 'reading': 'texts/reading_a.md, texts/reading_b.md'}


def _lines(p): return (D / p).read_text(encoding='utf-8').splitlines()


def mechanical():
    K = dict(l.split('\t')[:2] for l in _lines('key.tsv') if l[:2].isdigit())
    num, words = {'A': [], 'B': []}, {'A': [], 'B': []}
    for l in _lines('transcription.tsv'):
        if not l or l[0] == '#': continue
        i, t = l.split('\t')
        num['A' if int(i.split('.')[0]) < 17 else 'B'] += [x.rstrip('?') for x in t.split() if x != '=']
    for l in _lines('words.txt'):
        if l[:2] in ('A\t', 'B\t'): words[l[0]] += [w.partition('=')[0].rstrip('?') for w in l[2:].split()]
    out = []
    for T in 'AB':
        j, W = 0, []
        for raw in words[T]:
            s, w = '', []
            while len(s) < len(raw):
                s += K.get(num[T][j], '[' + num[T][j] + ']'); w.append((num[T][j], K.get(num[T][j]))); j += 1
            assert s == raw, (T, s, raw)
            W.append(w)
        assert j == len(num[T])
        out.append((T, W))
    return out


def reading():
    out = {}
    for T in 'AB':
        s = '\n'.join(_lines(f'texts/reading_{T.lower()}.md')).split('\n## ')[0]
        out[T] = ' '.join(re.findall('⟦(.*?)⟧', s, re.S)).replace('(?)', '')
    return out
