"""Counts for NOTES.md and profile.json, from transcription_musty1864.tsv.   python scripts/count.py

A coded token is one that holds a figure 1-9 or the sign "ş" (kind "code"). It counts as a hole when its reading is
doubtful ("?" in the reading) or unread ("[...]"). Standard library only.
"""
import csv, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(HERE / 'transcription_musty1864.tsv', encoding='utf-8'), delimiter='\t',
                           quoting=csv.QUOTE_NONE))
kinds = collections.Counter(r['kind'] for r in rows)
code = [r for r in rows if r['kind'] == 'code']
holes = [r for r in code if '?' in r['reading'] or '[...]' in r['reading']]
other_doubts = [r for r in rows if r['kind'] != 'code' and ('?' in r['reading'] or '[...]' in r['reading'])]
print('tokens', len(rows), dict(kinds))
print('coded tokens by agreement of the blind readers', dict(collections.Counter(r['agreement'] for r in code)))
print('coded tokens by basis of the settled form', dict(collections.Counter(r['basis'] for r in code)))
print('coded tokens changed on the image from the readers\' identical reading',
      sum(1 for r in code if r['agreement'] == 'exact' and r['note'].startswith('agreed token changed')))
print('coded holes (doubtful or unread)', len(holes), [f"p{r['page']} l{r['line']} {r['reading']}" for r in holes])
print('read share of coded tokens', f"{len(code) - len(holes)}/{len(code)} = {(len(code) - len(holes)) / len(code):.4f}")
print('doubtful figures and signs outside the code', [f"p{r['page']} l{r['line']} {r['settled']} {r['reading']}" for r in other_doubts])
print('entries', sum(1 for l in open(HERE / 'reading_musty1864.txt', encoding='utf-8') if l.startswith('[')))
