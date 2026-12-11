"""Adapter for docs/_replay.py: the frozen KEY.tsv applied to TRANSCRIPTION.tsv with its two correction layers
(transcription_corrections_2026-12-01.tsv, then second_pass_2026-12-04/transcription_corrections_2026-12-04_secondpass.tsv),
against second_pass_2026-12-04/reading_secondpass.md, the figure of record.

The decode rule is decode_secondpass.py's: each sign label is the letter KEY.tsv gives it (S28 is the ligature, two letters
"от"); the divider S26 and the flourish S33 are marks and are left out; the clear words in braces are left out. The word
division of the reading is the reader's (prepositions split off, line-end breaks joined), so the cipher is one run and words
are counted over the reading. The (?) marks of the reading flag words that the key reproduces letter for letter (one-letter
slips of the clerk, or an o/e sign the image does not settle), so they are dropped here and the words count as exact.
"""
import os, re, csv

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'KEY.tsv', 'transcription': 'TRANSCRIPTION.tsv + the two correction layers',
           'reading': 'second_pass_2026-12-04/reading_secondpass.md'}


def _rows(path):
    return [l.rstrip('\n').split('\t') for l in open(os.path.join(HERE, path), encoding='utf-8')
            if l.strip() and not l.startswith('#')]


def _signs(g):
    out, inbrace = [], False
    for i, t in enumerate(g):
        if t.startswith('{') or inbrace:
            inbrace = not t.endswith('}')
            continue
        out.append(i)
    return out


def mechanical():
    key = {r['label']: r['value'] for r in csv.DictReader(open(os.path.join(HERE, 'KEY.tsv'), encoding='utf-8'), delimiter='\t')}
    tx = {}
    for r in _rows('TRANSCRIPTION.tsv')[1:]:
        gs, cur = [], []
        for t in r[2].split(' '):
            if t == '|':
                gs.append(cur); cur = []
            else:
                cur.append(t)
        gs.append(cur)
        tx[int(r[1])] = gs
    for r in _rows('transcription_corrections_2026-12-01.tsv')[1:]:
        g = tx[int(r[0])][int(r[1]) - 1]
        g[_signs(g)[int(r[2]) - 1]] = r[4]
    lay = _rows('second_pass_2026-12-04/transcription_corrections_2026-12-04_secondpass.tsv')[1:]
    for r in sorted(lay, key=lambda r: (int(r[0]), int(r[1]), -(999 if r[2] == 'end' else int(r[2])))):
        g = tx[int(r[0])][int(r[1]) - 1]
        if r[3] == 'mark_to_sign':
            del g[-len(r[4].split(' ')):]
            g.append(r[5])
        else:
            i = _signs(g)[int(r[2]) - 1]
            if r[3] == 'delete':
                del g[i]
            else:
                g[i] = r[5]
    word = []
    for line in sorted(tx):
        for g in tx[line]:
            for i in _signs(g):
                v = key[g[i].rstrip('?')]
                if v in ('/', '//'):
                    continue
                word.append((g[i].rstrip('?'), v))
    return [('l21', [word])]


def reading():
    t = open(os.path.join(HERE, 'second_pass_2026-12-04/reading_secondpass.md'), encoding='utf-8').read()
    t = t[t.index('-->'):]
    t = t[t.index('## '):]
    t = t.split('\n', 1)[1]
    t = t.replace('(?)', '')
    return {'l21': ' '.join(t.split())}
