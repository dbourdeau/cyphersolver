"""python check_4612.py [--check]: WVO 4612 rebuilt from its files. In this letter a number from 1 to 95 is a letter (key.tsv) or a
syllable (syllables.tsv). Which of the two it is does not show on the page: alignment_4612.tsv gives the value chosen for each number.
The script checks that the numbers are those of transcription_4612.txt in order, that every chosen value is one the tables allow, that the
values spell the words, and that the words are those of reading_4612.md in order. A word with a bracket is a hole.
Writes decryption_4612.txt and COUNTS_4612.json; with --check it compares them instead. Standard library only."""
import json, re, sys, unicodedata
from pathlib import Path
HERE = Path(__file__).resolve().parent
read = lambda name: (HERE / name).read_text(encoding='utf-8')
table = lambda name: [r.split('\t') for r in read(name).splitlines()[1:]]


def fold(s):
    s = unicodedata.normalize('NFKD', s.lower())
    return re.sub(r'[^a-z]', '', s).replace('v', 'u').replace('j', 'i')


key = {r[0]: r[1] for r in table('key.tsv') if r[5] == 'fixed'}
syllable = {r[0]: r[1] for r in table('syllables.tsv')}
rows = table('alignment_4612.tsv')
lines = [ln.split(' ', 1) for ln in read('transcription_4612.txt').splitlines() if re.match(r'p\d', ln)]
tokens = [(label, t) for label, body in lines for t in re.findall(r'\{[^}]*\}|\S+', body)]
numbers = [t for _, t in tokens if t[0] != '{']

signs = [n for r in rows for n in r[2].split()]
values = [v for r in rows for v in r[3].split()]
assert signs == numbers, 'the alignment and the transcription have different numbers'
assert len(values) == len(signs), 'one value for each number'
as_syllable = as_letter = nulls = 0
for n, v in zip(signs, values):
    if v == '?':
        assert n not in key, ('has a value', n)
    elif 121 <= int(n) <= 150:
        assert v == '.' and key[n] == '-', ('null', n, v); nulls += 1
    elif int(n) > 150:
        assert fold(v) == fold(key[n]), ('name', n, v)
    else:
        letter = fold(v) == fold(key[n])
        assert letter or (n in syllable and fold(v) == fold(syllable[n])), ('value', n, v)
        as_letter += letter; as_syllable += not letter

for _, page, sg, vals, word, cls in rows:
    if '[' not in word:
        assert fold(vals) == fold(word), ('word', page, sg, word)
body = re.sub(r'\{[^}]*\}', ' ', read('reading_4612.md').split('## p. ', 1)[1])
body = re.sub(r'(?m)^(## p\. )?\d$', '', body)
assert [w.strip('.,;:') for w in body.split() if w.strip('.,;:')] == [r[4] for r in rows], 'the reading has other words'

holes = [f'{r[4]} ({r[5]})' for r in rows if '[' in r[4]]
slips = [r[4] for r in rows if r[5] == 'key, slip kept']
n = len(rows)
counts = {'letter': '4612', 'numbers': len(numbers), 'distinct': len(set(numbers)), 'read_as_letter': as_letter,
          'read_as_syllable': as_syllable, 'nulls': nulls, 'cipher_words': n, 'key_alone': n - len(holes), 'holes': len(holes),
          'slips_kept': len(slips), 'key_alone_share': round((n - len(holes)) / n, 3),
          'share_if_slips_kept_were_holes': round((n - len(holes) - len(slips)) / n, 3), 'hole_words': holes, 'slips': slips}

out = ['# transcription_4612.txt with key.tsv and syllables.tsv applied, nothing corrected (check_4612.py). {words} = in clear; '
       '. = one or more nulls; <x> = no value; (words) = a number for a name or a word. Letter or syllable: see alignment_4612.tsv.']
chosen = iter(zip(signs, values)); current = None; text = ''
for label, t in tokens + [(None, None)]:
    if label != current:
        if current:
            out.append(current + ' ' + ' '.join(text.split()))
        current, text = label, ''
    if t is None:
        break
    if t[0] == '{':
        text += ' ' + t + ' '; continue
    number, v = next(chosen)
    if v == '?': text += f' <{number}> '
    elif v == '.': text += '' if text.endswith('.') else '.'
    elif int(number) > 150: text += f' ({v}) '
    else: text += v

results = {'decryption_4612.txt': '\n'.join(out) + '\n', 'COUNTS_4612.json': json.dumps(counts, ensure_ascii=False, indent=1) + '\n'}
if '--check' in sys.argv:
    bad = [f for f, s in results.items() if read(f) != s]
    print('DIFFERS: ' + ', '.join(bad) if bad else 'same'); sys.exit(bool(bad))
for f, s in results.items():
    (HERE / f).write_text(s, encoding='utf-8')
print(results['COUNTS_4612.json'])
