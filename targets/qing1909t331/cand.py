import sys,json,math
from rad import RS,tw
from anchors import A
lm=json.load(open('../sunyatsen/lm_zh.json',encoding='utf8')); uni=lm['uni']
pts=sorted((int(k),RS[v[-1]][0]*100+RS[v[-1]][1]) for k,v in A.items() if int(k)>=700 and v[-1] in RS and v[-1] not in '啡嗎二')
def est(c):
    lo=[p for p in pts if p[0]<=c]; hi=[p for p in pts if p[0]>=c]
    a=lo[-1] if lo else pts[0]; b=hi[0] if hi else pts[-1]
    return a,b
for code in sys.argv[1:]:
    c=int(code); a,b=est(c)
    rlo=min(a[1],b[1])//100-3; rhi=max(a[1],b[1])//100+3
    cands=[(uni.get(ch,0),ch) for k,ch in tw.items() if ch in RS and rlo<=RS[ch][0]<=rhi]
    cands.sort(reverse=True)
    print(code, 'between',a,b,'radicals',rlo,'-',rhi,':',''.join(ch for f,ch in cands[:80]))
