"""Apply key.tsv to transcription.txt, nothing corrected. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it and count the words against reading.md"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
K = dict(reversed(r.split('\t')[:2]) for r in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
assert len(K) == 26 and all(K[K[c]] == c for c in K)          # thirteen swaps
rows = [l.split('\t') for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
dec = {n: ''.join(K.get(c, c) for c in t.lower()) for n, t in rows}
text = '# Output of the key, not corrected.\n' + ''.join(f'{n}\t{t}\n' for n, t in dec.items())
f = H / 'decryption.txt'
if '--check' not in sys.argv:
    f.write_text(text, encoding='utf-8', newline='\n'); sys.exit()
same = f.read_text(encoding='utf-8') == text
print('decryption.txt', 'same' if same else 'DIFFERS')
read = (H / 'reading.md').read_text(encoding='utf-8')
L = W = lt = wt = 0
for n in ('4feb', '12feb', '16feb'):
    r = re.search(rf'^{n}: (.*)$', read, re.M)[1]
    r = [re.sub('[^a-z]', '', x.lower()) for x in r.split() if x[0] != '[' and x not in ('E.', 'V.')]
    d = [re.sub('[^a-z]', '', x) for x in dec[n].split()]
    assert [len(x) for x in r] == [len(x) for x in d], (r, d)
    bad = [f'{a} (key: {b})' for a, b in zip(r, d) if a != b]
    le = sum(x == y for a, b in zip(r, d) for x, y in zip(a, b)); tot = sum(map(len, r))
    print(f'{n}: {len(r) - len(bad)} of {len(r)} words, {le} of {tot} letters; not:', ', '.join(bad))
    W += len(r) - len(bad); wt += len(r); L += le; lt += tot
print(f'all: {W} of {wt} words, {L} of {lt} letters; the signature {dec["12feb-sig"]} is not counted')
sys.exit(not same)
