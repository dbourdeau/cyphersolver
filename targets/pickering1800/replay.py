"""Pickering to Ellsworth, 6 Jan 1800: the numbers of transcription.txt looked up in key.tsv (column number_1800). Run: python replay.py
A word is whole when every number has a value taken from other papers and the values spell it; HOLES lists the rest."""
import csv, re
from pathlib import Path
H = Path(__file__).resolve().parent
K = {r['number_1800']: r for r in csv.DictReader((l for l in open(H / 'key.tsv', encoding='utf-8') if l[0] != '#'), delimiter='\t')}
text = ' '.join(l[3:].rstrip('\n') for l in open(H / 'transcription.txt', encoding='utf-8') if l[0] != '#')
whole = 0; words = re.findall(r'\{([^}]*)\}', text); once = 0
for w in words:
    n = re.findall(r'\d+', w); r = [K[x] for x in n]; out = '-'.join(x['value'].split(' / ')[0] for x in r) + ("s" if w.endswith("'s") else '')
    bad = [x for x in n if K[x]['seen'] in ('sense',)]
    slip = out == 'dra-u-gh-s-ing'
    hole = bool(bad) or slip; whole += not hole; o = [x for x in n if K[x]['seen'] == 'once']; once += (not hole) and bool(o)
    print(f"{w}\t{out}\t{'HOLE: from the sense ' + ' '.join(bad) if hole else 'whole' + (', seen once: ' + ' '.join(o) if o else '')}")
print(f"# {len(words)} cipher words, {whole} whole ({whole / len(words):.1%}), {once} of them with a value seen once")
