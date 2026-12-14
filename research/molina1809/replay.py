"""Apply the C-clef table first, compare against the aligned clear copy second."""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def rows(name):
    with (ROOT / name).open(encoding='utf-8', newline='') as source:
        yield from csv.DictReader(source, delimiter='\t')

def replay():
    table = {r['staff_position-evidence']: r['label'] for r in rows('key-c.tsv')}
    assert len(table) == 20 and '15+' not in table
    table['15+'] = 'RR'  # The additional marked form in Figure 7b, middle staff.
    corrections = {(int(r['stave']), int(r['bar']), int(r['note'])): r['position']
                   for r in rows('later-overrides.tsv')}
    words = {}
    counts = Counter()
    skipped = []
    for path in ('staves.tsv', 'later-staves.tsv'):
        for r in rows(path):
            if not r['positions']:
                skipped.append((r['stave'],r['bar']))
                continue
            s, b = int(r['stave']), int(r['bar'])
            notes = r['positions'].split()
            assert (s,b) not in words
            settled = [corrections.pop((s,b,i),raw) for i,raw in enumerate(notes,1)]
            words[s,b] = ''.join(table[pos] for pos in settled)
            counts[s] += len(notes)
    assert not corrections and skipped == [('4','12'), ('8','')]
    assert list(counts.values()) == [27,45,49,46,50,51,50]
    assert len(words) == 73 and sum(counts.values()) == 318
    return words

if __name__ == '__main__':
    decoded = replay()
    lines = []
    for name in ('clear-bars.txt', 'later-clear-bars.txt'):
        lines.extend((ROOT/name).read_text(encoding='utf-8').splitlines())
    clear = {(s,b):v for s,line in enumerate(lines,1) for b,v in enumerate(line.split(),1)}
    assert clear.keys()==decoded.keys()
    print('stave\tbar\treading\tclear_copy\tcomparison')
    for (s,b),v in decoded.items():
        w = clear[s,b]
        print(s,b,v,w,'same' if v==w else 'different',sep='\t')
    assert {k:(v,clear[k]) for k,v in decoded.items() if v!=clear[k]} == {
        (2,9):('I','Y'),(3,4):('RECONPENSA','RECOMPENSA'),
        (5,10):('I','Y'),(6,9):('IA','YA')}
