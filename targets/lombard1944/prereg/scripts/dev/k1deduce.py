# Deduit K1 (1re passe) a partir du texte intermediaire I, par pavage glouton des colonnes du clair d'entrainement.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
def deduce(I, k1):
    N = len(I); P = train_plain() + '.' * max(0, N - 319)
    full, extra = divmod(N, k1)
    cols = {j: P[j::k1][:full + (j < extra)] for j in range(k1)}
    s, order_, unused = 0, [], set(range(k1))
    while unused:
        best = None
        for j in unused:
            L = len(cols[j]); seg = I[s:s + L]
            m = sum(1 for a, b in zip(seg, cols[j]) if a == b and b != '.')
            kn = sum(1 for b in cols[j] if b != '.')
            sc = m / kn if kn else 0
            if best is None or sc > best[0]: best = (sc, j)
        order_.append(best[1]); unused.discard(best[1]); s += len(cols[best[1]])
    return order_
def full_decrypt(Cv, k1, k2, ord2):
    I = dec(Cv, ord2); o1 = deduce(I, k1); return dec(I, o1), o1, I
