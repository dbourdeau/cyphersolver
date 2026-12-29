"""received.txt + alignment_edits.tsv (applied in order, each to the next group of that spelling) -> ciphertext.txt.
    python align.py    prints "same" when the result equals ciphertext.txt; exit 1 when it does not"""
import csv, pathlib, sys
D = pathlib.Path(__file__).resolve().parent
groups = [g for l in (D / 'received.txt').read_text(encoding='utf8').splitlines() if not l.startswith('#') for g in l.split()]
with open(D / 'alignment_edits.tsv', encoding='utf8') as f:
    edits = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
at = 0
for e in edits:
    at = groups.index(e['received'], at)
    groups[at] = e['used']
    at += 1
ok = ''.join(groups).replace(' ', '') == ''.join((D / 'ciphertext.txt').read_text(encoding='utf8').split())
print('same' if ok else 'DIFFERS')
sys.exit(not ok)
