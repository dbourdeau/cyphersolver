import measure_plain as mp
from settle import toks
al='abcdefghiklmnopqrstuwxyz'
def dec(c,o):
    c=int(c)
    if 60<=c<=83: return al[(c-60+o)%24]
    if 84<=c<=107: return al[(107-c+o)%24]
    if 108<=c<=131: return al[(c-108+o)%24]
seq=[c if a else 'X' for v in ('v33L','v33R') for _,a,c in toks(v)]
r=[]
for o in range(24):
    k={str(c):dec(c,o) for c in range(60,132)};r.append((mp.score(seq,k)[0],o,''.join(k.get(c,'_') for c in seq)))
for x in sorted(r,reverse=True)[:4]: print('%.3f offset %d %s'%x)
