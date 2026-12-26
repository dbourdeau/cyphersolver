"""Applies key.tsv (the table of targets/kwadrat1921, unchanged) to transcription.txt and writes decryption.txt.
In a group abcdef the pairs are (b-a)(c-f) and (d-a)(e-f), each figure modulo 10. [nn] is a pair with no value."""
import pathlib
H = pathlib.Path(__file__).resolve().parent
key = {r.split('\t')[0]: r.split('\t')[1] for r in (H/'key.tsv').read_text(encoding='utf8').splitlines()[1:] if r}
out = ['# Unedited output of key.tsv, one line per strip; [nn] = a pair with no value; # = a figure with no fixed value']
n = known = 0
for line in (H/'transcription.txt').read_text(encoding='utf8').splitlines():
    if not line or line[0] in '#[':
        continue
    s = ''
    for g in line.split():
        a, b, c, d, e, f = map(int, g)
        for p in (f'{(b-a) % 10}{(c-f) % 10}', f'{(d-a) % 10}{(e-f) % 10}'):
            n += 1
            known += p in key
            s += key.get(p, f'[{p}]')
    out.append(s)
(H/'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf8', newline='\n')
print(f'{known} of {n} pairs have a value')
