from vlib import *
ks=[w for w in OCC if len(OCC[w])>=3];ks.sort(key=lambda w:-len(OCC[w]))
for w in ks:
    s=score(w,NEW);h=NEW.get(w,'');k=IX.get(h);cont=h not in FUN
    s2=s.masked_fill(~CONT,-1e9) if cont else s
    o=s2.argsort(descending=True)[:9]
    print('%-6s %2d %-14s rank %-5s'%(w,len(OCC[w]),h,(int((s2>s2[k]).sum())+1) if k is not None else '-'),' '.join('%s:%.1f'%(CAND[i],s2[i]-s2[o[0]]) for i in o))
