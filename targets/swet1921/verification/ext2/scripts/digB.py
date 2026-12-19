"""Chiffres de charge utile pour le lot B (11199, 11214) : même chaîne que lib.body, avec suppression des doublons de copie (11214)."""
import sys,re
ROOT='/Users/bdudout/Documents/cypher/dechiffrements-europe/swet1921-ext2'
DEL={'11199':[], '11214':['82792','44129']}   # + deuxieme 00242 (traité par indice)
FILL={'11199':4,'11214':4}
def groups(n):
    g=" ".join(l for l in open(f'{ROOT}/data/{n}.txt') if not l.startswith('#')).split()
    out=[]; seen242=0
    for v in g:
        if v in DEL[n]: continue
        if n=='11214' and v=='00242':
            seen242+=1
            if seen242==2: continue
        out.append(v)
    return out
def body(n):
    f=groups(n)[1:]
    return [v[:2]+v[3:] if i<10 else v for i,v in enumerate(f) if i not in (len(f)-3,len(f)-2)]
def digits(n):
    d="".join(body(n)); return d[:len(d)-FILL[n]]
if __name__=='__main__':
    print(digits(sys.argv[1]))
