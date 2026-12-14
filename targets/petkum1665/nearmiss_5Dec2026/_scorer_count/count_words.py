# count_words.py v1 (5 Dec 2026). Counts frozen judge tables, one per letter; never pools.
# Usage: python3 -I count_words.py JUDGE_<letter>.tsv [...]   (letter name = file name without 'JUDGE_' prefix and '.tsv')
# Input TSV: columns word<TAB>units<TAB>verdict<TAB>reason ; optional header line starting 'word'; lines starting '#' and blank lines skipped.
#   verdict must be exactly S, E or N (anything else stops the count). units = the decoded units of the word joined by '·'.
# Output per letter: S, E, N, words = S+E+N (checked), strict = S/(S+E+N) as a fraction and a percentage to 2 places,
#   against the read bar 95% and the 65% line. No pooled figure is printed.
import sys, os

def count(path):
    c = {'S': 0, 'E': 0, 'N': 0}; units = 0; rows = 0
    for i, l in enumerate(open(path, encoding='utf-8'), 1):
        l = l.rstrip('\n')
        if not l.strip() or l.startswith('#') or (rows == 0 and l.lower().startswith('word\t')):
            continue
        p = l.split('\t')
        if len(p) < 3:
            sys.exit('STOP: %s line %d has fewer than 3 columns' % (path, i))
        v = p[2].strip()
        if v not in c:
            sys.exit('STOP: %s line %d verdict %r is not S/E/N' % (path, i, v))
        c[v] += 1; rows += 1
        units += len([u for u in p[1].split('·') if u.strip()])
    return c, rows, units

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__ or 'usage: count_words.py JUDGE_<letter>.tsv ...')
    print('letter\tS\tE\tN\twords\tstrict\tpercent\tread_bar_95\tline_65\tunits_listed\tarithmetic')
    for path in sys.argv[1:]:
        name = os.path.basename(path)
        name = name[len('JUDGE_'):] if name.startswith('JUDGE_') else name
        name = name[:-4] if name.endswith('.tsv') else name
        c, rows, units = count(path)
        tot = c['S'] + c['E'] + c['N']
        assert tot == rows
        if tot == 0:
            print('%s\t0\t0\t0\t0\t-\t-\t-\t-\t%d\tno words judged' % (name, units)); continue
        pct = 100.0 * c['S'] / tot
        print('%s\t%d\t%d\t%d\t%d\t%d/%d\t%.2f%%\t%s\t%s\t%d\tstrict = S/(S+E+N) = %d/(%d+%d+%d) = %d/%d = %.4f' % (
            name, c['S'], c['E'], c['N'], tot, c['S'], tot, pct,
            'met' if c['S'] * 100 >= 95 * tot else 'not met', 'at or above' if c['S'] * 100 >= 65 * tot else 'below',
            units, c['S'], c['S'], c['E'], c['N'], c['S'], tot, c['S'] / tot))

if __name__ == '__main__':
    main()
