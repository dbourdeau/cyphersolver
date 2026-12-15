import random
G=[l.strip() for l in open('/home/claude/bb_jablonowski/pages_G.txt') if l.strip()]
random.seed(20261204); d=random.sample(G,2); print('draw seed 20261204:',d)
r=G[:]; random.seed(9); random.shuffle(r); print('replacement order seed 9:',[x for x in r if x not in d][:6])
