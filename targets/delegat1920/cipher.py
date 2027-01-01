"""Subtract on whole numbers, with borrowing. 444 is a choice of origin."""
# U247: groups filled out with 3s after enciphering; the offset is not taken off (George Lasry, ww1ciphers m/15047).
# 0845330 (Tarruck Wheeler, issue #5844): 0845 less the first two figures of the offset (04) = 0841, then fill with one figure too many.
FILL={'743333':['74','|','|'],'553333':['55','|','|'],'0845330':['08','41','|']}
def run(n,gs,role,offset=None):
    if offset is None:offset={'10643':444,'U247':444,'U222':666,'U136':111}[n]
    out=[]
    for g in gs:
        if g.startswith('['):out.append('|')
        elif g in FILL:out.extend(FILL[g])
        else:
            v=f'{(int(g)-offset)%1000000:06}' if len(g)==6 and g.isdigit() else '??????'
            out.extend(v[i:i+2] for i in (0,2,4))
    return out

def edition(n,a):
    return run(n,a.get('train',[])+a.get('reserve',[]),'joined')
