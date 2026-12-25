"""Apply key.tsv to the cipher words, nothing corrected. Python standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it, and count
words.tsv says which key a word takes; "mixed" words are given under both keys."""
import collections, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
rows = lambda f: [l.split('\t') for l in (H / f).read_text(encoding='utf-8').splitlines()[1:] if l]
K = {r[0]: r[1:] for r in rows('key.tsv')}
one = lambda w, i: ''.join(K[c][i] for c in re.sub('[~(),]', '', w))
W = rows('words.tsv')
T = [l.split('\t') for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
assert [r[:3] for r in W] == T, 'words.tsv and transcription.txt differ'
text = '# Output of the keys, not corrected (v is u or v, i is i or j).\n' + '\n'.join(
    f"{r[0]}\t{r[1]}\t" + (one(r[2], 0) + ' | ' + one(r[2], 1) if r[3] == 'mixed' else one(r[2], int(r[3]) - 1)) for r in W) + '\n'
f = H / 'decryption.txt'
if '--check' in sys.argv:
    same = f.read_text(encoding='utf-8') == text
    holes = sum(r[5] == 'hole' for r in W)
    print('decryption.txt', 'same' if same else 'DIFFERS', '|', len(W), 'words,', sum(len(re.sub('[~(),]', '', r[2])) for r in W), 'letters,',
          holes, 'holes,', sum(r[5] == 'slip' for r in W), 'with slips,', dict(collections.Counter(r[3] for r in W)))
    sys.exit(not same)
f.write_text(text, encoding='utf-8', newline='\n')
