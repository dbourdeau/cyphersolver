"""Decode trees.txt (tree_key.txt) and numbers.txt (ordinary letter values) and compare the two."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
K = {int(l[0]): l[3:].split() for l in open('tree_key.txt', encoding='utf8') if l[:1].isdigit()}
A = ' '.join(K[r] and ' '.join(K[r]) for r in sorted(K)).split()
V = dict(zip([1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400], A))
T = [l for l in open('trees.txt', encoding='utf8').read().strip().split('\n') if not l.startswith('#')]
N = open('numbers.txt', encoding='utf8').read().strip().split('\n')
for t, n in zip(T, N):
    a = [''.join('?' if '?' in x else K[int(x[0])][int(x[2]) - 1] for x in w.split()) for w in t.split('/')]
    b = [''.join(V[int(x)] for x in w.split()) for w in n.split('/')]
    print(' '.join(a)); print(' '.join(b))
