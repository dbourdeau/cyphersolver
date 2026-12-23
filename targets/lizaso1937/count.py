"""Counts from groups.tsv, three ways: without tested or context values, without context values, and with them.

python3 count.py            totals, by part and by month
python3 count.py --per      one line per telegram (also written to count_per_telegram.tsv)

A group is a code group of the telegram (clear words and struck groups are not counted).
  key      dictionary entry counted on the page image, sheet 685, Z alphabet, number table, the 1937 pencil corrections
  table    two-letter table v3 (passed its frozen held-out test; also in the key file)
  tested   a value added after the frozen tests that passed one (list numbers of test B; 89330 = se, test C)
  context  a value chosen by sense (other list numbers, words on missing dictionary pages, rebuilt letters, lost figures)
  ours     our correction of a group (never counted as read)
  open     not read
Without tested = key + table. Without context = that + tested (the main count). With context = that + context.
The share is always over all code groups. The month of a telegram is the transcription_1937-MM.txt that holds it.
"""
import csv, collections, glob, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
C = collections.defaultdict(collections.Counter)
for x in csv.DictReader(open(os.path.join(HERE, 'groups.tsv'), encoding='utf-8'), delimiter='\t'):
    if x['class'] in ('clear', 'struck'):
        continue
    C[x['tel']][x['class']] += 1
MONTH = {}
for f in sorted(glob.glob(os.path.join(HERE, 'transcription_1937-*.txt'))):
    for t in re.findall(r'^## (\S+)', open(f, encoding='utf-8').read(), re.M):
        MONTH[t] = os.path.basename(f)[14:21]          # T001 here is T01 in groups.tsv


def part(t):
    return 'images 1-70 (Jan-Apr)' if t.startswith('b1') or int(t[1:]) <= 58 else 'images 71-274 (Apr-Jul)'


def line(name, c):
    n = sum(c.values()); k = c['key'] + c['table']; a = k + c['tested']; b = a + c['context']
    return (f"{name:24s} {n:6d} groups  without tested {k:6d} = {k / n:6.1%}   without context {a:6d} = {a / n:6.1%}   "
            f"with context {b:6d} = {b / n:6.1%}   tested {c['tested']:3d}  ours {c['ours']:3d}  open {c['open']:3d}")


if __name__ == '__main__':
    P = collections.defaultdict(collections.Counter)
    for t, c in C.items():
        for k in (part(t), MONTH[t if t in MONTH else f'T{int(t[1:]):03d}'], 'all'):
            P[k].update(c)
    for k in ['images 1-70 (Jan-Apr)', 'images 71-274 (Apr-Jul)', 'all'] + sorted(set(MONTH.values())):
        print(line(k, P[k]))
    print('telegrams with code groups:', len(C))
    if '--per' in sys.argv:
        with open(os.path.join(HERE, 'count_per_telegram.tsv'), 'w', newline='') as fh:
            w = csv.writer(fh, delimiter='\t', lineterminator='\n')
            w.writerow(['telegram', 'groups', 'key', 'table', 'tested', 'context', 'ours', 'open', 'read_without_tested', 'read_without_context', 'read_with_context'])
            for t in sorted(C, key=lambda s: (s[:2] != 'b1', s if s.startswith('b1') else int(s[1:]))):
                c = C[t]; n = sum(c.values()); k = c['key'] + c['table']; a = k + c['tested']
                w.writerow([t, n, c['key'], c['table'], c['tested'], c['context'], c['ours'], c['open'],
                            f'{k / n:.3f}', f'{a / n:.3f}', f'{(a + c["context"]) / n:.3f}'])
        print('written count_per_telegram.tsv')
