"""Replay for docs/_replay.py: the grille over the seven texts, against the continuous readings of 29 December 2026.
The earlier readings (reading_4679.md and so on) are checked by replay_first_readings.py."""
import csv
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location('piasecki_first', HERE / 'replay_first_readings.py')
first = importlib.util.module_from_spec(_s)
_s.loader.exec_module(first)
DIVIDED = False
TEXTS = {'4679': ('4679_p1', '4679_p2'), '4937': ('4937_p1',), '4938': ('4938_p1', '4938_p2'), '4939': ('4939_p1',),
         '4681': ('4681_p1', '4681_p2'), '4980_p1-3': ('4980_p1', '4980_p2', '4980_p3'), '4980_p4': ('4980_p4',)}
SOURCES = {'key': 'key.tsv', 'transcription': first.SOURCES['transcription'] + ' + cells_seen_2026-12-29.tsv + transcription_5127_grids.txt', 'reading': 'reading_full_*.md'}


def second_look():
    """The three pages that the contributor read again from the scans; {page: {row: [group]}}."""
    pages = {}
    for l in (HERE / 'transcription_5127_grids.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0] != '#':
            tag, *row = l.split('\t')
            page, r = tag.rsplit('_R', 1)
            pages.setdefault(page, {})[int(r)] = [c.replace('r_do', 'r do').replace('æ', 'ae').replace('ß', 'ss') for c in row]
    for r in csv.reader((l for l in (HERE / 'cells_open_2026-12-30.tsv').open(encoding='utf-8') if l[0] != '#'), delimiter='\t'):
        if r[0] in pages:
            pages[r[0]][int(r[1])][int(r[2]) - 1] = r[4]
    return pages


def cells(page):
    new = second_look()
    rows = new[page] if page in new else first._load_grid()[page]
    for r in csv.reader((l for l in (HERE / 'cells_seen_2026-12-29.tsv').open(encoding='utf-8') if l[0] != '#'), delimiter='\t'):
        if r[0] == page and page not in new:
            rows[int(r[1])][int(r[2]) - 1] = r[4]
    out = []
    for _, pos, c in first.project(rows, first._load_key()):
        if c and c not in ('_', '[del]') and first._fold_len(first.polish(c)):
            out.append((pos, first.polish(c)))
    return out


def mechanical():
    return [(t, [[(c, c) for p in ps for _, c in cells(p)]]) for t, ps in TEXTS.items()]


# w and u look alike in these hands
POLYPHONY = {c: [c.lower().replace('u', 'w'), c.lower().replace('w', 'u')] for _, ws in mechanical() for w in ws for c, _ in w if set('uw') & set(c.lower())}


# The grid gives these three words exactly, but the corrected word after each has spare letters that the alignment
# puts on them. They are marked for the alignment only; the strict count in reading_full_*.md has them as exact.
TIES = {'4939': [('. Sekret ', '. {Sekret} ')], '4681': [(' zrobi ', ' {zrobi} '), (' ia zaś ', ' ia {zaś} ')]}


def reading():
    out = {}
    for t in TEXTS:
        s = (HERE / f'reading_full_{t}.md').read_text(encoding='utf-8').split('## Text')[1].split('## End')[0].replace('*page break*', ' ')
        for a, b in TIES.get(t, []):
            assert s.count(a) == 1, a
            s = s.replace(a, b)
        s = first.polish(s.replace('{', '[').replace('}', ']'))
        s = ' '.join('[' + w.replace('[', '').replace(']', '') + ']' if re.match(r'\w+\[\w', w) else w for w in s.split())
        out[t] = ' '.join(re.sub(r'(\S+)\[\?\]', r'[\1]', s).split())
    return out
