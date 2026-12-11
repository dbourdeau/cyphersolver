import sys,re
sys.path.insert(0,'<workdir>/zab_reading_b3b')
import nb
for c in sys.argv[1:]:
    if c.startswith('/'):
        for x in nb.codes:
            if re.search(c[1:],nb.key[x][1]) or re.search(c[1:],nb.key[x][4]): print('  ',x,nb.key[x][1:5])
        continue
    v=nb.key.get(c); print(c, v[1:5] if v else None)
    if not v or v[2] not in 'SP': nb.show(c,3)
