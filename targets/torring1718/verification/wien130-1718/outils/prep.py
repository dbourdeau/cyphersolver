# usage : prep.py chiffre.txt > net.txt ; ote les passages barres et les commentaires, X = 8 (AMENDEMENT-1)
import sys,re
for l in open(sys.argv[1],encoding='utf-8'):
    l=l.split('#')[0].rstrip()
    if ':' not in l: continue
    r,t=l.split(':',1); t=re.sub(r'\[barr[^\]]*\]',' ',t); o=[]
    for x in re.split(r'(\{[^}]*\})',t):
        o.append(x if x[:1]=='{' else re.sub(r'[\[\].,;:]',' ',x).replace('X','8'))
    print(r+': '+' '.join(''.join(o).split()))
