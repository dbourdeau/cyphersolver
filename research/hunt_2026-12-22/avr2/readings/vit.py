from kuk import *
k=[7,3,8,4,2,5,0]; a=AL['nogюяь']
def vit(S,J=7.0):
    # state: (phase, last2) beam
    beam=[(0.0,'','',0)]  # score,text,marked,phase
    for x in S:
        n=[]
        for s,t,m,p in beam:
            if not 19<=x<=58: n.append((s,t,m+'·',p)); continue
            n.append((s-9,t,m+'?',p))
            for q in range(7):
                v=x-19-k[q]
                if not 0<=v<len(a): continue
                c=a[v]; l=(lp((t+c)[-3:]) if len(t)>=2 else -3)
                n.append((s+l+3-(0 if q==p else J),t+c,m+('' if q==p else f'|')+c,(q+1)%7))
        d={}
        for z in sorted(n,reverse=True):
            d.setdefault((z[1][-2:],z[3]),z)
        beam=sorted(d.values(),reverse=True)[:400]
    return beam[0]
for J in(5,7,9): 
    for nm,s in(('2/50',K),('1/51',K3)): r=vit(s,J); print(J,nm,round(r[0],1),r[2])
r=vit(X,9); print(r[2])
random.seed(3); z=K[:]; random.shuffle(z); r=vit(z,7); print('ctl',round(r[0],1),r[2])
