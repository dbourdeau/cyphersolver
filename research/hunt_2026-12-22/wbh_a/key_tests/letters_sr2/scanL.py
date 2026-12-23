"""Score one consensus text with one held order over a range of cell counts L (run2 drift fit). scanL.py rec order-name L0 L1"""
import sys,json,numpy as np
SR='C:/Users/dbour/cypher-hunt500b/research/hunt_2026-12-22/wbh_b/order_test/second_reader'
sys.path.insert(0,SR); sys.path.insert(0,SR+'/..')
import run2 as R
T=json.load(open(__file__.replace('scanL.py','test_texts.json')))
rec,name,L0,L1=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
O=R.harvest(); o=[o for o,n in O.items() if n==name][0]
t=T[rec]['text']; s=np.array([ord(z)-97 if 'a'<=z<='z' else 26 for z in t])
best=None
for L in range(L0,L1+1):
    b=max((R.sc(s,L,np.array(o),R.M,8000,j) for j in range(3)),key=lambda x:x[0])
    print(L,'%.1f'%b[0],'drift',' '.join(map(str,b[1])),flush=True)
    if best is None or b[0]>best[0]: best=(b[0],L,b[1])
print('BEST L',best[1],'%.1f'%best[0]); print(R.plain(s,best[1],np.array(o),best[2]).replace(' ','\n'))
