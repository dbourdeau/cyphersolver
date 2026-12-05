import sys, os
od, exp = sys.argv[1], sys.argv[2]; ok = bad = 0
for l in open(exp, encoding='utf-8'):
    if not l.strip(): continue
    pg, want, why = l.rstrip('\n').split('\t')
    rows = [r.rstrip('\n') for r in open(os.path.join(od, 'tx_%s.txt' % pg), encoding='utf-8')]
    if want in rows: ok += 1; print('PASS %s %r  [%s]' % (pg, want, why))
    else: bad += 1; print('FAIL %s want %r; file has %r  [%s]' % (pg, want, rows, why))
print('%d pass, %d fail' % (ok, bad)); sys.exit(1 if bad else 0)
