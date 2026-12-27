"""Write validation.tsv for docs/_validate.py: each group of ciphertext.txt with its value in key.tsv
(null -> '-'). Run from the repository root."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
key = {}
for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l and not l.startswith('#') and not l.startswith('sign'):
        s, v, g = l.split('\t'); key[s] = v
rows = ['# model: it-cinquecento', '# source: ciphertext.txt with key.tsv',
        '# note: key.tsv is the period key F. III as published (see NOTES.md), not a key fitted to this text']
for l in (HERE / 'ciphertext.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or not l.strip():
        continue
    for g in l.split()[1:]:
        v = key[g]
        rows.append(f"{g}\t{'-' if v == '∅' else v}")
(HERE / 'validation.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
