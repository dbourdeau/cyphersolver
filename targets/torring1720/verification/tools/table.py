# feuille de La Haye (scan 94, copie d'A. Beling, PR #3983) : numero + 27 ; egalite a une finale muette pres
import csv
from commun import norm
def table(D):
    return {int(r[0]): r[1] for r in csv.reader(open(f'{D}/corpus/dalonne-scan094.tsv', encoding='utf-8'), delimiter='\t') if r and r[0].isdigit()}
def alt(v):
    o = set()
    for x in v.split(' | '):
        o.add(norm(x))
        if '-' in x: a, b = x.split('-', 1); o |= {norm(a), norm(b)}
    return o
def eq(v, t):
    v = norm(v); return bool(t) and any(x and (v == x or (len(v) > 2 and x in (v+'e', v+'s'))) for x in alt(t))
