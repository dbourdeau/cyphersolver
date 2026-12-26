"""Second count of PROTOCOL.md: code words whose value is given by the other dispatch under its rule are added to the certain words. Also: count without the closing groups A' ... q'."""
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from count import *
from lib import rows
TWIN={'po':'liga','dum^':'soldados','78':'cargo','gel':'parte','gel^':'partes','53':'Argel','24^=':'cossarios','23=':'cosa'}
C=[];
A=[w for p in ('15-2','15-3') for w in words(H/f'reading/A/{p}.txt')]; B=[w for p in ('15-2','15-3') for w in words(H/f'reading/B/{p}.txt')]; C,_=cons(A,B)
S=sum(x[0]=='S' for x in C); n=len(C); T_=[t for f in ('D02','D03') for _,ts in rows(H/f'copies/final/{f}.txt') for t in ts if t]
k={t:T_.count(t) for t in TWIN}; a=sum(k.values())

o=[f'consensus: certain {S} of {n} ({T(S,n)}); this count decides the label',
   f'with the twin: + {a} code words ({", ".join(f"{t} = {TWIN[t]} x{k[t]}" for t in k)}) = {S+a} of {n} ({T(S+a,n)})',
   f'descriptive: the closing groups from A\' m@ to q (9 signs on image 2, 21 on image 3) are counted above as 30 unread words; without them {S} of {n-30} ({T(S,n-30)}), with the twin {S+a} of {n-30} ({T(S+a,n-30)})']
q=H/'COUNT-WITH-TWIN.txt'; assert not q.exists(); q.write_text('\n'.join(o)+'\n',encoding='utf-8'); print('\n'.join(o))
