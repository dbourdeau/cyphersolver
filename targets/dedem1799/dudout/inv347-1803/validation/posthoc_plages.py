import sys
exec(open(sys.argv[1]).read().split("T = table(sys.argv[1])")[0])
T=table(sys.argv[2]); G=groups(sys.argv[3]); C=clair(sys.argv[4])
print(' '.join(f"{g}:{T.get(g,'?')}" for g in G))
for r in runs(T,G): print(('OK ' if lev_sub(r,C,len(r)//5) else 'NON'), r)
