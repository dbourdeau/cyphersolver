"""Count the key sheet's ten examples as found on the pages of Paris Papers (examples.tsv).

    python3 -IB check.py     (from this folder)

The page images were read by eye on the University of Michigan copy (HathiTrust mdp.69015000047924, printed page N =
scan N+20) on 12 Nov 2026; this script only recounts the table. Standard library only.

The sha256 in prereg_book.md.sha256 was made when the file was called PREREG_book.md (renamed prereg_book.md
after the hash was taken); the hash is of the file's bytes, so it still verifies: sha256sum prereg_book.md.
"""
import csv
from pathlib import Path

rows = list(csv.DictReader((Path(__file__).resolve().parent / 'examples.tsv').open(encoding='utf-8'), delimiter='\t'))
exact = [r for r in rows if r['result'] == 'exact']
dash = [r for r in exact if 'dash' in r['note']]
print(f'{len(rows)} examples; exact page-line-word: {len(exact)}; '
      f'exact under the registered space-token word rule: {len(exact) - len(dash)}')
for r in rows:
    if r['result'] != 'exact':
        print(f"  item {r['item']} {r['page']}-{r['line']}-{r['word']} {r['key_word']}: "
              f"found p. {r['found_page']} l. {r['found_line']} ({r['result']})")
print('registered image test (Tier C, prereg_book.md): pass at 7 or more exact ->',
      'met' if len(exact) >= 7 else 'missed', f'with the dash rule ({len(exact)}),',
      'met' if len(exact) - len(dash) >= 7 else 'missed', f'with the registered word rule ({len(exact) - len(dash)})')
