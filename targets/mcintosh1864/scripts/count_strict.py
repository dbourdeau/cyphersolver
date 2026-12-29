"""Strict reading count, from transcription_mcintosh1864.tsv.   python scripts/count_strict.py

Rule (README Conventions, "Only sure words count as read"): a word counts as read when the key gives it and nothing is
supplied or doubtful. Denominator: every coded group (kind "code") and every struck or blotted place (kind "blot").
A place is a hole when
  1. it is struck or blotted ([#]);
  2. it is open between two values (basis "open");
  3. either reader marked one of its signs doubtful: [x?] or [a|b].
Rule 3 also takes in "and" (p. 29 l. 2), which rests mainly on the context. Misspelt words with sure signs are read.
Two looser counts are printed for comparison; they are not used. Standard library only.
"""
import csv, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent.parent
rows = list(csv.DictReader(open(HERE / 'transcription_mcintosh1864.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
DOUBT = re.compile(r'\[.(?:\?|\|.)\]')

def why(r):
    if r['kind'] == 'blot': return 'struck or blotted'
    if r['basis'] == 'open': return 'open'
    a, b = bool(DOUBT.search(r['reader_a'])), bool(DOUBT.search(r['reader_b']))
    return {(1, 1): 'doubt, both readers', (1, 0): 'doubt, reader A', (0, 1): 'doubt, reader B'}.get((a, b), '')

holes = [r for r in rows if why(r)]
for r in holes:
    print(f"hole  p{r['page']} l{r['line']} group {r['pos']}: A {r['reader_a']}  B {r['reader_b']}  -> {r['reading']}  ({why(r)})")
def share(h, rs): return f'{len(rs) - len(h)}/{len(rs)} = {(len(rs) - len(h)) / len(rs):.4f}'
for p in sorted({r['page'] for r in rows}, key=int):
    print(f'p{p}:', share([r for r in holes if r['page'] == p], [r for r in rows if r['page'] == p]))
print('STRICT:', share(holes, rows), f'({len(holes)} holes)')
frozen = [r for r in holes if why(r) != 'doubt, reader A']
least = [r for r in holes if why(r) in ('struck or blotted', 'open') or r['reading'] == 'and']
print('comparison, doubts of the frozen transcription B only:', share(frozen, rows))
print('comparison, only [#], the open group and "and" of p. 29 as holes:', share(least, rows))
