# retenir.py S1 S2 : lecture retenue. S si les deux solveurs marquent S et lisent le meme mot ; P si les deux proposent le meme mot sans que les deux soient S ; sinon U.
import sys
A,B=([l.rstrip('\n').split('\t') for l in open(f) if l.strip()] for f in sys.argv[1:3]);assert len(A)==len(B)
for a,b in zip(A,B):
    assert a[:2]==b[:2]
    if a[3]=='clair': print(*a[:4],'',sep='\t');continue
    m=a[2].strip().lower()==b[2].strip().lower() and a[2].strip()!='?'
    print(a[0],a[1],a[2] if m else '?',('S' if a[3]==b[3]=='S' else 'P') if m else 'U','' if m else f'solveur 1 : {a[2]} ({a[3]}) ; solveur 2 : {b[2]} ({b[3]})',sep='\t')
