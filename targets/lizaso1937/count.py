"""Counts from groups.tsv, twice: without and with the values that rest on context.

python3 count.py            totals
python3 count.py --per      one line per telegram (also written to count_per_telegram.tsv)

A group is a code group of the telegram (clear words and struck groups are not counted).
  key      dictionary entry counted on the page image, sheet 685, Z alphabet, number table, the 1937 pencil corrections
  table    two-letter table v3 (passed its frozen held-out test)
  tested   a value added after the frozen tests that passed one (list numbers of test B; 89330 = se, test C)
  context  a value chosen by sense (other list numbers, words on missing dictionary pages, rebuilt letters, lost figures)
  ours     our correction of a group (never counted as read)
  open     not read
Read without context = key + table + tested. Read with context = that + context.
The July telegrams (T214-T227, T229) are in a second code whose dictionary is not in the file: counted apart.
"""
import csv, collections, os, sys
JULY = {f'T{n}' for n in range(214, 230)} - {'T228'}
C = collections.defaultdict(collections.Counter)
for x in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'groups.tsv')), delimiter='\t'):
    if x['class'] in ('clear', 'struck'):
        continue
    C[x['tel']][x['class']] += 1


def part(t):
    if t in JULY:
        return 'July code'
    if t.startswith('b1') or int(t[1:]) <= 58:
        return 'images 1-70 (Jan-Apr)'
    return 'images 71-274 (Apr-Jul)'


def line(name, c):
    n = sum(c.values()); a = c['key'] + c['table'] + c['tested']; b = a + c['context']
    return f"{name:28s} {n:6d} groups  without context {a:6d} = {a / n:6.1%}   with context {b:6d} = {b / n:6.1%}   ours {c['ours']:3d}  open {c['open']:4d}"


if __name__ == '__main__':
    P = collections.defaultdict(collections.Counter)
    for t, c in C.items():
        P[part(t)].update(c)
    allc = collections.Counter()
    for k in ('images 1-70 (Jan-Apr)', 'images 71-274 (Apr-Jul)'):
        print(line(k, P[k])); allc.update(P[k])
    print(line('all, July code apart', allc))
    print(line('July code (key sheet only)', P['July code']))
    tel = [t for t in C if t not in JULY]
    print('telegrams read (July apart):', len(tel))
    if '--per' in sys.argv:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'count_per_telegram.tsv'), 'w', newline='') as fh:
            w = csv.writer(fh, delimiter='\t', lineterminator='\n')
            w.writerow(['telegram', 'groups', 'key', 'table', 'tested', 'context', 'ours', 'open', 'read_without_context', 'read_with_context'])
            for t in sorted(C, key=lambda s: (s[:2] != 'b1', s if s.startswith('b1') else int(s[1:]))):
                c = C[t]; n = sum(c.values()); a = c['key'] + c['table'] + c['tested']
                w.writerow([t, n, c['key'], c['table'], c['tested'], c['context'], c['ours'], c['open'],
                            f'{a / n:.3f}' if n else '', f'{(a + c["context"]) / n:.3f}' if n else ''])
        print('written count_per_telegram.tsv')
