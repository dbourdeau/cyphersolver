# Clave "Damasco" — tentative 2 : clés structurées (54 hypothèses fixes), sans escalade. Python pur. Usage : python3 -I damasco2.py run
import sys,json,random
sys.path.insert(0,'/Users/bdudout/Documents/cypher/dechiffrements-europe/clave-damasco-10815')
import damasco as d
ALPHA27='abcdefghijklmnopqrstuvwxyz'  # 27 positions : a..n, ñ(=n), o..z ; on replie ñ en n
SP27=[ord(c)-97 for c in 'abcdefghijklmnnopqrstuvwxyz']  # a b c d e f g h i j k l m n ñ o p q r s t u v w x y z
def keys():
    out=[]
    for k in range(27):
        out.append(('direct+%d'%k,[SP27[((s-10)+k)%27] for s in d.SYMS]))
        out.append(('inverse+%d'%k,[SP27[(26-(s-10)+k)%27] for s in d.SYMS]))
    return out
def best(L,segs):
    W=d.windows(segs); bs=-1e18;bn=None
    for name,k in keys():
        sc=d.total(L,W,k)/len(W)
        if sc>bs: bs,bn=sc,name
    return bs,bn
if __name__=='__main__':
    L,nq=d.build_lm(); segs,_=d.parse()
    real,name=best(L,segs); print('REEL meilleure cle structuree :',name,'score %.3f (nats/fenetre, %d fenetres)'%(real,len(d.windows(segs))),flush=True)
    wit=[]
    for w in range(200):
        r=random.Random(5000+w); allv=[v for sg in segs for v in sg]; r.shuffle(allv); Ts=[];i=0
        for sg in segs: Ts.append(allv[i:i+len(sg)]); i+=len(sg)
        wit.append(best(L,Ts)[0])
    print('TEMOINS (meilleure des 54 sur donnees melangees) : max %.3f moyenne %.3f ; >= reel : %d/200'%(max(wit),sum(wit)/200,sum(1 for x in wit if x>=real)))
    ok= real>=-3.2 and real>max(wit)+0.5
    print('RESULTAT:','SUCCES' if ok else 'ECHEC')
