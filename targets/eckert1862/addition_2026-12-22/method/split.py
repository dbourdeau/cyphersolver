"""split.py: fixes the held-back quarter BEFORE any table is built. Uses only the ledger text of mssEC 16, never the print.
Rule: a telegram counted as No. 10 by ledger.book() is held back if sha256(SEED+id) mod 4 == 0, unless its print was already seen."""
import sys,hashlib,json,collections
sys.path.insert(0,'output/cipher_no10_2026-12-22')
from ledger import *
SEED='no10-2026-12-22'
# print read by me in the earlier job (mcclellan_c10_1862_2026-12-22): always in the build set
SEEN_PAGES={'Page 47','Page 48','Page 106','Page 113','Page 130','Page 131','Page 136','Page 262','Page 304','Page 327'}
T=[t for t in telegrams('mssEC16') if book(t['text'])=='10']
rows=[]
for t in T:
    h=int(hashlib.sha256((SEED+t['id']).encode()).hexdigest(),16)%4==0
    s='build(seen)' if set(t['pages'])&SEEN_PAGES else 'held' if h else 'build'
    rows.append((t['id'],t['pages'][0],len(norm(t['text'])),s,hashlib.sha256(' '.join(norm(t['text'])).encode()).hexdigest()[:16]))
open('output/cipher_no10_2026-12-22/split.tsv','w').write('id\tpage\twords\tset\ttext_sha\n'+'\n'.join('\t'.join(map(str,r)) for r in rows)+'\n')
print(len(rows),collections.Counter(r[3] for r in rows))
