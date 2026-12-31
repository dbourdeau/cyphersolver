"""Write key-full.tsv (the f. 7r key, plus values that only f. 7v or the context gives) and decode.txt (every line, by the full key)."""
import csv
from key import pairs,key,lines
ev,_=pairs(); K=key(ev)
more={ # sign: value, status, glossed places that agree / all glossed places, where
 'L':('f','probable','2/2','f. 7v l. 1 furent, l. 5 renforcer; also fits unglossed 7r l. 4, 5 and 7v l. 11'),
 'T':('e','once','1/1','f. 7v l. 2 estoient'),
 'FAC':('ss','once','1/1','f. 7v l. 1 caisses'),
 '{Idcirco}':('cc','once','1/1','f. 7v l. 4 acompaignez'),
 'FGR':('nn','probable','2/3','tonneaulx, bayonne (f. 7v l. 3); one n in benegon'),
 'q':('b','open','1/2','b in bayonne (f. 7v l. 3) and in unglossed subiects (7r l. 7); i in cequi (7r l. 15)'),
 'SQD':('m','open','0/0','only in unglossed 7r l. 2, a square with a dot: may be EYE'),
 'rf':('?','open','0/0','end of 7r l. 4, flourished r; the context wants q (auquel)'),
}
with open('data/key-full.tsv','w',encoding='utf8') as f:
    f.write('sign\tvalue\tstatus\tglossed places that agree/all\tsource\n')
    rows=[(s,v[0],v[3],f'{v[1]}/{v[2]}','f. 7r glosses') for s,v in K.items() if s not in more]+[(s,)+v for s,v in more.items()]
    for r in sorted(rows,key=lambda r:(r[1],r[0])): f.write('\t'.join(r)+'\n')
k={r[0]:r[1] for r in rows}; k['{Bellum}']='LEMPEREUR'
n=u=0
with open('data/decode.txt','w',encoding='utf8') as f:
    for p in ('data/signs_gloss_7r.txt','data/signs_7v.txt'):
        for l,b in lines(p):
            sg=[s for part in b.split('|') for s in (part.split('=',1)[1] if '=' in part else part).split()]
            n+=len(sg); u+=sum(k.get(s,'?')=='?' for s in sg)
            f.write(l+' '+''.join(k.get(s,'<'+s+'>') for s in sg)+'\n')
print(n,'signs',len({s for p in ('data/signs_gloss_7r.txt','data/signs_7v.txt') for l,b in lines(p) for part in b.split('|') for s in (part.split('=',1)[1] if '=' in part else part).split()}),'kinds; without value',u)
from collections import Counter; print(Counter(r[2] for r in rows))
t='PHI 5 7 d 5 5 XI K 7 n o b TH XI o~ eta CM d K n y TRI E ‡ mm q DEL p x d 7 XI CM E mm x ‡ CM DEL gb 7 pi OSL PHI DEL ‡ b OSL eta gam E d gam 5 OSL pi'
print('Toledo f. 4r:',''.join(k.get(s,'.') for s in t.split()))
