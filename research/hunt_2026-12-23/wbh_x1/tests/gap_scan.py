src=open('order_scan.py',encoding='utf8').read().split("print(len(O)")[0]; exec(src)
q=[o for o,nm in O.items() if '6244/readout' in nm and not nm.endswith('^-1')][0]
s=arr(T['344']);res=[]
for m in range(70,150,2):
    z=np.concatenate([np.full(m,26),s])
    for L in range(len(z)-6,len(z)+7,2):
        r=max((sc(z,L,np.array(q),M,6000,j) for j in range(2)),key=lambda x:x[0]);res.append((r[0],m,L))
res.sort(reverse=True);print(res[:6])
m,L=res[0][1:];z=np.concatenate([np.full(m,26),s])
r=max((sc(z,L,np.array(q),M,60000,j) for j in range(20)),key=lambda x:x[0]);print(r[0],plain(z,L,q,r[1]))
# front gaps for the others
for n in ('rep11mar','254','367'):
    s=arr(T[n])
    for m in range(0,260,12):
        z=np.concatenate([np.full(m,26),s]);b=[]
        for L in ([len(z),len(z)+50] if n=='rep11mar' else [len(z)]):
            for o,nm in O.items(): b.append((max(sc(z,L,np.array(o),M,2500,j)[0] for j in range(2)),L,nm[:45]))
        b.sort(reverse=True);print(n,m,[(round(x[0],1),x[1],x[2]) for x in b[:2]],flush=True)
