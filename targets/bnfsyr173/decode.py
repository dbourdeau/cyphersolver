"""Decode groups.txt (first letter of every group; spʾ is a dummy) and trees.txt (tree_key.txt)."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
for l in open('groups.txt', encoding='utf8'): print(''.join(g.strip()[0] for g in l.split('.')))
K = {int(l[0]): l[3:].split() for l in open('tree_key.txt', encoding='utf8') if l[:1].isdigit()}
for w in open('trees.txt', encoding='utf8').read().split('\n')[1].split('/'):
    print(''.join('ʾbgd'[r - 1] if n == 0 else K[r][n - 1] for r, n in (map(int, x.split('.')) for x in w.split())))
