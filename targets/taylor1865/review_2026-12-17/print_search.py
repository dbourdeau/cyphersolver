"""Bounded prior-print search. Supply the same directory as for corpus.py plus 45/2 and 46/2."""
import hashlib
from pathlib import Path
import re
import sys
from corpus import VOLUMES

phrases = ('RESIST A RAID', 'MY TWO DIVISIONS', 'WILL REACH ME BY TELEGRAPH',
           'UNKNOWN TO EACH OTHER', 'SEND INTO NEW ORLEANS', 'SEVERAL RELIABLE PERSONS',
           'EITHER HIM OR THE TRAIN', 'CIPHER OF YESTERDAY ABOUT',
           'STILL THREATENS MOBILE', 'PREPARED FOR HIS RECEPTION', 'GARRISON FULL TEN',
           'CAVALRY IS BEING RAPIDLY', 'THIRTY THOUSAND TROOPS AND LARGE')
print(phrases)
folder = Path(sys.argv[1])
for code, sha in dict(VOLUMES, **{'014602': '5274cef7696753cd1a253fb361b7c1031dc8185b3b7cb4ec49cafb9e98a3b524',
                                    '014502': 'deedc81b82c886f8ab5d6dcfdbce73dbaaf5fe18deb21c9c433123f712010f59'}).items():
    path = folder / f'warofrebellion{code}rootrich_djvu.txt'
    if not path.exists():
        path = folder / f'or{code}.txt'
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != sha:
        raise ValueError(f'Check source for {code}')
    s = ' '.join(re.sub(r'-\s+(?=[a-z])', '', data.decode('utf-8')).upper().split())
    print(code, [s.count(p) for p in phrases])
