"""Same search as bari_match.py for less natural reading orders: the three upper (lower) rows read down column by column, every k-th letter
(k 2 to 30) of the whole and of each row. usage: bari_skip.py corpus... ; prints the best score with 6 shuffled plates as control."""
import sys,random
src=open(sys.path[0]+'/bari_match.py',encoding='utf-8').read(); i=src.index("F={'et'"); exec(src[:i])
def odd(S):
    o={}
    for n,r in (('top',['top1','top2','top3']),('bottom',['bot1','bot2','bot3'])):
        for p in ((0,1,2),(2,1,0)):
            q=[S[r[x]] for x in p]; o[n+' down '+str(p)]=''.join(''.join(x[j] for x in q if j<len(x)) for j in range(100))
            q=[x[::-1] for x in q]; o[n+' down from the right '+str(p)]=''.join(''.join(x[j] for x in q if j<len(x)) for j in range(100))
    T=''.join(S[k] for k in S)
    for k in range(2,31): o['every %d'%k]=''.join(T[j::k] for j in range(k))
    o.update({k+', backward':v[::-1] for k,v in list(o.items())}); return o
db=prep(range(len(W))); print(len(W),'words',flush=True)
r=[]
for k,q in odd(S).items(): m,sg,ch=search(q,db); r.append((round(ch[0],1),round(m,1),k,q[sg[2]:sg[3]] if sg else '',' '.join(W[x] for x in range(sg[2]+sg[1],sg[3]+sg[1])) if sg else ''))
r.sort(reverse=True); print('orders',len(r)); [print('  ',x) for x in r[:4]]
random.seed(6)
for _ in range(6):
    z=[search(q,db) for q in odd({k:''.join(random.sample(v,len(v))) for k,v in S.items()}).values()]; print(' shuffled',round(max(x[2][0] for x in z),1),round(max(x[0] for x in z),1),flush=True)
