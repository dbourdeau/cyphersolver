"""Own replay (not the contributor's script) for Craig Vander Galien's Liliencron edition (issue #1386). From the sign-by-sign
alignments (liliencron_cvg/documents/*/alignment.tsv) and the frozen key (liliencron_cvg/key/v3.0.json) it counts the cipher
slots by status, recomputes strict coverage per dispatch and in total against the edition's coverage.tsv, and checks that every
`inherited` slot carries the key's value (an umlaut written as a suprascript mark on the number is the one allowed difference).
It tests that alignments, key and coverage table agree with one another, not that the witnesses agree with the manuscript.
Re-run on v1.1.0, 8 Dec 2026 (round 26). Run from the repository root: python -I targets/biermann1675/replay/replay_liliencron.py"""
import csv, glob, json, collections, os
L = 'targets/biermann1675/liliencron_cvg/'
key = json.load(open(L + 'key/v3.0.json', encoding='utf-8'))
print('key entries', len(key), dict(collections.Counter(v['kind'] for v in key.values())))
cov = {r['dispatch']: r for r in csv.DictReader(open(L + 'documents/coverage.tsv', encoding='utf-8'), delimiter='\t')}
tot = collections.Counter(); diff = collections.Counter(); notkey = 0; bad = []
for f in sorted(glob.glob(L + 'documents/1675-*/alignment.tsv')):
    d = os.path.basename(os.path.dirname(f)); c = collections.Counter()
    for r in csv.DictReader(open(f, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if r['status'] == 'clear':
            continue
        c[r['status']] += 1
        if r['status'] == 'inherited':
            k = key.get(r['token'].rstrip('"?'))
            if k is None:
                notkey += 1
            elif k['value'] != r['reading']:
                diff[(k['value'], r['reading'])] += 1
    # v1.1.0 (filed 8 Dec 2026) adds the statuses 'reviewed sign' (a mapped sign), 'reviewed word' and 'probable' (slots not mapped)
    mapped = c['inherited'] + c['context'] + c['row prediction'] + c['reviewed sign']
    slots = mapped + c['word conjecture'] + c['unmapped'] + c['uncertain'] + c['probable'] + c['reviewed word']
    row = cov.get(d)
    if row and row['slots'].isdigit() and (int(row['slots']), int(row['mapped'])) != (slots, mapped):
        bad.append((d, slots, mapped, row['slots'], row['mapped']))
    tot.update({'slots': slots, 'mapped': mapped, 'word conjecture': c['word conjecture'], 'unmapped': c['unmapped'], 'uncertain': c['uncertain']})
print('dispatches', len(glob.glob(L + 'documents/1675-*/alignment.tsv')), '| coverage rows that differ from the recount:', bad)
print('slots %d, mapped %d (%.2f%%), word conjectures %d, unmapped %d, uncertain %d' %
      (tot['slots'], tot['mapped'], 100.0 * tot['mapped'] / tot['slots'], tot['word conjecture'], tot['unmapped'], tot['uncertain']))
print('inherited slots whose number is not in the key:', notkey)
only_umlaut = sum(n for (a, b), n in diff.items() if len(a) == len(b) and a[:-1] == b[:-1] and a[-1] + b[-1] in ('aä', 'oö', 'uü'))
print('inherited slots read differently from the key value:', sum(diff.values()), '| of them only an umlaut:', only_umlaut)
