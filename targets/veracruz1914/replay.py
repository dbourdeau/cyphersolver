"""Key replay and audit for the two telegrams of 28 April 1914 (DLXXIII.2.41.1-41, Clave nº 99; DLXXIII.2.41.19-41,
the presidential table). Each telegram has its own table (clave99-key.tsv, huerta-key.tsv), recovered from the other
telegram's clear text (PR #2592). Adapter for docs/_replay.py; run directly to write the decryptions and validation.tsv
(--write) or to check them and the counts in profile.json (no argument)."""
import csv
import json
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parent
DOCS = ('clave99', 'huerta')
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': [f'{d}-key.tsv' for d in DOCS],
           **{k: [f'{d}-{k}.txt' for d in DOCS] for k in ('transcription', 'reading')}}
GROUP = re.compile(r'\d+')


def text(name):
    return (ROOT / name).read_text(encoding='utf-8')


def table(doc):
    return {r['code']: r['plain'] for r in csv.DictReader(text(f'{doc}-key.tsv').splitlines(), delimiter='\t')}


def body(doc):
    return [s for s in text(f'{doc}-transcription.txt').splitlines() if s.strip() and not s.startswith('#')]


def runs(doc):
    """Unbroken stretches of cipher: clear text in braces ends a stretch, a line or page break does not."""
    out, cur = [], []
    for s in body(doc):
        for part in re.split(r'(\{[^}]*\})', s):
            if part.startswith('{'):
                if cur:
                    out.append(cur)
                cur = []
            else:
                cur += GROUP.findall(part)
    if cur:
        out.append(cur)
    return out


def mechanical():
    return [(d, [[(g, table(d).get(g)) for g in run] for run in runs(d)]) for d in DOCS]


def spans(doc):
    return re.findall('⟦([^⟧]+)⟧', text(f'{doc}-reading.txt'))


def reading():
    return {d: ' '.join(spans(d)) for d in DOCS}


def words(doc):
    """(word, hole) for every cipher word in the reading: a word with [ ] (a letter the key does not give, or a group
    with no value) is a hole."""
    return [(w, '[' in w) for s in spans(doc) for w in s.split()]


def audit(write=False):
    pairs = ['# model: es-modern',
             '# source: clave99-transcription.txt, huerta-transcription.txt, clave99-key.tsv, huerta-key.tsv',
             '# note: the two telegrams have different tables; their groups carry a prefix (C, H) so the types stay apart.',
             '# note: BREAK separates stretches of cipher divided by clear text; groups with no value are left out (?).']
    totals = {}
    for doc, rows in mechanical():
        key = table(doc)
        decoded = ['-'.join(g for g, v in row) + '\t' + ''.join(v if v else f'[{g}]' for g, v in row) for row in rows]
        check(f'{doc}-decryption.tsv', [f'# {doc}: cipher groups of each stretch, then the key applied unchanged ([n] = a group with no value)'] + decoded, write)
        for i, row in enumerate(rows):
            if i:
                pairs.append('BREAK\t?')
            pairs.extend(f'{doc[0].upper()}{g}\t{v if v else "?"}' for g, v in row)
        pairs.append('BREAK\t?')
        ws = words(doc)
        n, holes = len(ws), sum(h for w, h in ws)
        totals[doc] = (n, holes, round((n - holes) / n, 4))
        print(doc, sum(map(len, rows)), 'groups,', n - holes, 'of', n, 'cipher words, holes =', holes, [w for w, h in ws if h])
    check('validation.tsv', pairs[:-1], write)
    if not write:
        out = json.loads(text('profile.json'))['outcome']
        for t in out['texts']:
            assert totals[t['doc']] == (t['cipher_words'], t['holes'], t['read_share']), (t['doc'], totals[t['doc']])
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
    audit(write='--write' in sys.argv)
