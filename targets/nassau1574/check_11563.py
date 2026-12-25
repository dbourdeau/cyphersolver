"""python check_11563.py [--check]: WVO 5551 and WVO 5549 pp. 4-5 (catalogue 11563, Key B) rebuilt from key.tsv.
Checks that:
  1. every cipher token in alignment_11563.tsv matches transcription_5551.txt and transcription_5549_ps.txt in order;
  2. every non-bracketed cipher word matches key.tsv (fixed entries only) letter for letter (u=v, i=j), with the seven
     fixed French nomenclator values mapped transparently to their German archival equivalents for WVO 5549 pp. 4-5;
  3. the cipher-bearing words of reading_5551.md and reading_5549_ps.md match alignment_11563.tsv in order.
Writes decryption_5551.txt, decryption_5549_ps.txt, and COUNTS_11563.json; --check verifies them. Standard library only."""
import json, re, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCS = ['5551', '5549_ps']
GERMAN_NOM = {
    '153': 'Churfürst Pfalzgraf',
    '157': 'Bischoff zu Cöllen',
    '192': 'König von Frankreich',
    '202': 'Frankreich',
    '221': 'Holland',
    '336': 'Fußvolk',
    '339': 'Schützen',
}

read = lambda name: (HERE / name).read_text(encoding='utf-8')
table = lambda name: [r.split('\t') for r in read(name).splitlines()[1:]]
fold = lambda s: re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', s.lower())).replace('v', 'u').replace('j', 'i')

key = {r[0]: r[1] for r in table('key.tsv') if r[5] == 'fixed'}
for code in GERMAN_NOM:
    assert code in key, ('missing fixed key.tsv code', code)

rows = table('alignment_11563.tsv')
results = {}
counts_letters = {}
hole_words = {}
all_total = all_non_null = 0
distinct_non_null = set()

for d in DOCS:
    lines = [ln.split(' ', 1) for ln in read(f'transcription_{d}.txt').splitlines() if re.match(r'p\d', ln)]
    tokens = [(lab, t) for lab, body in lines for t in re.findall(r'\{[^}]*\}|\S+', body)]
    nums = [t for _, t in tokens if t[0] != '{']
    R = [r for r in rows if r[0] == d]
    signs = [n for r in R for n in r[2].split()]
    assert signs == nums, ('numbers differ', d)

    # Check reading alignment
    body = read(f'reading_{d}.md').split('## p. ', 1)[1]
    body = re.sub(r'(?m)^(## p\. )?\d+$', '', body)
    body_nc = re.sub(r'\{[^}]*\}', '', body)
    assert re.sub(r'[\s.,;:?!]', '', body_nc) == ''.join(re.sub(r'[\s.,;:?!]', '', r[3]) for r in R), ('reading words differ', d)

    # Verify each word against key.tsv (fixed values only)
    c = dict(cipher_words=0, key_alone=0, holes=0, open_codes=0, slips=0, numbers_total=len(nums), numbers_without_nulls=0, nulls=0)
    holes = []
    for n in nums:
        v = key.get(n, '?')
        if v == '-': c['nulls'] += 1
        else:
            c['numbers_without_nulls'] += 1
            distinct_non_null.add(n)
    all_total += c['numbers_total']; all_non_null += c['numbers_without_nulls']

    for _, page, sg_str, word, cls in R:
        sg = sg_str.split()
        c['cipher_words'] += 1
        if '[' in word:
            c['holes'] += 1
            if cls == 'slip': c['slips'] += 1
            else: c['open_codes'] += 1
            holes.append(f'{word} ({cls})')
        else:
            parts = []
            for n in sg:
                assert n in key, ('unfixed number in read word', d, n, word)
                v = key[n]
                if v == '-': continue
                if n in GERMAN_NOM: parts.append(GERMAN_NOM[n])
                else: parts.append(v)
            assert fold(''.join(parts)) == fold(word), ('mismatch', d, page, sg, parts, word)
            c['key_alone'] += 1
    c['key_alone_share'] = round(c['key_alone'] / c['cipher_words'], 3)
    counts_letters[d] = c
    hole_words[d] = holes

    # Build raw mechanical decryption_<d>.txt (nothing corrected)
    out = [f'# transcription_{d}.txt with key.tsv applied, nothing corrected (check_11563.py). {{words}} = in clear; . = one or more nulls; <x> = no value; (words) = fixed nomenclator value from key.tsv.']
    cur = None; w = ''
    for lab, t in tokens + [(None, None)]:
        if lab != cur:
            if cur: out.append(cur + ' ' + ' '.join(w.split()))
            cur, w = lab, ''
        if t is None: break
        if t[0] == '{': w += ' ' + t + ' '; continue
        v = key.get(t, '?')
        if v == '?': w += f' <{t}> '
        elif v == '-': w += '' if w.endswith('.') else '.'
        elif len(v) > 1: w += f' ({v}) '
        else: w += v
    results[f'decryption_{d}.txt'] = '\n'.join(out) + '\n'

counts_all = {
    'numbers_total': all_total,
    'numbers_without_nulls': all_non_null,
    'nulls': all_total - all_non_null,
    'distinct_without_nulls': len(distinct_non_null),
    'letters': counts_letters,
    'hole_words': hole_words,
}
results['COUNTS_11563.json'] = json.dumps(counts_all, ensure_ascii=False, indent=1) + '\n'

if '--check' in sys.argv:
    bad = [f for f, s in results.items() if read(f) != s]
    print('DIFFERS: ' + ', '.join(bad) if bad else 'same')
    sys.exit(bool(bad))
for f, s in results.items():
    (HERE / f).write_text(s, encoding='utf-8')
print(results['COUNTS_11563.json'])
