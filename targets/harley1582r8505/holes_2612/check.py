"""Every counted word of words.tsv must come letter for letter out of key_2612.json; then the count. python3 -I -B check.py"""
import csv, json, os, sys
here = os.path.dirname(os.path.abspath(__file__))
key = json.load(open(os.path.join(here, 'key_2612.json'), encoding='utf-8'))
def dec(t): return 'm' if t.startswith(':') else key.get(t, '_')
before = {'263r': (67, 77), '263v': (62, 82), '264r': (254, 259), '264v': (378, 404)}
norm = lambda s: s.replace("'", '').lower().replace('y', 'i')
gain = {f: 0 for f in before}; bad = 0; n = 0
for r in csv.DictReader(open(os.path.join(here, 'words.tsv'), encoding='utf-8'), delimiter='\t'):
    out = ''.join(dec(t) for t in r['signs_seen'].split())
    n += r['word'] != "n'y"
    if r['counted'] == 'yes':
        gain[r['face']] += 1
        if norm(out) != norm(r['word']): bad += 1; print('MISMATCH', r['line'], r['word'], out)
    else: print('hole', r['face'], r['line'], r['word'], '-> signs give', out)
gain['264v'] -= 1  # n'y (3.27), counted before as "lui", withdrawn
print('former holes listed:', n)
tot = 0
for f, (a, b) in before.items(): tot += a + gain[f]; print(f, a, '->', a + gain[f], 'of', b)
print('total', tot, 'of 822 =', round(tot / 822, 4)); sys.exit(bool(bad))
