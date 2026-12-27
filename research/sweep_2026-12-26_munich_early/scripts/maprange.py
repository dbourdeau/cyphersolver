"""Map bsb numbers to Clm shelfmarks by reading manifests in the number blocks where BStK shows Clm scans. Log map.tsv"""
import sys,re
from mdz import man
done={l.split('\t')[0] for l in open('map.tsv',encoding='utf8')} if __import__('os').path.exists('map.tsv') else set()
for a in sys.argv[1:]:
    p,q=map(int,a.split('-'))
    for n in range(p,q+1):
        if str(n) in done: continue
        t,L=man(f'bsb{n:08d}')
        open('map.tsv','a',encoding='utf8').write(f'{n}\t{len(L)}\t{t}\n')
