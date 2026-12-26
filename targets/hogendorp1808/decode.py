"""Apply key.tsv to N38_groups.txt and N05_groups.txt, write decryption.txt, count words_*.tsv.

python decode.py            write decryption.txt and print the counts
python clear_copy/check_N38.py  repeat the check of the values from the clear copy of No 5 on No 38
python verification/mesure.py verification/table_mesuree.tsv verification/n09_N09.txt verification/n09_N09_clair.txt out.tsv
                            repeat the held-out test on letter No 9 (seed fixed, about two minutes)
"""
import collections, csv, math, pathlib, re
H = pathlib.Path(__file__).resolve().parent
K = {r['number']: (r['value'], r['grade']) for r in csv.DictReader(open(H / 'key.tsv', encoding='utf-8'), delimiter='\t', quoting=3)}
out = ['# key.tsv applied group by group, nothing corrected. {x} = proposed value (grade D); {x*} = value fixed by the treaty (grade T); {x+} = by the clear copy of No 5 (grade C); <n> = no value; . = empty;',
       '# a|b = two attested forms; - after a value = the long dash (an ending)']
for p in ('N38', 'N05'):
    out.append(f'== {p}')
    for line in open(H / f'{p}_groups.txt', encoding='utf-8'):
        label, groups = line.rstrip('\n').split(': ', 1)
        o = []
        for g in groups.split():
            if g == '-' and o: o[-1] += '-'; continue
            v, grade = K.get(g.replace('?', ''), (None, ''))
            if v is None or '(' in g: o.append(f'<{g}>')
            elif v == '(empty)': o.append('.')
            elif v.startswith('('): o.append('[cancels]')
            else: o.append('{' + v + '}' if grade == 'D' else '{' + v + '*}' if grade == 'T' else '{' + v + '+}' if grade == 'C' else v)
        out.append(label + ': ' + ' '.join(o))
(H / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
tot = collections.Counter()
pct = lambda a, b: f'{math.floor(1000 * a / b) / 10:.1f}%'   # cut, never rounded up
for p in ('N38', 'N05'):
    c = collections.Counter(r['state'] for r in csv.DictReader(open(H / f'words_{p}.tsv', encoding='utf-8'), delimiter='\t', quoting=3))
    n = c['sure'] + c['treaty'] + c['copy'] + c['probable'] + c['open']; tot += c
    print(f"{p}: {n} words, sure {c['sure']} ({pct(c['sure'], n)}), treaty {c['treaty']}, copy {c['copy']}, probable {c['probable']}, open {c['open']}; {c['empty']} groups set aside as empty")
n = tot['sure'] + tot['treaty'] + tot['copy'] + tot['probable'] + tot['open']
print(f"both: {n} words, sure {tot['sure']} ({pct(tot['sure'], n)}), treaty {tot['treaty']}, copy {tot['copy']}, probable {tot['probable']}, open {tot['open']}")
