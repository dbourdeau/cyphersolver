"""Apply key.tsv to transcription.txt, write or compare decryption.txt, and check the reading. Standard library only."""
import csv, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
K = {r['sign']: r['letter'] for r in csv.DictReader((H/'key.tsv').open(encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
R = dict(C1='mitihrer', C2='besseren', C3='hälfstee', C4='grüse', C5='ansie', C6='mitterteig', C7='weiden', C8='hogleben', C9='anton')
out, n, used = '', 0, {}
for l in (H/'transcription.txt').read_text(encoding='utf-8').splitlines():
    if not l or l[0] == '#': continue
    g, _, s = l.split('\t'); s = [x for x in s.split() if x != '.']
    out += g+'\t'+' '.join(K[x] for x in s)+'\n'
    assert len(s) == len(R[g]) and all(c in K[x].split('/') for x, c in zip(s, R[g])), g
    for x, c in zip(s, R[g]): used.setdefault((x, c), 0); used[x, c] += 1
    n += len(s)
if '--write' in sys.argv: (H/'decryption.txt').write_text(out, encoding='utf-8', newline='\n')
assert (H/'decryption.txt').read_text(encoding='utf-8') == out
print(n, 'signs,', len({x for x, _ in used}), 'different; all letters of the reading are values of the key;', sum(v == 1 for v in used.values()), 'sign-letter pairs occur once')
