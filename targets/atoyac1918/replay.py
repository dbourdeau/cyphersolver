"""Apply the observed Atoyac values. Run directly to audit the editions and counts."""
import csv
import json
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parent
DOCS = ('gatica', 'rodriguez')
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', **{k: [f'{d}-{k}.txt' for d in DOCS]
                                for k in ('transcription', 'reading')}}


def text(name):
    return (ROOT / name).read_text(encoding='utf-8')


def table():
    rows = csv.DictReader(text('key.tsv').splitlines(), delimiter='\t')
    return {r['group']: r['letter'] for r in rows}


def lines(doc):
    return [s.rstrip('.').split('.') for s in text(f'{doc}-transcription.txt').splitlines()
            if re.fullmatch(r'(?:\d\d\??\.)+', s)]


def mechanical():
    key = table()
    return [(d, [[(g, None if '?' in g else key[g]) for g in line] for line in lines(d)])
            for d in DOCS]


def reading():
    return {d: re.findall('⟦([^⟧]+)⟧', text(f'{d}-reading.txt'))[0] for d in DOCS}


def audit(write=False):
    pairs = ['# model: es-modern', '# source: gatica-transcription.txt, rodriguez-transcription.txt and key.tsv',
             '# note: 10? is damaged. BREAK is a boundary between telegrams, not a cipher group.']
    totals = {}
    for doc, rows in mechanical():
        decoded = []
        if totals:
            pairs.append('BREAK\t?')
        pairs.append('# ' + doc)
        for row in rows:
            decoded.append('.'.join(g for g, v in row) + '.\t' + ''.join(v or '?' for g, v in row))
            pairs.extend(f"{g}\t{v or '?'}" for g, v in row)
        body = reading()[doc]
        expected = re.sub(r'\[.\]', '?', body.lower())
        expected = re.sub('[^a-z?]', '', unicodedata.normalize('NFD', expected))
        assert ''.join(v or '?' for row in rows for g, v in row) == expected
        n = len(body.split())
        holes = sum('[' in w for w in body.split())
        tokens = [g for row in rows for g, v in row]
        totals[doc] = (n, holes, round((n - holes) / n, 4))
        print(doc, len(tokens), 'groups,', n - holes, 'of', n, 'cipher words, holes =', holes)
        check(f'{doc}-decryption.tsv', decoded, write)
    check('validation.tsv', pairs, write)
    if not write:
        out = json.loads(text('profile.json'))['outcome']
        for t in out['texts']:
            assert totals[t['doc']] == (t['cipher_words'], t['holes'], t['read_share'])
        assert set(totals) == {t['doc'] for t in out['texts']}
        total = sum(n for n, _, _ in totals.values())
        firm = total - sum(h for _, h, _ in totals.values())
        print(f'{firm}/{total} sure')
        assert out['fraction_read'] == round(firm / total, 4)


def check(name, rows, write):
    data = '\n'.join(rows) + '\n'
    if write:
        (ROOT / name).write_text(data, encoding='utf-8', newline='\n')
    else:
        assert text(name) == data, name


if __name__ == '__main__':
    import sys
    audit('--write' in sys.argv)
