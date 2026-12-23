import re
n=lambda s:re.sub('[^a-z]','',s.lower())
def place(vals,clear):
    INF=10**9;best=[0]
    for v in vals:
        new=best+[INF]
        for k,e in enumerate(best):
            if e<INF:
                i=clear.find(v,e)
                if i>=0:new[k+1]=min(new[k+1],i+len(v))
        best=new
    return max(k for k,e in enumerate(best) if e<INF)
