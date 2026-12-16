"""Subtract on whole numbers, with borrowing. 444 is a choice of origin."""
def run(n,gs,role,offset=None):
    if offset is None:offset={'10643':444,'U247':444,'U222':666,'U136':111}[n]
    out=[]
    for g in gs:
        if g.startswith('['):out.append('|')
        else:
            v=f'{(int(g)-offset)%1000000:06}' if len(g)==6 and g.isdigit() else '??????'
            out.extend(v[i:i+2] for i in (0,2,4))
    return out

def edition(n,a):
    return run(n,a.get('train',[])+a.get('reserve',[]),'joined')
