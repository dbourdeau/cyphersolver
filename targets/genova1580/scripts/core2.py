from core import *
import re
def rows2(f):
    o=[]
    for a,ts in rows(f):
        r=[]
        for t in ts:
            if '²' in t: continue
            if r and r[-1]=='3' and re.match(r'6(?!\d)',t): r[-1]='3'+t; continue
            r.append(t)
        o.append((a,r))
    return o
