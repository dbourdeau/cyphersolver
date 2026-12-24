src=open('order_scan.py',encoding='utf8').read().split("print(len(O)")[0]; exec(src)
def deepall(n,L,its=12000,k=4):
    s=arr(T[n]);b=[]
    for o,nm in O.items(): b.append((max(sc(s,L,np.array(o),M,its,j)[0] for j in range(k)),nm[:50]))
    b.sort(reverse=True);rng=random.Random(4);nul=[]
    for j in range(172):
        o=list(rng.choice(ks));rng.shuffle(o);nul.append(max(sc(s,L,np.array(o),M,its,j+i)[0] for i in range(k)))
    print('DEEP',n,L,[(round(x[0],1),x[1]) for x in b[:3]],'shuffled max %.1f'%max(nul),flush=True)
deepall('367',910);deepall('254',840)
q=[o for o,nm in O.items() if '6244/readout' in nm and not nm.endswith('^-1')][0]
s=arr(T['344']);best=(-9,)
for m in range(90,105):
    z=np.concatenate([np.full(m,26),s])
    r=max((sc(z,986,np.array(q),M,60000,j) for j in range(12)),key=lambda x:x[0])
    if r[0]>best[0]: best=(r[0],m,r[1])
    print(m,round(r[0],1))
z=np.concatenate([np.full(best[1],26),s])
print('344 gap',best[1],round(best[0],1)); print(plain(z,986,q,best[2]).replace(' ','\n'))
