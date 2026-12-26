"""Apply key_rosson.tsv to the numbers of the two letters; writes decryption_rosson.txt (unedited output).
A three-figure number 110-533 names the table (first figure) and gives a letter (last two); two-figure numbers stay in that table."""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
rows = [l.split('\t') for l in (H / 'key_rosson.tsv').read_text(encoding='utf-8').splitlines() if l and l[0] != '#']
abc = rows[0][1:]; T = {int(r[0]): dict(zip(map(int, r[1:]), abc)) for r in rows[1:] if r[0].isdigit()}
CODE = {int(r[1]) for r in rows if r[0] == 'code'}
def decode(nums):
    out, t = '', None
    for n in nums:
        if n in CODE: out += f' <{n}> '; continue
        if n > 99: t, n = divmod(n, 100); out += ' '
        out += T[t].get(n, f'[{n}]')
    return ' '.join(out.split())
a = (H / 'a_beverning_1653.txt').read_text(encoding='utf-8')
out = []
for k in '123':
    out.append(f'p. 435, passage {k}: ' + decode(map(int, re.findall(r'\d+', re.search(rf'CIPHER passage {k} ---\n(.*?)--- clear', a, re.S)[1]))))
out.append('p. 435, end: ' + decode([128]))
b = (H / 'c_boreel_1653-09-13.txt').read_text(encoding='utf-8').splitlines()[-1]
out.append('p. 454: ' + decode(map(int, re.findall(r'\d+', b))))
(H / 'decryption_rosson.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print('\n'.join(out))
