"""Decode the three cipher lines with key.tsv and compare with the margin. python3 targets/camus1584/replay.py [--write]

key.tsv was read off this same pair, so agreement here shows consistency, not proof."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
key = dict(line.split('\t') for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()
           if line and not line.startswith('#'))
signs = [s for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines()
         if not line.startswith('#') for s in line.replace('|', ' ').split()]
clear = (HERE / 'margin.txt').read_text(encoding='utf-8').split()
flat = lambda w: w.replace('y', 'i').replace('v', 'u').replace('j', 'i')
length = {3: 5}   # the third cipher word has five signs before its stroke; the margin has four letters
values, words, exact, k = [key[s] for s in signs], [], 0, 0
for n, word in enumerate(clear, 1):
    got = ''
    while len(got) < length.get(n, len(word)) and k < len(values):
        got += values[k]
        k += 1
    words.append(got)
    exact += flat(got) == flat(word)
assert k == len(values)
text = ' '.join(words) + '\n'
if '--write' in sys.argv:
    (HERE / 'decryption.txt').write_text(text, encoding='utf-8')
assert (HERE / 'decryption.txt').read_text(encoding='utf-8') == text
print(text + f'{len(signs)} signs, {len(key)} forms; {exact} of {len(clear)} words agree:',
      [(a, b) for a, b in zip(words, clear) if flat(a) != flat(b)])
