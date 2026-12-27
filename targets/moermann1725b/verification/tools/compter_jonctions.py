# nombre de jonctions sur S, page a page, SANS score
import sys; sys.path.insert(0,'outils'); cl,pages=sys.argv[1],sys.argv[2:]; sys.argv=['x','corpus/corpus-de-pg55171.txt',cl]
import mesure137 as M, lire as L, glob
A,B=[{k:v for f in sorted(glob.glob(f'copies/*-{z}.txt')) for k,v in L.lire(f).items()} for z in 'ab']; t=0
for p in pages:
    s=['#' if x=='#' or y=='#' else L.commun(x,y) for x,y in L.aligner(A.get(p,[]),B.get(p,[]))]; n=len(M.paires([s])); t+=n; print(p,n,t,end=' ; ')
print()
