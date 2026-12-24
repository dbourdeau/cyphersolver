"""Apply key.tsv to transcription.txt and write or compare decryption.tsv. Standard library only."""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
K = {r['sign']: r['letter'] for r in csv.DictReader((H/'key.tsv').open(encoding='utf-8'), delimiter='\t')}
R = ['peux', 'pas', 'vivre', 'sans', 'toi']

def cuts(s):
    """All ways to cut a figure string into numbers 1-25; a letter stands for itself."""
    if not s: return [[]]
    if s[0].isalpha(): return [[s[0]]+c for c in cuts(s[1:])]
    return [[s[:n]]+c for n in (1, 2) if n <= len(s) and s[:n] in K for c in cuts(s[n:])]

rows = ['group\tcut\tletters\tpossible cuts']
for g, w in zip(re.findall('⟦(.*?)⟧', (H/'transcription.txt').read_text(encoding='utf-8')), R, strict=True):
    parts = g.split(); every = [[]]
    for p in parts: every = [a+c for a in every for c in cuts(p)]
    hit = [c for c in every if ''.join(K.get(x, x) for x in c) == w]
    assert len(hit) == 1, (g, w)
    rows.append(f"{g}\t{'|'.join(hit[0])}\t{w}\t{len(every)}")
out = '\n'.join(rows)+'\n'
if '--write' in sys.argv: (H/'decryption.tsv').write_text(out, encoding='utf-8', newline='\n')
assert (H/'decryption.tsv').read_text(encoding='utf-8') == out
print(len(R), 'of', len(R), 'words come from the key')
