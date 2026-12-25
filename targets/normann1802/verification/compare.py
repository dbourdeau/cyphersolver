"""Compare the cipher groups of the two copies, and check the order of the code words of key.tsv."""
import re, pathlib, difflib
H = pathlib.Path(__file__).resolve().parent
clean = lambda t: t.replace('[?]', '').replace('?', '').rstrip('.')
A = []
for l in (H / 'first_copy_cipher.txt').read_text(encoding='utf-8').splitlines():
    if not l.startswith('#'): A += [clean(t) for t in re.sub(r'\{[^}]*\}', ' ', l).split()]
B = [clean(l.split('\t')[1]) for l in (H / 'second_copy.tsv').read_text(encoding='utf-8').splitlines()[1:] if '\t[' not in l]
agreed = []
for l in (H.parent / 'transcription.tsv').read_text(encoding='utf-8').splitlines():
    if not l.startswith('#'): agreed += [clean(t) for t in re.sub(r'\{[^}]*\}', ' ', l.split('\t')[2]).split()]
print('groups:', len(A), len(B), len(agreed))
assert len(A) == len(B) == len(agreed)
print('agree:', sum(a == b for a, b in zip(A, B)))
for a, b, c in zip(A, B, agreed):
    if a != b: print(f'  first {a}  second {b}  kept {c}')
fold = lambda w: w.lower().translate(str.maketrans({'ä': 'a', 'ö': 'o', 'ü': 'u', 'ß': 'ss'}))
rows = [l.split('\t') for l in (H.parent / 'key.tsv').read_text(encoding='utf-8').splitlines()[2:]]
for n, name in ((2, 'two-letter'), (3, 'three-letter')):
    run = sorted((r[0], fold(r[2]), r[3]) for r in rows if r[1] == 'word' and r[2] != '-' and len(r[0]) == n)
    ok = [w for _, w, _ in run] == sorted(w for _, w, _ in run)
    onlyA = [w for _, w, g in run if g == 'A']
    print(f'{name} codes: {len(run)} words, alphabetical: {ok}; grade A only: {len(onlyA)}, alphabetical: {onlyA == sorted(onlyA)}')
