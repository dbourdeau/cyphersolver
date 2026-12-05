# check.py COMBINED EXPECTED : compares the named lines of a combined file to expected lines; prints PASS/FAIL per line.
import sys, re
comb, exp = sys.argv[1], sys.argv[2]
got, page = {}, None
for l in open(comb, encoding='utf-8'):
    l = l.rstrip('\n')
    m = re.match(r'=== PAGE (\S+) ===', l)
    if m: page = m.group(1); continue
    m = re.match(r'(L\d+[a-z]*)\b ?(.*)$', l)
    if m and page: got[(page, m.group(1))] = m.group(2)
ok = bad = 0
for l in open(exp, encoding='utf-8'):
    if not l.strip(): continue
    spec, why = l.rstrip('\n').split('\t')
    pg, lab, want = spec.split(' ', 2)
    g = got.get((pg, lab))
    if g == want: ok += 1; print('PASS %s %s %s   [%s]' % (pg, lab, g, why))
    else: bad += 1; print('FAIL %s %s want %r got %r   [%s]' % (pg, lab, want, g, why))
print('%s: %d pass, %d fail' % (exp, ok, bad))
sys.exit(1 if bad else 0)
