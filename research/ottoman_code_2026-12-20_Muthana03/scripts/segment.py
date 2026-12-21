# Re-segment every telegram into four-figure groups with a DP that tolerates dropped/extra figures.
import json,collections,math,sys
C=json.load(open('corpus2.json',encoding='utf-8'))
LET={7330:11,7334:None,7338:None,7339:None,7341:None,7347:None}
def stream(v):
    toks=v['toks'][:]
    return ''.join(toks)
def half(v):
    return v['half'][-2:] if v['half'] else None
def naive(d,off=0): return [d[i:i+4] for i in range(off,len(d)-3,4)]
def dp(d,cnt,own,pen=6.0):
    n=len(d); NEG=-1e9
    best=[NEG]*(n+1); back=[None]*(n+1); best[0]=0
    def w(g):
        if '?' in g: return 0.0
        c=max(0,cnt.get(g,0)-own.get(g,0))
        return min(3.0,math.log2(1+c))-0.6
    for i in range(n):
        if best[i]<=NEG/2: continue
        if i+4<=n:
            s=best[i]+w(d[i:i+4])
            if s>best[i+4]: best[i+4]=s; back[i+4]=(i,'g')
        # skip one figure (extra figure in the transcript)
        s=best[i]-pen
        if s>best[i+1]: best[i+1]=s; back[i+1]=(i,'x')
        # three-figure group (a figure dropped)
        if i+3<=n:
            s=best[i]-pen
            if s>best[i+3]: best[i+3]=s; back[i+3]=(i,'m')
    # allow up to 3 trailing figures free
    e=max(range(max(0,n-3),n+1),key=lambda j:best[j])
    out=[];j=e
    tail=d[e:]
    while j>0:
        i,k=back[j]
        out.append((d[i:j],k)); j=i
    out.reverse()
    return out,tail,best[e]
def run():
    seg={}
    # initial: naive offset 0
    for k,v in C.items(): seg[k]=[(g,'g') for g in naive(stream(v))]
    for it in range(4):
        cnt={h:collections.Counter() for h in ('H1','H2')}
        tcount={h:collections.Counter() for h in ('H1','H2')}
        for k,v in C.items():
            h=half(v)
            if h is None: continue
            gs=[g for g,t in seg[k] if t=='g']
            for g in set(gs): tcount[h][g]+=1
        new={}
        for k,v in C.items():
            d=stream(v); own=collections.Counter(set(g for g,t in seg[k] if t=='g'))
            res={}
            for h in ('H1','H2'):
                o=own if half(v)==h or half(v) is None else {}
                res[h]=dp(d,tcount[h],o)
            h=half(v) or max(res,key=lambda x:res[x][2])
            new[k]=res[h]+(h,res['H1'][2],res['H2'][2])
        seg={k:new[k][0] for k in new}
    return new
if __name__=='__main__':
    new=run()
    out={}
    for k,v in sorted(C.items(),key=lambda kv:(str(kv[1]['date']),kv[0])):
        s,tail,sc,h,s1,s2=new[k]
        slips=[(i,g,t) for i,(g,t) in enumerate(s) if t!='g']
        out[k]=dict(id=int(k),date=v['date'],half=v['half'],h=h,ser=v['ser'],groups=[g if t=='g' else ('<'+g+'>') for g,t in s],tail=tail,
                    score=round(sc,1),sH1=round(s1,1),sH2=round(s2,1),n=len(s),sig=' '.join(v['words']),fromto=v['fromto'])
        print(k,v['date'],h,len(s),'score %.0f (H1 %.0f, H2 %.0f)'%(sc,s1,s2),'per-group %.2f'%(sc/max(1,len(s))),'slips',slips[:6],'tail',tail)
    json.dump(out,open('clean.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
