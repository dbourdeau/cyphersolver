"""Count the cipher words of words.tsv. Python standard library only.

Checks that words.tsv covers transcription.txt, that the key output is that of key.tsv, and that a word is marked "read" only when
the key gives it with no wrong, missing or extra letter. Prints the counts for each telegram."""
import csv, pathlib, unicodedata
H = pathlib.Path(__file__).resolve().parent
rows = lambda n: list(csv.DictReader([l for l in (H / n).read_text(encoding='utf-8').splitlines() if l[:1] != '#'], delimiter='\t', quoting=csv.QUOTE_NONE))
fold = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower().replace('ñ', '#')) if c.isalnum() or c == '#')
K = {r['cipher']: r['plain'] for r in rows('key.tsv')}; W = rows('words.tsv')
T = dict(l.split(': ') for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l[:1] == 'L')
assert {L: ''.join(r['cipher'] for r in W if r['line'] == L) for L in T} == {L: s.replace(' ', '') for L, s in T.items()}
for r in W:
    g = ''.join(K[c] for c in r['cipher']); assert g == r['key output'], r
    assert ('[' not in r['word'] and fold(g) == fold(r['word'])) == (r['status'] == 'read'), r
for n, a, b in ((1, 1, 4), (2, 5, 12), (3, 13, 16), (4, 17, 21), (5, 22, 29), ('all', 1, 29)):
    w = [r for r in W if a <= int(r['line'][1:]) <= b]; k = sum(r['status'] == 'read' for r in w)
    print(f"telegram {n}: {sum(len(r['cipher']) for r in w)} letters, {k} of {len(w)} words ({100 * k / len(w):.1f} %)")
