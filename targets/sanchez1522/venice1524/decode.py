"""Decode the two letters with ../key_codes.tsv (key of sanchez1522, unchanged) and key_letters.tsv.

python decode.py   writes decryption_letter1.txt and decryption_letter2.txt.
CAPITALS = code group; small letters = single signs; (c|a) = two signs not kept apart; «..» = no value.
After analisis/lectura_provisional_v2.py by coforfe (MIT); same output."""
import pathlib
H = pathlib.Path(__file__).resolve().parent
rows = lambda p: [l.split('\t') for l in p.read_text(encoding='utf-8').splitlines()[1:] if l.strip()]
k = {r[0].strip().rstrip('?'): r[1].split('[')[0].replace('?', '').strip() for r in rows(H.parent / 'key_codes.tsv')}
a = {r[0]: r[1] for r in rows(H / 'key_letters.tsv') if '.' not in r[0]}
def spell(s):
    out, i = '', 0
    while i < len(s):
        if s[i] == 'n' and s[i+1:i+2] == ['#']:
            i += 2 + (s[i+2:i+3] == ['#']); out += 'i'; continue
        if s[i] == '9' and s[i+1:i+2] == ['g']: out += 'c'; i += 1; continue
        out += a.get(s[i], '?'); i += 1
    return out
def line(t):
    out, j = [], 0
    while j < len(t):
        x = t[j]
        if x == 'ma' and j + 1 < len(t) and t[j+1].startswith('.#'):
            s = t[j+1].strip('.').split('.')
            while s and s[0] == '#': s = s[1:]
            out.append('vi' + spell(s)); j += 2; continue
        if '.' in x: out.append(spell(x.strip('.').split('.')))
        else:
            b, *suf = x.split('+'); b = b.rstrip('?')
            out.append(k.get(b, '«' + b + '»').upper() + ''.join(a.get(y, y) for y in suf))
        j += 1
    return ' '.join(out)
if __name__ == '__main__':
    for c in '12':
        L = [l.split(' ', 1) for l in (H / f'transcription_letter{c}.txt').read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
        (H / f'decryption_letter{c}.txt').write_text('# Output of decode.py, unedited. CAPITALS = code; small = letters; «..» = no value.\n' + ''.join(f'{n}  {line(t.split())}\n' for n, t in L), encoding='utf-8', newline='\n')
