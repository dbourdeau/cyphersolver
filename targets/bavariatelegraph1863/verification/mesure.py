import json,random,unicodedata,re
T=json.load(open('transcriptions.json'));K=json.load(open('table.json'));tab={**K['S'],**K['P']}
n=lambda s:re.sub('[^a-z]','',s.lower())
def place(vals,clear):
    # max number of values placed as non-overlapping substrings in order; best[p]=min end for k placed
    INF=10**9;best=[0]
    for v in vals:
        new=best+[INF]
        for k,e in enumerate(best):
            if e<INF:
                i=clear.find(v,e)
                if i>=0:new[k+1]=min(new[k+1],i+len(v))
        best=new
    return max(k for k,e in enumerate(best) if e<INF)
def score(g,t,clear):
    v=[n(t[x]) for x in g if x in t];return place(v,clear),len(v)
def wit(g,clear,N=200):
    r=random.Random(1705);ks=sorted(tab);out=[]
    for _ in range(N):
        vs=[tab[k] for k in ks];r.shuffle(vs);a,b=score(g,dict(zip(ks,vs)),clear);out.append(a/b)
    return out
if __name__=='__main__':
    p=T['1704_v404'];g=p['g'].split();c=n(p['clair']);a,b=score(g,tab,c);w=wit(g,c)
    print('table',len(K['S']),'S',len(K['P']),'P')
    print('(a) v404 groupes',len(g),'couverts',b,'places',a,'score %.3f'%(a/b),'temoins max %.3f moy %.3f'%(max(w),sum(w)/200))
    print(' '.join(tab.get(x,'<'+x+'>') for x in g))
    for k in('1705_v546','1704_v172'):
        g=T[k]['g'].split();print(k,len(g),'couverts',sum(x in tab for x in g),'S',sum(x in K['S'] for x in g));print(' '.join(tab.get(x,'<'+x+'>') for x in g))
