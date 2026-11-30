# Chiffres synthetiques faits du clair reel (jamais du chiffre reel) : calibration de beam.
#   usage : synth.py BIN B gap(0/1) k1,k2 ...
# Modele d'erreurs : clair vrai = clair tape + 1 lettre inseree au hasard (320) ; 10 lettres du chiffre remplacees.
# gap=1 : clair vrai = clair tape + 6 lettres inserees (325) ; 5 lettres consecutives du chiffre (positions 50-54) -> '?'.
import sys, os, random, subprocess, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
AL = 'ABCDEFGHIJKLMNOPQRSTUVXY'
def make(k1, k2, gap, seed):
    rnd = random.Random(seed)
    P = list(plain())
    for _ in range(6 if gap else 1): P.insert(rnd.randrange(len(P)), rnd.choice(AL))
    P = ''.join(P)
    K1 = list(range(k1)); rnd.shuffle(K1); K2 = list(range(k2)); rnd.shuffle(K2)
    C = list(enc(enc(P, K1), K2))
    for _ in range(10): C[rnd.randrange(len(C))] = rnd.choice(AL)
    if gap: C[50:55] = list('?????')
    return ''.join(C), K1, K2
def run(BIN, C, k1, k2, B, seed=1):
    out = subprocess.run([BIN, C, train_plain(), str(k1), str(k2), str(B), str(seed)], capture_output=True, text=True).stdout
    head, k2s, k1s = out.split('|')
    h = head.split(); return int(h[2]), float(h[4]), list(map(int, k2s.split())), list(map(int, k1s.split()))
if __name__ == '__main__':
    BIN, B, gap = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    for x in sys.argv[4:]:
        k1, k2 = map(int, x.split(',')); C, K1, K2 = make(k1, k2, gap, k1 * 1000 + k2 + 7 * gap)
        t = time.time(); sc, a1, o2, o1 = run(BIN, C, k1, k2, B)
        d = dec(dec(C.replace('?', '.'), o2), o1) if o2 else ''
        tr = agree_at(d, train_positions()) if d else 0
        print(k1, k2, 'faisceau', sc, 'K2', 'exact' if o2 == K2 else 'faux', 'pos %.3f train %.3f' % (a1, tr), '%.1fs' % (time.time() - t), flush=True)
