"""score.py: replays the tally of the blind shape test of 27 Dec 2026 from results.tsv. Standard library only."""
import csv, pathlib
R = list(csv.DictReader(open(pathlib.Path(__file__).with_name('results.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
dec = lambda r: r['sorter_1'] if r['sorter_1'] == r['sorter_2'] != 'undecided' else None
for lot in '123':
    H = [r for r in R if r['lot'] == lot and r['kind'] == 'held-back']; D = [r for r in H if dec(r)]
    print(f'lot {lot}: {len(H)} held-back signs, {len(D)} decided, {sum(dec(r) == r["transcribed"] for r in D)} as transcribed')
    for c in '8$qg9':
        h = [r for r in H if r['transcribed'] == c]
        if h: print('   ', c, len(h), 'decided', sum(bool(dec(r)) for r in h), 'as transcribed', sum(dec(r) == c for r in h))
for r in R:
    if r['kind'] != 'held-back': print(r['item'], r['ref'], r['signs_before'], 'sign', r['sign'], 'was', r['transcribed'], '->', r['sorter_1'], '/', r['sorter_2'])
