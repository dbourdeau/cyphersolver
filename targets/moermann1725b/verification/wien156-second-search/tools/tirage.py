import random,sys
P=sys.argv[1]; D=open(P+'/DEMI-PAGES.txt').read().split()
C="165D 185D 202G 076D 090G 196G 196D 052D 219G 249D 203D 172D 186G 110G 113G 089D 166G".split()
r=random.Random(2712); B=[h+b for h in C for b in 'ab']+r.sample([h+b for h in D if h not in C for b in 'ab'],12)
B=sorted(B); print(*B)
