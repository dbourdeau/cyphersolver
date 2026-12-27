"""Strict word count for outcome.fraction_read, by RULE.md. Usage, from targets/matignon1584c1: python3 -I dudout/fraction_read/count.py"""
import csv, math, re


def marked(path):
    """(words, holes): space-separated words; a word with any mark is a hole."""
    n = h = 0
    for l in open(path, encoding='utf-8'):
        m = re.match(r'^(\w+):\s*(.*)$', l.rstrip('\n'))
        if not m:
            continue
        for w in m.group(2).split():
            n += 1
            h += bool(re.search(r'[{}\[\]‹›?]', w))
    return n, h


def signs(path, labels):
    n = 0
    for l in open(path, encoding='utf-8'):
        m = re.match(r'^(\w+):\s*(.*)$', l.split('  #')[0].rstrip('\n'))
        if m and m.group(1) in labels:
            n += len([t for t in re.sub(r'\[[^\]]*\]', ' ', m.group(2)).split() if t != '//'])
    return n


a = marked('texts/reading_marked.txt')
f = list(csv.DictReader(open('contributor_tydverk/f24_word_alignment.tsv', encoding='utf-8'), delimiter='\t'))
b = len(f), sum(r['aligned_status'] == 'hole_unwitnessed' for r in f)
c = marked('siblings/lecture/E1_reading_marked.txt')
tail = signs('siblings/transcription/E_pass1.txt', {'E1L13', 'E1L14'})
for name, per in (('signs per word of ff. 151-152', 2998 / a[0]), ('signs per word of f. 54', 432 / c[0])):
    d, e = math.ceil(tail / per), math.ceil(456 / per)
    rows = [('ff. 151r-152r',) + a, ('f. 24r',) + b, ('f. 54r ll. 3-12',) + c,
            (f'f. 54r ll. 13-14, {tail} signs, est.', d, d), ('f. 85r, 456 signs, est.', e, e)]
    print(f'# sizes estimated with the {name}: {per:.2f}')
    for x, n, h in rows:
        print(f'{x:36} {n - h:4}/{n:<4} {(n - h) / n:.3f}')
    N, H = sum(r[1] for r in rows), sum(r[2] for r in rows)
    print(f'{"total":36} {N - H:4}/{N:<4} {math.floor(1000 * (N - H) / N) / 1000:.3f} (truncated)')
