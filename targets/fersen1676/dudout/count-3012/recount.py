#!/usr/bin/env python3
"""Count of the letters of July 1676 with the words of the time (rule of PR #4889).

Checks holes.tsv against the readings (every marked word of 13 July, and those among the glossed
words of 17 July, in order), the transcriptions (the numbers stand on the line named) and key.tsv
(the letters it gives), then prints the counts. Run: python3 -I recount.py
"""
import csv
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
# text: cipher words, holes by the key alone, as published in profile.json
PUBLISHED = {'0710': (241, 25), '0711': (143, 20), '0711dup': (143, 12), '0713': (348, 31),
             '0717': (378, 35), '0719': (130, 19), '1676ps': (19, 0)}
# words spelled by the key for which the clear of 13 July has another word or none
AGAINST = {'0713': {8: 'undt', 90: 'e', 164: 'verbitterung'}}


def words(doc):
    t = (ROOT / f'reading_{doc}.txt').read_text(encoding='utf-8')
    t = '\n'.join(l for l in t.splitlines() if not l.startswith(('#', '<!--')))
    t = re.sub(r'⟨[^⟩]*⟩', ' ', t)
    t = re.sub(r'\[\.\.\. (\d+)\]', lambda m: ' '.join(['[...]'] * int(m[1])), t)
    return [w.strip('.,;') if w != '[...]' else w for w in t.split()]


def main():
    key = {}
    for l in (ROOT / 'key.tsv').read_text(encoding='utf-8').splitlines():
        if not l.startswith('#'):
            c = l.split('\t')
            key[c[0]] = '' if c[2] == 'null' else c[1]
    with open(HERE / 'holes.tsv', encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    for doc, last in (('0713', 9999), ('0717', 11)):
        want = [(i, w) for i, w in enumerate(words(doc), 1) if '[' in w and i <= last]
        assert want == [(int(r['place']), r['word']) for r in rows if r['text'] == doc], doc
        lines = {}
        for l in (ROOT / f'transcription_{doc}.txt').read_text(encoding='utf-8').splitlines():
            if re.match(r'\d+[LR] L\d+\t', l):
                a, b = l.split('\t', 1)
                lines[a] = b
        for r in rows:
            if r['text'] != doc or r['numbers'] == '-':
                continue
            side, first, end = re.match(r'(\d+[LR]) L(\d+)(?:-.*L(\d+))?$', r['line']).groups()
            labels = list(lines)
            a = labels.index(f'{side} L{first}')
            src = ' '.join(lines[x] for x in labels[a:a + (2 if end else 1)])
            for part in r['numbers'].split(' ... '):
                assert f' {part} ' in f' {src} ', (r['word'], part)
            got = ''.join(key.get(n.lstrip('?'), '?') for n in r['numbers'].split() if n != '...')
            show = re.sub(r'[^a-zä]', '', r['key_gives'].replace('(probable)', '').lower())
            if '<' not in r['key_gives']:
                assert re.sub(r'[^a-zä]', '', got.lower()) == show, (r['word'], got)
    for i, w in AGAINST['0713'].items():
        assert words('0713')[i - 1] == w
    total = strict = both = 0
    for doc, (n, h) in PUBLISHED.items():
        gain = h if doc.startswith('0711') else sum(r['text'] == doc and r['counted'] == 'yes' for r in rows)
        out = len(AGAINST.get(doc, ()))
        k, r = n - h, n - h + gain - out
        note = f'; {r + out} if the {out} words named in README.md stay counted' if out else ''
        print(f'{doc:8}{n:5} words, key alone {k:4} ({k / n:.3f}), key or clear {r:4} ({r / n:.3f}), holes {n - r}{note}')
        total, strict, both = total + n, strict + k, both + r
    print(f'all     {total:5} words, key alone {strict:4} ({strict / total:.3f}), key or clear {both:4} ({both / total:.3f})')


if __name__ == '__main__':
    main()
