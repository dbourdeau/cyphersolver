#!/usr/bin/env python3
"""Reproduce the three winter decodes and both counts. Run from any directory."""
from collections import Counter
from pathlib import Path
import csv
import json
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import decode650_winter

target = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(target))
import word_share

letters = target / 'beling' / 'letters'
profile = json.loads((target / 'profile.json').read_text(encoding='utf-8'))
documents = {d['id']: d for d in profile['documents']}
records = {t['doc']: t for t in profile['outcome']['texts'] if isinstance(t['doc'], str)}
copies = {
    '1813-12-17_Triplicate': ('reading_this_copy.txt', 'reading_marked.txt', {'M37': 47}),
    '1814-01-04': ('reading_copyB_alone.txt', 'reading_three_copy_marked.txt', {'C': 120, 'A': 3, 'B+C': 7}),
    '1814-01-14_Triplicate': ('reading_this_copy.txt', 'reading_marked.txt', {'Dup': 16, 'Orig': 3}),
}


def body(path):
    return path.read_text(encoding='utf-8').split('\nNotes.')[0].split('\n\n', 3)[-1].strip()


def verify(folder, doc):
    base, marked, carriers = copies[folder.name]
    f = folder / 'transcription.txt'
    decode = subprocess.check_output([sys.executable, '-B', decode650_winter.__file__, f])
    assert decode.decode('utf-8').splitlines() == (folder / 'line_by_line_decode.txt').read_text(encoding='utf-8').splitlines(), folder
    counts = Counter(token[0] for _, tokens in decode650_winter.load(f) for token in tokens)
    unusual = [(label, t[1]) for label, tokens in decode650_winter.load(f)
               for t in tokens if t[0] == 'code' and not 1 <= t[1] <= 1600]
    expected = [('F52R.L05', 1832), ('F53L.L15', 1856)] if doc == 'f0039' else []
    assert unusual == expected, (folder, unusual)
    groups = counts['code'] + counts['cut']
    assert groups == documents[doc]['length']['tokens'], (folder, groups)
    sigla = r'<(M37|Dup|Orig|C|A|B\+C)>'
    assert Counter(re.findall(sigla, body(folder / marked))) == carriers, folder
    assert re.sub(sigla, '', body(folder / marked)) == body(folder / 'reading.txt'), folder
    n, h, _ = word_share.share(folder / base)
    print(f'{folder.name}  {groups} groups ({counts["cut"]} cut)  base {n-h}/{n}  alternate copies {sum(carriers.values())}')
    return n, h


def verify_overlap():
    """Count only aligned positions with unflagged numbers in all three copies."""
    counts = Counter()
    path = letters / '1814-01-04' / 'collation_copyA_frame0051.tsv'
    with path.open(encoding='utf-8', newline='') as f:
        rows = csv.reader((line for line in f if not line.startswith('#')), delimiter='\t')
        for row in rows:
            a, b, c = row[2], row[6], row[10]
            if not all(value.isdigit() for value in (a, b, c)):
                continue
            category = ('ABC' if a == b == c else 'AB' if a == b else
                        'AC' if a == c else 'BC' if b == c else 'none')
            counts[category] += 1
    assert counts == Counter(ABC=1020, AB=25, AC=16, BC=38, none=2), counts
    print(f'Frame 0051  three copies agree at {counts["ABC"]}/{sum(counts.values())} unflagged positions')


verify_overlap()
totals = Counter()
for f in sorted(letters.glob('*/reading.txt')):
    folder = f.parent
    doc = 'f0039' if folder.name == '1814-01-04' else folder.name
    t = records[doc]
    n, h, _ = word_share.share(f)
    assert (n, h, round(1 - h / n, 3)) == (t['cipher_words'], t['holes'], t['read_share']), doc
    b, k = verify(folder, doc) if folder.name in copies else (n, h)
    totals.update(words=n, holes=h, base=b, gaps=k, texts=1)
assert totals['texts'] == len(records)
assert round(1 - totals['holes'] / totals['words'], 3) == profile['outcome']['fraction_read']
for label, words, holes in (('Collated', 'words', 'holes'), ('Base for the three winter letters', 'base', 'gaps')):
    n, h = totals[words], totals[holes]
    print(f'{label}  {totals["texts"]} Morris texts  {n-h}/{n}  {h} holes  {1-h/n:.3f}')
