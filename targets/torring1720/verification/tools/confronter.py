# confronter.py DOSSIER : valeurs deduites (figees avant, GEL-5) contre la feuille ; temoins : 1000 feuilles melangees
import csv, sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from table import *
D = sys.argv[1]; T = table(D)
A = [r for r in csv.reader(open(f'{D}/corpus/ajouts-2.tsv', encoding='utf-8'), delimiter='\t') if r[0].isdigit()]
print('number\tdeduced value\tsheet number\tsheet value\tresult'); ok = con = 0
for r in A:
    t = T.get(int(r[0])+27); s = 'absent' if t is None else 'same' if eq(r[1], t) else 'differs'; ok += s == 'same'; con += t is not None
    print('\t'.join((r[0], r[1], str(int(r[0])+27), t or '-', s)))
vs, ks, best, rnd = list(T.values()), list(T), 0, random.Random(1)
for _ in range(1000):
    rnd.shuffle(vs); S = dict(zip(ks, vs)); best = max(best, sum(eq(r[1], S.get(int(r[0])+27)) for r in A))
print(f'# {len(A)} deduced values, {con} with an entry on the sheet, {ok} the same ; best of 1,000 shuffled sheets {best}')
