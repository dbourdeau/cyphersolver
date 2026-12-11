import sys; sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0,".")
# Greek numeral reading of each class (main hypothesis); None = non-numeral/unknown
V = {'R':70,'T':9,'S6':4,'K':6,'Z':7,'H':8,'X':600,'C':400,'LT':200,'V':50,'P':80,'A':30,'M':100,'KK':20,
     'I':10,'SL':1,'E8':2,'B':2,'D':'1/2','W':'W','XB':'?','Q':'?','*':'?'}
from run1g import G
def tier(v):
    if not isinstance(v,int): return None
    return 0 if v<10 else 1 if v<100 else 2
for g,p in G:
    seq=[V.get(s,'?') for s in g]
    # split into descending numbers greedily
    nums=[];cur=[]
    for v in seq:
        t=tier(v)
        if t is None: 
            if cur: nums.append(cur); cur=[]
            nums.append([v]); continue
        if cur and tier(cur[-1]) is not None and tier(cur[-1])>t: cur.append(v)
        else:
            if cur: nums.append(cur)
            cur=[v]
    if cur: nums.append(cur)
    print(' '.join(g).ljust(22), '->', ' + '.join(''.join(str(x) if not isinstance(x,int) else str(x) for x in n) if len(n)==1 else str(sum(n)) for n in nums))
