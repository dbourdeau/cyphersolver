import sys,itertools
sys.stdout.reconfigure(encoding='utf-8')
M=[31,28,31,30,31,30,31,31,30,31,30,31]; cum=[sum(M[:i]) for i in range(12)]
jan={1:3,3:11,5:19,6:8,8:16,9:5,11:13,12:2,14:10,16:18,17:7,19:15,20:4,22:12,23:1,25:9,27:17,28:6,30:14,31:3}
feb={2:11,3:19,4:8,6:16,7:5,9:13,10:2,12:10,14:18,15:7,17:15,18:4,20:12,21:1,23:9,25:17,26:6,28:14}
apr={2:11,4:19,5:8,7:16,8:5,10:13,11:2,13:10,15:18,16:7,18:15,19:4,21:12,22:1,24:9,26:17,27:6,29:14,30:3}
may={1:11,3:19,4:8,6:16,7:5,9:13,10:2,12:10,14:18,15:7,17:15,18:4,20:12,21:1,23:9,25:17,26:6,28:14,29:3,31:11}
Y={}
for g in range(1,20):
    d=sorted([k for k,x in jan.items() if x==g]+[31+k for k,x in feb.items() if x==g]+[59+k for k,x in jan.items() if x==g]+[90+k for k,x in apr.items() if x==g]+[120+k for k,x in may.items() if x==g])
    s=29
    while d[-1]+s<=365: d.append(d[-1]+s); s=59-s
    Y[g]=d
if __name__=='__main__':
    for g in Y: print(g,len(Y[g]),''.join(str((x-1)%7) for x in Y[g]))
    cyc='INCYLES'; v={c:i for i,c in enumerate(cyc)}
    R={'A0':'INYL','A':'CYEICYLSNCLE','B':'YLSICYEINY??','C':'EINYEINCLEIN','D':'CYESINYLSICY','E':'CYEICY?INYLSI','F':'EINCLEINYLSI','G':'???EIN?LSICY'}
    for n,s in R.items():
        if len(s)<9: continue
        res=[]
        for g in Y:
            L=[(x-1)%7 for x in Y[g]]
            for r in range(7):
                for off in range(-2,3):
                    hit=sum(1 for i,c in enumerate(s) if c in v and 0<=i+off<len(L) and (L[i+off]+r)%7==v[c]); res.append((hit,g,r,off))
        res.sort(reverse=True); print(n,len(s),res[:9])
