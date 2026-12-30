"""Recount the read words of the folder (sure words only) and check the evidence for sun = lu.
Usage, from targets/santacruz1624: python3 dudout/scripts/count_words.py"""
import re, csv
tot = read = 0
for name, f in (('D.114', '5452'), ('D.116', '5453')):
    rows = list(csv.DictReader(open('vandergalien/%s/words.tsv' % f, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
    n = sum(int(r['count']) for r in rows); s = sum(int(r['count']) for r in rows if r['status'] == 'sure')
    print(name, s, 'of', n, round(s / n, 3)); tot += n; read += s
t = open('reading_D94.md', encoding='utf-8').read().split('## Reading\n')[1].split('\nCount:')[0]
words = re.sub(r'[,;.]', ' ', t).split()
s = sum(1 for w in words if w[0] not in '{[\u2039')
print('D.94', s, 'of', len(words), round(s / len(words), 3)); tot += len(words); read += s
print('total', read, 'of', tot, round(read / tot, 3), '| 95% needs', -(-95 * tot // 100))
ev = [l.rstrip('\n').split('\t') for l in open('dudout/pair_checks.tsv', encoding='utf-8') if l[0] != '#'][1:]
for sign in dict.fromkeys(e[0] for e in ev):
    e = [x for x in ev if x[0] == sign]
    print(sign, len(e), 'places cited,', len({x[1] for x in e}), 'pairs, values', sorted({x[5] for x in e}))
