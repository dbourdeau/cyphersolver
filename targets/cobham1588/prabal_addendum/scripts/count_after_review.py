#!/usr/bin/env python3
"""Strict sure-word counts after the adjudication of 2 Dec 2026 and the maintainer review of 5 Dec 2026.

Runs the unchanged counting of count_sure_words.py (same key.tsv, same word_audit.tsv, same four columns), then takes out
the words listed in review_overlay.tsv. Nothing else is changed: the words Prabal Gupta counted are his, and the overlay lists
what the images, as read by Brice Dudout, do not support as sure (see review_overlay.tsv for the reason of each).

Usage:  python3 targets/cobham1588/prabal_addendum/scripts/count_after_review.py
"""
import collections
import importlib.util
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ADDENDUM = HERE.parent
spec = importlib.util.spec_from_file_location('csw', HERE / 'count_sure_words.py')
csw = importlib.util.module_from_spec(spec)
spec.loader.exec_module(csw)

km, grades = csw.load_key(ADDENDUM / 'key.tsv')
overlay = {}
for line in (ADDENDUM / 'review_overlay.tsv').read_text(encoding='utf-8').splitlines():
    if not line or line.startswith('#') or line.startswith('record\t'):
        continue
    rec, wid, track, basis, _note = line.split('\t')
    overlay[(rec, wid)] = track

rows = []
for line in (ADDENDUM / 'word_audit.tsv').read_text(encoding='utf-8').splitlines():
    if not line or line.startswith('#') or line.startswith('record\t'):
        continue
    c = line.split('\t')
    rows.append(dict(record=c[0], word_id=c[2], dudout=c[3], scan=c[4], spelling=c[6], unamb=c[7] == 'yes'))
seen = {(r['record'], r['word_id']) for r in rows}
missing = set(overlay) - seen
if missing:
    raise SystemExit(f'overlay words not in word_audit.tsv: {sorted(missing)}')

cols = ('dudout_noL', 'dudout_L', 'scan_noL', 'scan_L')
before = {rec: collections.Counter() for rec in csw.RECORDS}
after = {rec: collections.Counter() for rec in csw.RECORDS}
for r in rows:
    rec = r['record']
    flags = {
        'dudout_noL': r['unamb'] and csw.mechanical_match(r['dudout'], r['spelling'], km, grades, False)[0],
        'dudout_L': r['unamb'] and csw.mechanical_match(r['dudout'], r['spelling'], km, grades, True)[0],
        'scan_noL': r['unamb'] and csw.mechanical_match(r['scan'], r['spelling'], km, grades, False)[0],
        'scan_L': r['unamb'] and csw.mechanical_match(r['scan'], r['spelling'], km, grades, True)[0],
    }
    track = overlay.get((rec, r['word_id']))
    for k in cols:
        if flags[k]:
            before[rec][k] += 1
            drop = track == 'both' or (track == 'scan' and k.startswith('scan'))
            if not drop:
                after[rec][k] += 1

print('Sure cipher words, 166 slots: as counted by count_sure_words.py -> after review (overlay of review_overlay.tsv)')
tot = collections.Counter(); totb = collections.Counter()
for rec in csw.RECORDS:
    n = csw.EXPECTED_SLOTS[rec]
    print(rec, n, ' '.join(f'{k} {before[rec][k]}->{after[rec][k]}' for k in cols))
    tot.update(after[rec]); totb.update(before[rec])
print('POOLED 166', ' '.join(f'{k} {totb[k]}->{tot[k]} ({100*tot[k]/166:.1f}%)' for k in cols))
