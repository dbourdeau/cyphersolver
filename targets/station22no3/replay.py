"""Rebuild key.tsv from pairs.txt. python3 targets/station22no3/replay.py [--write]

pairs.txt: a run of two-letter syllables | the Russian letters written above it in red, one letter a syllable."""
import collections
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
seen = collections.defaultdict(collections.Counter)
for line in (HERE / 'pairs.txt').read_text(encoding='utf-8').splitlines():
    if line.startswith('#'):
        continue
    left, right = line.split(' | ')
    assert len(left.split()) == len(right), line
    for syllable, letter in zip(left.split(), right):
        seen[syllable][letter] += 1
text = 'syllable\tletter\tuses\n' + ''.join(
    f"{s}\t{'/'.join(sorted(c))}\t{'/'.join(str(c[x]) for x in sorted(c))}\n" for s, c in sorted(seen.items()))
if '--write' in sys.argv:
    (HERE / 'key.tsv').write_text(text, encoding='utf-8')
assert (HERE / 'key.tsv').read_text(encoding='utf-8') == text
print(sum(sum(c.values()) for c in seen.values()), 'syllables,', len(seen), 'different; conflicts:',
      [s for s, c in seen.items() if len(c) > 1])
