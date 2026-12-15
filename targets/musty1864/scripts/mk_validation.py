"""Write validation.tsv for docs/_validate.py:   python scripts/mk_validation.py   (from targets/musty1864)

One sign per line, in text order, over the coded and plain words of pages 2-12: a figure 1-9 with the letter key.tsv
gives it, a letter written plain with itself ("ş" and the 2-like s as s). Doubtful or unread words, clock times and
number figures are written as one '?' line (unread), so no n-gram spans them. Punctuation is left out.
Standard library only.
"""
import csv, pathlib
HERE = pathlib.Path(__file__).resolve().parent.parent
key = {r['figure']: r['letter'] for r in csv.DictReader(open(HERE / 'key.tsv', encoding='utf-8'), delimiter='\t')}
out = ['# model: en-modern', '# source: transcription_musty1864.tsv (settled column), values of key.tsv',
       '# note: figures carry the key; plain letters are listed as themselves']
for r in csv.DictReader(open(HERE / 'transcription_musty1864.tsv', encoding='utf-8'), delimiter='\t',
                        quoting=csv.QUOTE_NONE):
    if r['kind'] not in ('code', 'plain') or '?' in r['reading'] or '[...]' in r['reading']:
        out.append('?\t?')
        continue
    for c in r['settled']:
        if c in key:
            out.append(f'{c}\t{key[c]}')
        elif c in 'şŞ':
            out.append(f'{c}\ts')
        elif c.isalpha():
            out.append(f'{c.lower()}\t{c.lower()}')
(HERE / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8')
print(len(out) - 3, 'lines')
