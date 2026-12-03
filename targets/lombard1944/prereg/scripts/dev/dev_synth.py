# Developpement (avant gel) : puissance de sa2 sur chiffres synthetiques faits du clair reel. Ne lit pas le chiffre reel.
import sys, os, random, subprocess, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *; from k1deduce import full_decrypt
BIN, iters, restarts = sys.argv[1], sys.argv[2], sys.argv[3]
cases = [tuple(map(int, x.split(','))) for x in sys.argv[4:]]
AL = 'ABCDEFGHIJKLMNOPQRSTUVXY'
for k1, k2 in cases:
    rnd = random.Random(k1 * 1000 + k2)
    P = list(plain()); P.insert(rnd.randrange(319), rnd.choice(AL)); P = ''.join(P)   # 320, 1 indel vs clair tape
    K1 = list(range(k1)); rnd.shuffle(K1); K2 = list(range(k2)); rnd.shuffle(K2)
    C = list(enc(enc(P, K1), K2))
    for _ in range(10): C[rnd.randrange(320)] = rnd.choice(AL)
    C = ''.join(C); t = time.time()
    out = subprocess.run([BIN, C, train_plain(), str(k1), str(k2), iters, restarts, '7'], capture_output=True, text=True).stdout.split()
    line = ' '.join(out).split('|'); o2 = list(map(int, line[1].split())); o1 = list(map(int, line[2].split()))
    d = dec(dec(C, o2), o1)
    tr = subprocess.run([BIN, C, train_plain(), str(k1), str(k2), '0', '1', '1', ','.join(map(str, K2))], capture_output=True, text=True).stdout.strip()
    dt = dec(dec(C, K2), K1)
    print(k1, k2, 'vrai K2 score', tr, 'train(vraiK2) %.3f' % agree_at(dt, train_positions()), 'score', out[2], 'K2 exact' if o2 == K2 else 'K2 faux', 'pos %s' % out[3], 'train %.3f' % agree_at(d, train_positions()), '%.1fs' % (time.time() - t), flush=True)
