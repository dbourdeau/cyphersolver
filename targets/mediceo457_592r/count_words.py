"""Count the words of reading_it.md and those with letters in [x], which the key does not give for the sign as written.
Run from the repository root: python targets/mediceo457_592r/count_words.py"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
lines = [l.split(maxsplit=1)[1] for l in (HERE / 'reading_it.md').read_text(encoding='utf-8').splitlines()
         if re.match(r'\d\.\d ', l)]
words = ''.join(l[:-1] if l.endswith('–') else l + ' ' for l in lines).split()
marked = [w for w in words if '[' in w]
n, m = len(words), len(marked)
print(f'{n} cipher words, {m} marked: {" ".join(marked)}; {n - m} given by the key as written = {(n - m) / n:.3f}')
