"""Cipher words of four telegrams of 1915 read by the key, by the office decipherment, or not (RULE.md).
Run from anywhere: python count_office.py [--check]. Writes words_office.tsv; --check only compares."""
import csv, io, os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); UP = os.path.dirname(HERE)
T = [('ricaut', 'words_ricaut_1915-01-09.tsv', None, 'office_copy_ricaut_1915-01-09.txt'),
     ('obregon23', 'words_obregon_1915-04.tsv', '1915-04-23', 'office_copy_obregon_1915-04-23.txt'),
     ('obregon30', 'words_obregon_1915-04.tsv', '1915-04-30', 'office_copy_obregon_1915-04-30.txt'),
     ('denegri', 'words_denegri_1915-05.tsv', '1915-05-15', 'office_copy_denegri_1915-05-15.txt')]
def rows(p): return list(csv.DictReader(io.open(p, encoding='utf-8', newline=''), delimiter='\t'))
def flat(s): return ' '.join(''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower().split())
def edits(a, b):
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1): p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != y))
    return d[-1]
holes = rows(os.path.join(HERE, 'holes.tsv'))
out = ['telegram\tcipher\tkey_output\toffice\tletters_off\tsource']
summary = []
for tel, table, day, sheet in T:
    text = flat(' '.join(l for l in io.open(os.path.join(UP, sheet), encoding='utf-8') if not l.startswith('#')))
    todo = [h for h in holes if h['telegram'] == tel]
    n = key = office = loose = 0
    for r in rows(os.path.join(UP, table)):
        if day and r['telegram'] != day: continue
        n += 1
        if r['read'] == 'yes':
            key += 1; out.append('\t'.join([tel, r['cipher'], r['key output'], '', '', 'key'])); continue
        h = todo.pop(0)
        assert h['key_output'] == r['key output'], (tel, h['key_output'], r['key output'])
        assert flat(h['context_in_office_sheet']) in text, (tel, h['context_in_office_sheet'])
        target = 'dificultas' if h['office'] == 'dificultades' else h['office']
        k = re.sub(r'\[.\]', '?', h['key_output'])
        e = edits(k, target)
        ok = h['form'] == 'same'
        good = ok and e <= 2 and 2 * e <= len(target)
        office += good; loose += ok
        out.append('\t'.join([tel, r['cipher'], r['key output'], h['office'], str(e), 'office' if good else 'hole']))
    assert not todo, todo
    c = key + office
    summary.append(f'{tel}: {n} cipher words; key alone {key} ({key/n:.1%}); key or office {c} ({c/n:.1%}), holes {n-c}; '
                   f'without the limit on letters {key+loose} ({(key+loose)/n:.1%}); '
                   f'bar: {"at most 2 holes" if n < 40 else f"{-(-95*n//100)} words"}')
s = '\n'.join(out) + '\n'; p = os.path.join(HERE, 'words_office.tsv')
if '--check' in sys.argv: assert io.open(p, encoding='utf-8', newline='').read() == s, 'words_office.tsv differs'
else: io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('\n'.join(summary))
