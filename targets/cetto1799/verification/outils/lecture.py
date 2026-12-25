# n:mot = mot couvert par n groupes (1 par defaut) ; "." = groupe sans valeur (ponctuation ou nul) ; [..] = irresolu
import re,collections,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from apprendre import norm
O=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W="""
@136L
ont été 2:frappés elles 2:mêmes et à la
quelle les généraux 2:français en d' une occasion ont
su rendre justice . . cette 4:patience ne
s'est pas même 4:démentie dans les
derniers tems quoique la 2:misère soit 1:parvenue à son
2:comble dans ce pays et 2:lors que pour
presser la 3:rentrée des 2:contributions 4:arriérées
on 2:~envoya ~il_y_a quelque 2:semaines des
2:exécutions 2:militaires au [1189] de 4:Windeck
partie du pays [1967] des 3:braconniers et
des gens les plus 2:déterminés . les 2:habitants
se 2:contentèrent de prouver l' impossibilité où ils
étoient d' [1762] ces 2:contributions mais ils 2:respectèrent
les 2:exécutions et les 2:traitèrent même de façon
à leur faire [3159] que ce n' étoit pas le
[1424] de bonne volonté qui 2:empêchoit le payement .
. il n'en est pas de même du rétablissement
@136R
des fortifications de Dusseldorf . l' opinion publique est
tellement 3:prononcée contre ce rétablissement qu'on [le]regarde
comme impossible et inutile et dans lequel on ne
voit 2:qu'une 4:spéculation 4:lucrative
de ceux qui sont successivement employés à ces 2:sortes
d' 2:ouvrages . que le mécontentement des
4:ouvriers 2:commandés à ce travail
a [2525] 2:dernièrement d' une manière assez sérieuse
pour porter le général 2:français 2:commandant à
Dusseldorf à 3:braquer des 3:canons
contre cette ville . . la 3:régence
du pays s'est servie aussitôt de tout son influence
et de tout son autorité pour 3:appaiser
les mouvements et pour faire tout 2:rentrer dans
l' ordre . elle en 2:~agira très 2:assurément
de même dans toutes les occasions 2:pareilles .
mais l' 3:indignation et la 3:fureur
@137L
du 2:peuple n' 2:écoutent pas toujours la voix de
ses 2:chefs ni celle de_la raison et l'
3:humanité du gouvernement_français 2:pesera sans doute si d'
après tout_ce_qu' on a dit le rétablissement des fortifications
de Dusseldorf est assez essentiel pour 3:irriter l'
esprit des 2:habitants d' un pays qui a déjà
tant 3:souffert et leur 2:attirer le dernier
et le plus grand des 3:malheurs . .
2:malheureux qui pourroient se communiquer au pays de [2261]
dont les 2:habitants 2:[2608]s depuis des 3:siècles
avec ceux de Berg ont toujours fait cause
avec eux . . au reste on se 3:refere
au memoire du douze du mois passé
sur la situation du pays de Berg et si
le_gouvernement_français 2:[2367]oit la mesure qu'on y a proposée en
2:faisant comprendre ce pays dans la ligne de
3:démarcation ce seroit sans doute le moyen
@137R
le plus 4:efficace de sauver de sa
ruine . . si le_gouvernement_français s'y refuse il sera
[3174] nécessaire de diriger les 2:négociations de manière à
faire 3:démolir les fortifications de Dusseldorf mais encore
à faire 2:cesser la 2:[2310]e des 2:contributions
et des réquisitions dans le de Berg trop 3:épuisé
par celle des 2:années précédentes pour pouvoir 4:dorénavant
y satisfaire . .
"""
def compat(v,w):
    v=norm(v);w=re.sub('[^a-z0-9]','',norm(w))
    return v in w or w in v or v[:3] in w
if __name__=='__main__':
    K={}
    for l in list(open(O+'/cle.tsv'))[1:]:
        p=l.rstrip('\n').split('\t');K[p[0]]=(p[1],'' if p[2]=='(nul)' else p[2])
    pages=[]
    for l in open(O+'/cible_136-137_lecteur1.txt'):
        if l[0]=='@':pages.append((l.strip(),[]))
        elif l[0]!='#':pages[-1][1].extend((x[:4],'?' in x) for x in l.split())
    ws=re.split(r'^(@\w+)$',W,flags=re.M)[1:]
    T=collections.Counter();rows=[];md=[]
    for (t,g),a in zip(pages,ws[1::2]):
        n=sum(int(x.split(':')[0]) if re.match(r'\d+:',x) else 1 for x in a.split())
        assert n==len(g),(t,n,len(g))
        i=0;md.append('\n**'+t[1:]+'**\n')
        for line in a.strip().split('\n'):
            o=[]
            for x in line.split():
                m=re.match(r'(\d+):(.*)',x);k,w=(int(m[1]),m[2]) if m else(1,x)
                gs=g[i:i+k];i+=k
                if w=='.':rows.append((t[1:],gs[0][0],'','nul',K.get(gs[0][0],('','?'))[1]));o.append('/');continue
                low=w[0]=='~';w=w.lstrip('~')
                vs=[K.get(h[0]) for h in gs]
                if re.search(r'\[\d{4}\]',w):s='open'
                elif None in vs:s='restored'
                elif low or any(h[1] for h in gs) or any(v[0]!='A' or not v[1] or not compat(v[1],w) for v in vs):s='probable'
                else:s='sure'
                q=len(w.split('_'));T[s]+=q
                w=w.replace('_',' ')
                rows.append((t[1:],'+'.join(h[0] for h in gs),w,s,'+'.join('?' if v is None else v[1] or '0' for v in vs)))
                o.append({'sure':w,'probable':'*'+w+'*','restored':'{'+w+'}','open':w}[s])
            md.append(' '.join(o)+'  ')
    open(O+'/lecture.tsv','w').write('page\tgroups\tword\tstatus\tkey_values\n'+''.join('\t'.join(r)+'\n' for r in rows))
    open(O+'/lecture.md','w').write('\n'.join(md)+'\n')
    n=sum(T.values());print(dict(T),n,{s:round(c/n,3) for s,c in T.items()})
    print([ (r[1],r[2],r[4]) for r in rows if r[3]=='probable'])
