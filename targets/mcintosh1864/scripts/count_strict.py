"""Reading count per letter, from transcription_mcintosh1864.tsv.   python scripts/count_strict.py

Denominator: every coded group (kind "code") and every struck or blotted place (kind "blot").
MAIN count (README Conventions, "Only sure words count as read" and "Doubtful signs are checked, not carried"): a place is
a hole when its doubt is not settled (column "doubt" = "hole"; the verdicts are in NOTES.md, "Transcription doubts").
SEVERE count, for comparison: every place where either reader marked a sign doubtful is a hole, settled or not.
Misspelt words are read. Standard library only.
"""
import csv, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(HERE / 'transcription_mcintosh1864.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
DOUBT = re.compile(r'\[.(?:\?|\|.)\]')
main = lambda r: r['doubt'] == 'hole'
severe = lambda r: r['kind'] == 'blot' or bool(DOUBT.search(r['reader_a']) or DOUBT.search(r['reader_b']))
assert all(severe(r) for r in rows if r['doubt'] != 'none') and all(r['doubt'] != 'none' for r in rows if severe(r))

for r in rows:
    if r['doubt'] != 'none':
        print(f"{r['doubt']:8}p{r['page']} l{r['line']} group {r['pos']}: A {r['reader_a']}  B {r['reader_b']}  -> {r['reading']}")
for name, hole in (('MAIN', main), ('SEVERE', severe)):
    for p in sorted({r['page'] for r in rows}, key=int) + ['all']:
        rs = [r for r in rows if p in (r['page'], 'all')]
        h = sum(map(hole, rs))
        print(f"{name} {'total' if p == 'all' else 'p' + p}: {len(rs) - h}/{len(rs)} = {(len(rs) - h) / len(rs):.4f} ({h} holes)")
