"""Apply key_152.tsv to transcription_152.txt and count the words of the reading. Standard library only.
python decode.py --check   compares with decryption_152.txt and prints the count; without --check it writes the file."""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H / n).read_text(encoding='utf-8').splitlines()
K = {r[0]: r[1:3] for r in (l.split('\t') for l in rd('key_152.tsv')[1:])}
val = lambda g: '\u00b7' if K[g][1] == 'no value' else '' if K[g][0] == '(null)' else K[g][0]
S = [l.split() for l in rd('transcription_152.txt') if l[0] != '#']
out = '# Output of key_152.tsv, not corrected. No word division in the cipher. \u00b7 = sign with no value.\n' + '\n'.join(''.join(map(val, l)) for l in S) + '\n'
if '--check' not in sys.argv:
    (H / 'decryption_152.txt').write_bytes(out.encode('utf-8')); sys.exit()
assert (H / 'decryption_152.txt').read_text(encoding='utf-8') == out, 'the decryption differs from the output of the key'
g = [x for l in S for x in l]
W = next(l for l in rd('reading_152.md') if l.startswith('> '))[2:].split()
W = [x for x in W if re.search(r'\w|\.\.\.', x)]
h = sum('[' in x for x in W)
src = [K[x][1] for x in g]
print(f"{len(g)} signs, {len(set(g))} different: {src.count('article 2022')} from the article of 2022, {src.count('table v2')} from table v2, {src.count('no value')} with no value")
print(f"{len(W)} words, {h} holes, {len(W) - h} read ({(len(W) - h) / len(W):.1%})")
