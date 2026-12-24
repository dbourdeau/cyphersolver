"""key_proposal_v2.tsv: one letter value for each own shape, with the counts it rests on (places where both neighbours agree with
the 1867 print: pp. 191-192 from print_shapes.tsv, pp. 193-194 from heldout_shapes.tsv). Values that differ from the frozen
shape_values.tsv were changed AFTER the held-out test, with the print open; the test uses none of them.
Run: python -I -B key_proposal_v2.py"""
import pathlib
H = pathlib.Path(__file__).resolve().parent
rd = lambda f: [l.split('\t') for l in (H / f).read_text(encoding='utf-8').splitlines()[1:]]
fz = {r[0]: r[3] for r in rd('shape_values.tsv')}; fz['/'] = 'null'; fz['//'] = 'null'
new = {'//': 'c', 'dn': 'uu', 'bD': 'tt', 'sq': 'x', '2L': 'ee', 'kl': 's', 'lam': 's or z', 'wb': 's or z', 'cb': 'a', 'mm': 'm', '8': 'a (g twice on pp. 193-194: 8 and 8b not always distinct)', 'i': 'open'}
a = {r[0]: r for r in rd('print_shapes.tsv')}; b = {r[0]: r for r in rd('heldout_shapes.tsv')}
o = ['own shape\tfrozen value\tproposed value\tchanged\tprinted letters pp. 191-192\tprinted letters pp. 193-194\tplaces']
order = list(dict.fromkeys(['/', '//'] + list(fz) + ['cb']))
for s in order:
    f = fz.get(s, 'none'); v = new.get(s, f); n = sum(int(x[s][2]) for x in (a, b) if s in x)
    o.append(f"{s}\t{f}\t{v}\t{'yes' if v != f else 'no'}\t{a[s][4] if s in a else '-'}\t{b[s][4] if s in b else '-'}\t{n}")
(H / 'key_proposal_v2.tsv').write_text('\n'.join(o) + '\n', encoding='utf-8', newline='\n')
print(len(o) - 1, 'shapes;', sum('\tyes\t' in l for l in o), 'values changed')
