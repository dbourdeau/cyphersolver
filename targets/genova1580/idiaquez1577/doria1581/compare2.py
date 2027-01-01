"""Descriptive, after the second test. python compare2.py ../.. .    writes comparison_44.tsv"""
from compare import *
from measure2 import ends, best
o = ['sign\tvalue_here\tplaces\tpublished\tresult\tnote']
for l in (HERE / 'after_test_44.tsv').read_text(encoding='utf8').splitlines()[2:]:
    s, v, k, nt = (l.split('\t') + [''])[:4]
    b = [(base[s], 'genova1580')] if s == '29' else word.get(s, []) + (word.get(s.rstrip('_'), []) if s.endswith('_') else [])
    N = lambda x: fold({'V.Md.': 'vuestramagestad', 'V.Md': 'vuestramagestad', 'V. Md.': 'vuestramagestad', 'aviso': 'auiso', 'cuando': 'quando', 'Napoles': 'napoles', 'uirrey': 'virrey', 'cuidado': 'cuydado'}.get(x, x))
    vs = {N(x) + ('s' if s in ('91_', '99_') else '') for x, _ in b}; st = 'open' if v == '?' else 'not found published' if not b else 'same' if vs == {N(v)} else 'same as some' if N(v) in vs else 'different'
    o.append('\t'.join([s, v, k, '; '.join(sorted({f'{x} ({y})' for x, y in b})) or '-', st, nt]))
(HERE / 'comparison_44.tsv').write_text('\n'.join(o) + '\n', encoding='utf8'); print('\n'.join(o))
q['word'].update({s: 'vuestramagestad' for s in ('145*',)})
t = [x for _, r in lines('transcription_44.txt') for x in r]
def one(x):
    try: return decode([x], None, q)[0]
    except ValueError: return None
v = [one(x) for x in t]
w = ' '.join(l.split('\t')[1] for l in (HERE / 'reference_41.txt').read_text(encoding='utf8').splitlines() if l[0] != '#').split()
a, k = best(fold(''.join('?' if x is None else x for x in v)), *ends(w))
print('published tables, 40 lines of no. 44:', len(t), 'signs, without value', sum(x is None for x in v), sorted({x for x, y in zip(t, v) if y is None}), 'agreement', round(a, 4))
