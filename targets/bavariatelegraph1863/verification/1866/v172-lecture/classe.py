"""Rendus des lecteurs sur R (TEXTE 2), 'position=mot entier' ; toute position absente = '_' (non lue). Aucun trou n'a reçu de texte ; aucune valeur connue n'a été corrigée."""
import json
from prep_g import g,F,M
w=lambda s:{int(x.split('=')[0]):x.split('=')[1].replace('_',' ') for x in s.split()}
OPUS=w("2=que 7=conditions 8=de 14=de 15=notre 18=sur 19=la 26=des 27=puissances 31=ces 33=reconnaitre 34=reconnaitre 36=l_impossible 37=l_impossible 38=de 41=a_la 42=baviere 43=et 44=que 46=sur 47=leurs 49=que 50=le 51=prince 62=l_autriche 63=a 65=a 66=paris 67=et 68=a 70=des 71=demarches 75=a 77=un")
SONNET=w("2=que 6=a_la 7=conditions 8=de 14=de 15=notre 18=sur 19=la 20=declare 26=des 27=puissances 31=ces 32=quelle 33=reconnaitre 34=reconnaitre 37=impossible 38=de 41=a_la 42=baviere 43=et 44=que 46=sur 47=leurs 49=que 50=le 51=prince 54=au 62=l_autriche 63=a 65=a 66=paris 67=et 68=a 69=autant_que 70=des 75=a 77=un 79=declare")
C=[]
for i,x in enumerate(g,1):
    if x not in F or OPUS.get(i,1)!=SONNET.get(i,2):C.append('O')
    elif x in M and M[x]['grade']=='S':C.append('S')
    else:C.append('P')
s=''.join(C);print(s);print({k:s.count(k) for k in 'SPO'},len(s),'trous',sum(x not in F for x in g))
print('fraction S+P %.3f'%((79-s.count('O'))/79),'plus longue suite sans O',max(map(len,s.split('O'))))
print(' '.join(F[x]['v']+('' if c=='S' else '?') if c!='O' else '…' for x,c in zip(g,s)))
