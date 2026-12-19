"""Write validation.tsv for docs/_validate.py: each group of ciphertext.txt with its value in key.tsv
(proposed null -> '-', unresolved -> '?'). Run from the repository root."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent
key = {}
for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if l and not l.startswith('#') and not l.startswith('sign'):
        s, v, g = l.split('\t'); key[s] = v
rows = ['# model: it-cinquecento', '# source: ciphertext.txt with key.tsv',
        '# note: the key was fitted to this same text, so this is not an independent test']
for l in (HERE / 'ciphertext.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or not l.strip():
        continue
    for g in l.split()[1:]:
        v = key[g]
        rows.append(f"{g}\t{'-' if v == '∅' else v}")
(HERE / 'validation.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
