"""Strict count of the cipher words (a word is what stands between two points): python3 -B count.py. Holes: word codes, doubtful or cut numbers, slips."""
import os,sys
V=os.path.join(os.path.dirname(os.path.abspath(__file__)),'verification'); sys.path.insert(0,V)
from decode import key,words,val
K=key(os.path.join(V,'key_frozen.tsv'))
P=[('8563/87',['8563_0087R']),('8563/121-122',['8563_0121R','8563_0122L']),('8563/270-271',['8563_0270R','8563_0271L','8563_0271R']),('8563/282-283',['8563_0282R','8563_0283L']),
('8563/295-297',['8563_0295R','8563_0296L','8563_0296R','8563_0297L']),('8563/326-328',['8563_0326R','8563_0327L','8563_0327R','8563_0328L','8563_0328R']),('8564/171',['8564_0171L']),('8564/214',['8564_0214R']),
('8564/352-355',['8564_0352R','8564_0353L','8564_0353R','8564_0354L','8564_0354R','8564_0355L'])]
SLIP={'8563/87':['eersuen'],'8563/270-271':['euacuatuathe','saegke','diffigulteyt','nhet','eurff','affismeren'],'8563/282-283':['gebrcht'],
'8563/295-297':['duysrent','moohaer','it','krachige','hml?der'],'8563/326-328':['let','stesck','ugrscheyden','colt'],'8564/352-355':['belpfften','dan','incluceren','cen','nlettemin']}
T=[0]*5
for n,pg in P:
    W=words(os.path.join(V,'transcription.txt'),K,pg); s=list(SLIP.get(n,[])); c=[len(W),0,0,0,0]
    for _,t,x,_,d in W:
        v=val(K,t,x)
        if d or x is None: c[2]+=1
        elif t=='word': c[1]+=1
        elif v in s: c[3]+=1; s.remove(v)
        else: c[4]+=1
    assert not s,(n,s)
    T=[a+b for a,b in zip(T,c)]
    print('%-14s words %4d  codes %3d  doubtful or cut %3d  slips %3d  read %4d  %.3f  without codes %.3f'%(n,*c,c[4]/c[0],c[4]/(c[0]-c[1])))
print('%-14s words %4d  codes %3d  doubtful or cut %3d  slips %3d  read %4d  %.3f  without codes %.3f'%('all',*T,T[4]/T[0],T[4]/(T[0]-T[1])))
