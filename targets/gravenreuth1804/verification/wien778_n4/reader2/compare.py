# apres gel : assemble l'entree de mesure (clair gele de la lecture 1) et compare groupe a groupe
import sys
a=[l.split()[1:] for l in open('../n4/chiffres.txt') if l[0]=='L']
b=[l.split() for l in open('chiffres.txt')]
P=[l.rstrip('\n') for l in open('../n4/clair.txt')]
assert len(a)==len(b)==len(P)==12
open('n04_lecteur2.txt','w').write(''.join(f'P {p}\nC {" ".join(c)}\n' for p,c in zip(P,b)))
n=same=strict=0;out=[]
for i,(x,y) in enumerate(zip(a,b),1):
    assert len(x)==len(y),i
    for j,(g,h) in enumerate(zip(x,y),1):
        n+=1;s=g==h.rstrip('?');same+=s;strict+=g==h
        if not s:out.append(f'L{i} groupe {j}: lecture 1 {g} / lecteur 2 {h}')
print(f'groupes {n} ; memes chiffres {same} ({same/n:.1%}) ; identiques marques de doute comprises {strict}')
print('Desaccords, non arbitres :');print('\n'.join(out))
print('Marques douteux par le lecteur 2 seul, memes chiffres :',' '.join(h for x,y in zip(a,b) for g,h in zip(x,y) if h[-1]=='?' and g==h[:-1]))
