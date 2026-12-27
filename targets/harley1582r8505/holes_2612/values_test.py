"""Test of the two new values (PREREG.md, "Test of a value"). Run: python3 -I -B values_test.py <print_xlix.txt> <print_xlviii.txt>
Random draws are taken from the letters of the two printed pieces (header lines skipped), seed 2612."""
import csv, random, re, sys, unicodedata, os
from collections import Counter
here = os.path.dirname(os.path.abspath(__file__))
txt = ''
for f in sys.argv[1:3]:
    txt += '\n'.join(open(f, encoding='utf-8').read().split('\n')[1:])
txt = unicodedata.normalize('NFD', txt.lower())
letters = re.sub('[^a-z]', '', txt)
rows = list(csv.DictReader(open(os.path.join(here, 'values_test.tsv'), encoding='utf-8'), delimiter='\t'))
rnd = random.Random(2612)
print('letters of the print:', len(letters))
for sign, val in (('I1', 's'), ('XX', 'x')):
    r = [x for x in rows if x['sign'] == sign]
    n = len(r); new = sum(x['seen_before_protocol'] == 'no' for x in r)
    c = Counter(x['letter_required'] for x in r)
    hit = c[val]; share = hit / n
    best = c.most_common(1)[0]
    ge = sum(sum(rnd.choice(letters) == val for _ in range(n)) / n >= share for _ in range(10000))
    ok = n >= 3 and new >= 2 and share >= 0.8 and best[0] == val and ge / 10000 <= 0.001
    print(f'{sign} = {val}: {hit}/{n} places ({share:.3f}), {new} not seen before; other letters {dict(c)}; '
          f'freq of {val} in print {letters.count(val)/len(letters):.4f}; draws reaching it {ge}/10000 ->', 'ACCEPTED' if ok else 'REJECTED')
