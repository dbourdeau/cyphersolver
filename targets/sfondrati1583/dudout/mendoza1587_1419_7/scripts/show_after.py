"""After the run, for the reader of the result only: the held-out portion under Cg.12, unedited; and signs without value."""
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from klib import *
from portion import held
assert (H/'MEASURE.txt').exists(); T,f=KEYS['cg12'](); S=held(rows(H/'copies/final.txt')); show(S,T,f)
print('without value:',Counter(t for _,r in S for t in r if t and not iscode(t) and dec(t,T,f) is None))
