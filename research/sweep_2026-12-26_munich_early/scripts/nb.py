import sys
from mdz import man
for n in sys.argv[1:]:
    t,L=man(f'bsb{int(n):08d}'); print(n,len(L),(t or '')[:150] if isinstance(t,str) else t,flush=True)
