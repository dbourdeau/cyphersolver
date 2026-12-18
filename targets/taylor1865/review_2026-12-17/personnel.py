"""13 March on p. 123 and the two-letter alternatives on p. 88."""
from lee import apply

ink = 'TSYSMEE FN ALBO URP PDEEHHE RPGFIBQKBS QZWL IMTYKDSE GLTVVQX TTE UZM HHEYQ V IILVZWYL'
reading = 'REMOVAL OF BRIG GEN BRANDON COMMANDING MISS RESERVES EXTREME OLD AGE TUCKE R RESERVES'
i = 0
matches = 0
for n,(c,p) in enumerate(zip(ink.split(),reading.split()),1):
    need = apply(p,phase=i,direction=1)
    assert len(need)==len(c)
    print(n,i,c,apply(c,phase=i),need,p,
          [(i+j,x,y) for j,(x,y) in enumerate(zip(c,need)) if x!=y])
    matches += sum(x==y for x,y in zip(need,c))
    i += len(c)
assert (matches,i)==(67,72)
print('Ink',matches,'/',i)
for mark,ct in [('C','CLBO'),('K?','KPGFIBQKBS'),('F?','IMTYKDSF'),('F?','FTE')]:
    off = {'CLBO':9,'KPGFIBQKBS':23,'IMTYKDSF':37,'FTE':52}[ct]
    print('Pencil hypothesis',mark,off,ct,apply(ct,phase=off))

print('April 11, 12th group at 44. Last column compares its second letter with 13.6.')
target = apply('GOODMAN',phase=46,direction=1)
for title in ('LA','MA','ME','MM','MO','MR','MV','MY','WE','LR','WR'):
    signs = apply(title,phase=44,direction=1)
    print(title,signs,signs[1]==target[5])
