"""python3 targets/hyde1818b/second_transcription/count.py   (from the repository root; needs numpy, as v10_relabel.py does)
1. Rebuilds the agreement figures of README.md from readings.tsv, and checks that its published column is the published transcription.
2. Counts the coded words of 6154 again with the project's own counter (research/reading_audit/v10_relabel.py) after the
   13 brackets of settled.tsv are opened. The published reading file is read, not changed."""
import csv, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent; T = HERE.parent; ROOT = T.parents[1]
sys.path[:0] = [str(ROOT / 'research' / 'reading_audit'), str(ROOT / 'docs'), str(ROOT)]
table = lambda p: list(csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'))
R = table(HERE / 'readings.tsv')
letters = [r for r in R if r['letter'] in ('6153', '6154')]
G = table(T / 'groups.tsv')
assert [(r['page'], r['published'].strip('?')) for r in letters] == [(g['folio'], g['number']) for g in G]
num = lambda x: re.match(r'\d*', x).group()
for name, S in (('6153 and 6154', letters), ('key sources (March 1818, January 1820)', [r for r in R if r not in letters])):
    sure = [r for r in S if '?' not in r['published']]; doubt = [r for r in S if '?' in r['published']]
    print(f"{name}: {len(sure)} undoubted, A {sum(num(r['reader_A']) == r['published'] for r in sure)}, "
          f"B {sum(num(r['reader_B']) == r['published'] for r in sure)}; {len(doubt)} doubtful, confirmed {sum(r['result'] == 'confirmed' for r in doubt)}")
import v10_relabel as v
new = {}
for d in ('6153', '6154'):
    t = (T / f'reading_{d}_fr.md').read_text(encoding='utf-8'); a = v.measure_text(t, {'cipher_markup': '⟦⟧'})
    for r in table(HERE / 'settled.tsv'):
        if r['letter'] != d: continue
        assert t.count(r['published_text']) == 1, r['published_text']
        t = t.replace(r['published_text'], r['text_if_accepted'])
    b = v.measure_text(t, {'cipher_markup': '⟦⟧'}); new[d] = (a, b)
    print(d, 'published', a['words'], 'of', a['words'] + a['holes'], '| if accepted', b['words'], 'of', b['words'] + b['holes'])
s = [sum(x[i]['words'] for x in new.values()) for i in (0, 1)]; n = sum(x[0]['words'] + x[0]['holes'] for x in new.values())
print(f'both: published {s[0]} of {n} ({s[0]/n:.1%}), if accepted {s[1]} of {n} ({s[1]/n:.1%})')
