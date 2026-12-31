"""Build key.tsv from alignment.tsv, the transcription and the Berlin table.
Run from the repository root: python targets/R1944/dudout/key-3112/build_key.py"""
import csv, re, collections, pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
TABLE = ROOT / 'targets/bourdeaux1799/dudout/berlin-table/TABLE-BERLIN.tsv'
CIPHER = ROOT / 'targets/R1944/texts/R1944_transcription.txt'
SAME_AS = {'267-': '267=', '354.': '354'}      # marks read otherwise in targets/toulon1803/R1944_transcription.txt


def rows(path):
    return list(csv.reader(open(path, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))


table = {r[0]: r for r in rows(TABLE)[1:]}
cipher, order = {}, []
for line in open(CIPHER, encoding='utf-8'):
    m = re.match(r'(L\d\d)  (.*)', line)
    if m:
        # a place number counts the groups of the line; dashes and lone strokes are not counted
        n = 0
        for t in m[2].split():
            if re.match(r'\d', t):
                n += 1
                place = f'{m[1]}.{n}'
                cipher[place] = t
                order.append(place)

fixed, seen = collections.OrderedDict(), set()
count = collections.Counter()
for place, clear, basis, note in ((r + [''] * 4)[:4] for r in rows(HERE / 'alignment.tsv')[1:]):
    a, _, b = place.partition('-')
    span = order[order.index(a):order.index(b or a) + 1]
    assert not seen & set(span), place
    seen |= set(span)
    for p in span:
        code = cipher[p].rstrip('?')
        code = SAME_AS.get(code, code)
        fixed.setdefault(code, []).append((p, clear, basis, note, cipher[p]))
assert seen == set(order), set(order) - seen

out = []
for code, uses in fixed.items():
    good = [u for u in uses if u[2] in ('table', 'neighbours')]
    t = table.get(code)
    if not good:
        status, value = 'open', ''
    else:
        value = '; '.join(dict.fromkeys(u[1] for u in good))
        nul = value == '<nul>'
        if t and t[2] == 'HIGH' and not nul or code in ('927+', '480v'):
            status = 'sure'
        elif t:
            status = 'probable'
        else:
            status = 'once'
    count[status] += 1
    count[status + ' groups'] += len(good) if good else len(uses)
    out.append([code, value, status, str(len(good)), ','.join(u[0] for u in good) or ','.join(u[0] for u in uses),
                t[1] if t else '', t[2] if t else '', t[3] if t else '',
                '; '.join(dict.fromkeys(u[3] for u in uses if u[3] and u[2] != 'open'))])
with open(HERE / 'key.tsv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('code\tvalue\tstatus\ttimes_here\tplaces\tberlin_value\tberlin_class\tberlin_times\tnote\n')
    for r in out:
        f.write('\t'.join(r) + '\n')
total = len(order)
done = sum(1 for u in fixed.values() for x in u if x[2] in ('table', 'neighbours'))
print(f'{total} groups, {len(fixed)} different codes; {done} groups with a value, {total - done} open')
print(dict(count))
