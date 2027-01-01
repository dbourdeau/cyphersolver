"""Apply the key to transcription.txt and count what is read. Python standard library only.

    python decode.py           writes the decryption files, the unedited output of the key
    python decode.py --check   makes them again, compares, and checks words.tsv and the readings against them

A number without a value is shown as "?". In a reading a word with [ ] departs from the key or is open: it counts as a hole.
{ } = in clear on the page, not counted."""
import csv, pathlib, re, sys, unicodedata
H = pathlib.Path(__file__).resolve().parent
DOCS = {'10908 p. 4': ('key_rocha.tsv', 'rocha')}  # document: (key file, ending of its text files)


def text(name): return (H / name).read_text(encoding='utf-8')


def rows(name): return list(csv.DictReader([l for l in text(name).splitlines() if l[:1] != '#'], delimiter='\t'))


# 121 = fuerza comes from the clear copies of the telegram of 31 December 1872 (key_5893.tsv), added on 1 January 2027
def key(doc): return {'121': 'fuerza', **{r['cipher']: r['plain'] for r in rows(DOCS[doc][0]) if r['plain'] != '?'}}


def body(doc):
    """The lines of one document: everything between its @ line and the next."""
    return re.split(r'^@(.+)$', text('transcription.txt'), flags=re.M)[1:][2 * list(DOCS).index(doc) + 1].strip('\n')


def units(s): return re.sub(r'[{][^}]*[}]', ' ', s).split()


def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z')


def output(doc):
    K = key(doc)
    out = [p if p[:1] == '{' else ''.join(K.get(u, '?') for u in p.split()) for p in re.split(r'([{][^}]*[}])', body(doc).replace('\n', ' '))]
    return '# Output of the key, not corrected. Words in { } stand in clear on the page.\n' + ' '.join(p for p in out if p) + '\n'


def reading(doc): return '\n'.join(l for l in text(f'reading_{DOCS[doc][1]}.md').splitlines() if l[:1] != '#')


if __name__ == '__main__':
    for doc, (_, end) in DOCS.items():
        if '--check' not in sys.argv:
            open(H / f'decryption_{end}.txt', 'w', encoding='utf-8', newline='\n').write(output(doc)); continue
        K, W = key(doc), [w for w in rows('words.tsv') if w['document'] == doc]
        assert text(f'decryption_{end}.txt') == output(doc), 'decryption differs'
        assert [u for w in W for u in units(w['cipher'])] == units(body(doc)), 'words.tsv does not cover the transcription'
        R = [w for w in re.sub(r'[{][^}]*[}]', ' ', reading(doc)).split() if fold(w)]
        assert len(R) == len(W), (len(R), len(W))
        for w, r in zip(W, R):
            out = ''.join(K.get(u, '?') for u in units(w['cipher']))
            assert out == w['key output'], (w, out)
            assert fold(r) == fold(w['reading']), (r, w['reading'])
            assert (out == fold(r)) == (w['status'] == 'read') == ('[' not in r), (r, out, w['status'])
        n = sum(w['status'] == 'read' for w in W)
        print(f'{doc}: {len(units(body(doc)))} numbers; {n} of {len(W)} cipher words straight from the key, {len(W) - n} holes')
