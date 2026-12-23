"""Decode one consensus text with one held order (run2 drift fit) and print the plaintext rows. decode.py <rec> <L> <order-name-prefix> [inverse]"""
import sys,json,numpy as np
SR='C:/Users/dbour/cypher-hunt500b/research/hunt_2026-12-22/wbh_b/order_test/second_reader'
sys.path.insert(0,SR); sys.path.insert(0,SR+'/..')
import run2 as R
T=json.load(open(__file__.replace('decode.py','test_texts.json')))
rec,L,name=sys.argv[1],int(sys.argv[2]),sys.argv[3]
O=R.harvest(); cand=[(o,n) for o,n in O.items() if n.startswith(name)]
t=T[rec]['text']; s=np.array([ord(z)-97 if 'a'<=z<='z' else 26 for z in t])
for o,n in cand:
    b=max((R.sc(s,L,np.array(o),R.M,20000,j) for j in range(6)),key=lambda x:x[0])
    print(n,'score %.1f'%b[0],'drift',list(b[1]))
    p=R.plain(s,L,np.array(o),b[1]); print(p.replace(' ','\n'))
