"""Decode signs.txt with key.tsv, compare every sign with decryption.txt and print the counts."""
import csv, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
K = {}
for r in csv.DictReader(open('key.tsv', encoding='utf8'), delimiter='\t'): K.setdefault(r['sign'], []).extend(r['plain'].split('/'))
R = dict(l.rstrip('\n').split('  ', 1) for l in open('decryption.txt', encoding='utf8'))
n = q = w = wq = 0; seen = set()
for l in open('signs.txt', encoding='utf8'):
    if l[0] == '#': continue
    f, s = l.rstrip('\n').split(': '); words = [x.split() for x in s.split('|')]; out = []
    for x in words:
        n += len(x); q += x.count('?'); w += 1; wq += '?' in x; seen |= set(x) - {'?'}
        out.append('?' * len(x) if set(x) == {'?'} else ''.join('?' if y == '?' else K[y][0] if len(K[y]) == 1 else '(' + '/'.join(K[y]) + ')' for y in x))
    good = [x for x in words if '?' not in x]; T = R['f. ' + f].split()
    ok = all(any(len(t) == len(x) and all(c in K[y] for c, y in zip(t, x)) for t in T) for x in good)
    print(f, ' '.join(out), '' if ok else '  << differs from decryption.txt')
print(n, 'signs, of them', q, 'not read;', len(seen), 'different;', w, 'words,', wq, 'with a gap')
