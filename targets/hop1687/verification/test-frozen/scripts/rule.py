ORD={0:'BADC',1:'ADCB',2:'DCBA',3:'CBAD'}
G=dict(A='aeinrw',D='dhmquz',C='cglpty',B='bfkosx')
PLUS={0:'',1:'D',2:'DC',3:'DCB'}
SET={17:(0,0),7:(0,1),15:(0,3),23:(0,5),6:(1,0),14:(1,2),10:(1,3),22:(1,4),18:(1,5),5:(2,1),11:(2,2),13:(2,3),19:(2,4),21:(2,5),4:(3,0),8:(3,1),12:(3,2),16:(3,3),20:(3,4),24:(3,5)}
def run0(r,c):
    t={}
    for b,g in enumerate(ORD[r]):
        s=c+(g in PLUS[r])
        for p,l in enumerate(G[g]): t[25+6*b+(p+s)%6]=l
    return t
