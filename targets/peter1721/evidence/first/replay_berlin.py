"""Replay the image collation and assess a key inferred from only the opening."""
import csv
from pathlib import Path

root = Path(__file__).resolve().parent

def load_tsv(name):
    with (root / name).open() as source:
        return list(csv.DictReader(source, delimiter='\t'))

first = load_tsv('berlin-transcription.tsv')
collated = load_tsv('../../transcription.tsv')
key_rows = load_tsv('../../key.tsv')
key = {row['sign']: row['reading'] for row in key_rows}
contextual = {row['sign'] for row in key_rows if row['basis'].startswith('context')}
assert len(first) == len(collated) == 13
assert len(key_rows) == len(key)

alphabet = (root / 'alphabet-modern.txt').read_text().strip()
initial_signs = (root / 'trial-signs.txt').read_text().strip()
def load_opening_key(name):
    opening_trial = (root / name).read_text().splitlines()[-1].split('\t')
    return {sign: alphabet[int(index)] for sign, index in zip(initial_signs, opening_trial[3:])}

opening_signs_seen = set(''.join(row['cipher'] for row in first[:7]).translate(str.maketrans('ou', '07'))) - {' '}

print('Image collation')
print('· = unresolved. ^ = following character was raised. Spaces follow the recorded glyph clusters.')
n = resolved = 0
comparisons = []
for before, after in zip(first, collated):
    signs = after['cipher'].replace('^', '').replace(' ', '')
    ordinary = ''.join(key[s] for s in signs)
    print(after['line'].rjust(2), ''.join(key.get(s, s) for s in after['cipher']))
    n += len(signs)
    resolved += sum(s not in contextual | {'?'} for s in signs)
    if int(before['line']) < 8:
        continue
    old_signs = before['cipher'].replace(' ', '').translate(str.maketrans('ou', '07'))
    assert len(old_signs) == len(signs)
    comparisons.extend(zip(old_signs, ordinary))

eligible = [(old, expected) for old, expected in comparisons if old in opening_signs_seen]
risky_signs = sum(row['cipher'].count('?') for row in collated)
context_marks = n - resolved - risky_signs
print()
print(f'{n} signs including raised signs. {resolved} assigned without the contextual sign group, '
      f'{context_marks} contextual, {risky_signs} obscured.')
for label, name in [('Initial model', 'trial-opening.tsv'),
                    ('Corrected UTF-8 model', 'trial-opening-clean.tsv')]:
    opening_key = load_opening_key(name)
    raw_matches = sum(opening_key[old] == expected for old, expected in comparisons)
    seen_matches = sum(opening_key[old] == expected for old, expected in eligible)
    print(f'{label}, lines 8–13: {raw_matches}/{len(comparisons)}. '
          f'Among sign classes seen in lines 1–7: {seen_matches}/{len(eligible)}.')
print('The reference includes our image recheck and contextual assignments. This is a within-letter test.')
print()
print('Historical table controls, shape matches assessed on the first two rows')
table_one = dict(zip('567#4mw+xg38c&2', 'аеждлмнбкзюяывг'))
table_two = {'+': 'ж', '#': 'н', 'm': 'м', 'w': 'о', '7': 'т',
             '6': 'ю', '3': 'я', 'c': 'с', 'h': 'л', 'r': 'е', 'l': 'а', '4': 'ц'}
for name, table in [('Bazarova I', table_one), ('Bazarova II', table_two)]:
    print(name)
    for row in first[:2]:
        print(''.join(table.get(sign, ' ' if sign == ' ' else '·') for sign in row['cipher']))
print('Soboleva Holland key has the graphic sequence 2–8 only in specified two-digit codes,')
print('plus a different alphabet of literal marks. It cannot segment the opening x8e7wxq,')
print('which includes isolated digits 8 and 7. This is a repertoire rejection, not a decipherment.')
