"""totals.py: the counted readings of flemming1716 by the repository's measure (research/reading_audit/v10_relabel.py,
whose 'words' are the words read; cipher words = words + holes), from the image alone and under the counting rule of
26 Dec 2026 (counting_rule.tsv: words whose doubtful group counts because the fitting reading is in both blind readers'
shapes). Run from targets/flemming1716/ in a checkout that has research/reading_audit/."""
import csv, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent.parent / 'research' / 'reading_audit'))
import v10_relabel as v10
READINGS = ['reading/03-0137.md', 'reading/03-0139.md', 'reading/03-0147.md', 'reading/03-0313.md', 'reading/03-0331.md',
            'reading/03-0390.md', 'reading/04-0096.md', 'reading/04-0248.md',
            'manteuffel-aug1716b/reading/03-0321.md', 'manteuffel-aug1716b/reading/03-0356.md',
            'manteuffel-aug1716b/reading/03-0363.md', 'manteuffel-aug1716b/reading/03-0368.md',
            'reading/04-0109.md', 'reading/04-0117.md']
rule = {r['reading']: int(r['words_counted_under_rule']) for r in csv.DictReader(open(HERE / 'counting_rule.tsv', encoding='utf-8'), delimiter='\t')}
T = R = N = 0
print('reading\tcipher_words\tread_image\tread_rule')
for f in READINGS:
    t = (HERE / f).read_text(encoding='utf-8')
    m = v10.measure_text(t, v10.declaration(t))
    n, r = m['words'] + m['holes'], m['words']
    print('%s\t%d\t%d\t%d' % (f, n, r, r + rule.get(f, 0)))
    N += n; T += r; R += r + rule.get(f, 0)
print('ALL\t%d\t%d (%.3f)\t%d (%.3f)' % (N, T, T / N, R, R / N))
