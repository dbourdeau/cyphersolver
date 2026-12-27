# corrections de bornes a la main (lettres du clair inchangees), puis grades A/B/C et table mesuree
import collections,re,sys
COR='''
PS07|927=la 557'=seule -= 308'=puissan 250=ce
PS07|983'= 312'=que 170=labaviere
PS07|416= 85'=il
PS07|22= 36'=les
PS07|128=connaitre 983'= 312'=que
PS07|278=able -=s 227=tanta
PS07|475=francais -=e
PS07|724=entre 977'=tien 417=d 509=e 929=lar 119'=me 645=e
PS07|929=lar 809=me 509=e 556'=seraient
PS07|553= 662=et 789=l 846=impossibil
PS07|777'=sub 1=venir
PS07|725=envoye -=r
PS07|652=ement 829= 859=la
PS07|804=ma 366=assur -=e
PS07|419=de 624=de 749=lafrance 71'=
PS07|119=chose 130'=na 296'=point 461=eu 958'=son 717'=effet 240'= 645'= 672= 767=j
PS07|560'=simple -=s 165'= 146=avantage -=s 491=dela
PS07|137'=non 646'=t 666=eu 697= 295= 555= 92=de
PS07|17'=usils 377'=prussien -=s
PS07|386=can 486'=ons
PS07|70'= 789=l 367=att 587=ent -=e 547=general -=e 525=est 249'=quon
N64|295'=plusieurs 95=autres 345'=offi 842=ciers
N64|507=ant 944=dumarechal
N64|388=ur 683=g 245= 236= 859=la
N64|110'=lon 996'=va
N64|725=envoye -=r
N64|306= 370=le
N64|7'=hor 240=bi
N67|64= 580= 624=de 1=venir 848=inquiet 153=ante
N67|646= 450'=que
N67|182=celle 488=de 57'=monsieur 202'=o 646'=t 585'=to
N67|137'=non 203'=obst 776'=an
N67|711'=suiv 645=e 791=lacour
N67|239'=puis 527'=ra 284'=p
N70|772=je 809= 580= 872=m
N70|222'=persua 419=de 450=que 480=des
N70|848=inquiet 733'=u
N70|77= 36'=les
N70|13'=iem 858= 580= 878=e
N70|439=due 30'= 862=le
N70|236= 580= 246=c 453'=qui
N70|494'=paris 80'=
N70|489'=tou 457'=r 63'=ne 492=demain 988'=
N70|113'= 862=le
N70|676'=verbales 591= 763'=seraient
N70|581= 537'=reste
N71|856= 731=et
N71|299= 580= 295'=plusieurs
N71|662'=tu 659=es
N71|375= 105'=les
N71|546=gar 591=des 94'=italien 893=nes 773=sont
N71|744=ven 714'=t 1=venir 81'=ici 245= 31=l
N71|46'= 580= 36'=les
N71|643'=sur 850=l 57'= 580= 767=i
N71|547=general 546= 580= 556=de
N71|752=ga 733'=u 255=che 667'=sous
N71|556=de 277=a 717=st 527'=ra 803'=u 240=bi
N71|547=general 447= 915= 298'= 58=
N71|988'= 65'=neu 605=f
N71|744'=ven 646'=t
N71|26=vous 784=t 746'=vers 620'=lasaxe
N71|536'=reserv 577=e 113'= 862=le
N71|642= 580= 624=de 35'=lempereur
N71|289'=pel 862=le
N71|984'=tri 758=gue 870=luio
N71|809=me 741=
N71|558=defen 439=due 672= 34'=le
N71|472'=royaume 375=
N71|948=m 532= 726=er 326=mesremercie
N71|354=ai 888=n 862=le
N73|848=inquiet 803'=u
N73|66=lebarondemontgelas 277=a 650'=temoign
N73|735'=unecon
N75|579=ee 556=de 35'=lempereur 995'= 960=
N75|69'=nouveau -=x
N75|725=envoye -=r
'''
# segments ou la borne reste arbitraire : valeurs grade C (hors table)
C={'PS07':"308' 557' 227 216 485 929 17 622 809' 539' 17' 682 717' 240' 645' 672 697 295 555 92 407 839 600' 621 491 165' 346",
'N64':"101 117 649 4 176 792 734 842 7' 245 236",'N67':"138' 105' 228 605 801 679 647 791 590 646' 202' 591",
'N70':"18 257 919 22' 457' 639 597' 724' 676' 591 763' 581 743 99' 859' 239 388' 875 763 776 994' 792 17 951 480 450",
'N71':"546 591 533' 576' 870 420' 532 326 717 475 773 228 556 457 639 580 577",'N73':"9' 735' 384",'N75':"784 -"}
C={p:set(s.split()) for p,s in C.items()}
def red(s): return s.replace('_','').replace('j','i').replace('v','u')
R=collections.OrderedDict()
for l in open('travail/f1_max.tsv'):
    p,i,c,v,q=l.rstrip('\n').split('\t'); R.setdefault(p,[]).append([c,v.replace('_','')])
bad=0
for l in COR.strip().split('\n'):
    p,s=l.split('|'); t=[x.split('=',1) for x in s.split()]; n=len(t); r=R[p]
    hits=[k for k in range(len(r)-n+1) if [x[0] for x in r[k:k+n]]==[x[0] for x in t]]
    ok=[k for k in hits if red(''.join(x[1] for x in r[k:k+n]))==red(''.join(x[1] for x in t))]
    if not ok: bad+=1; print('NON',p,s,[' '.join('='.join(x) for x in r[max(0,k-1):k+n+1]) for k in hits]); continue
    for k in ok: r[k:k+n]=[x[:] for x in t]
print('non applique',bad)
use=collections.defaultdict(list)
with open('travail/align_final.tsv','w') as f:
    for p,r in R.items():
        ann={i-1 for i,x in enumerate(r) if x[0]=='580'}
        for i,(c,v) in enumerate(r):
            f.write(f'{p}\t{i+1}\t{c}\t{v}\n')
            if c in('-','580') or i in ann: continue
            use[c].append((p,i,v))
T={}; conf=[]
for c,u in use.items():
    cnt=collections.Counter(red(v) for p,i,v in u if v and c not in C[p])
    if not cnt: continue
    best=cnt.most_common(); tot=sum(1 for p,i,v in u if v)
    if best[0][1]>=2:
        g='A'; vals=[v for v,n in best if n>=2]
        # variantes flechies d'une meme entree
        vals+= [v for v,n in best if n==1 and any(v.startswith(w) or v.endswith(w) or w.startswith(v) for w in vals[:1])]
    elif len(best)==1 and len([1 for p,i,v in u if v])==1: g='B'; vals=[best[0][0]]
    elif all(a.startswith(b) or b.startswith(a) or a.endswith(b) or b.endswith(a) for a,_ in best for b,_ in best) and tot==len([1 for p,i,v in u if v and c not in C[p]]): g='B'; vals=[v for v,_ in best]
    else: conf.append((c,[(p,v) for p,i,v in u])); continue
    T[c]=(vals,g,len(u))
    if len(best)>1: conf.append((c,'garde',vals,[(p,v) for p,i,v in u]))
for x in conf: print(x)
# decisions a la main, avant gel : 388 (ur) = trait omis dans Augsbourg, l'entree est 388'
T['388']=(['ation'],'A',5); T["388'"]=(['ur'],'B',1)
key=lambda c:(int(c.rstrip("'")),c)
with open('travail/table_mesuree.tsv','w') as f:
    f.write('nombre\tvaleurs\tgrade\toccurrences\n')
    for c in sorted(T,key=key): f.write(f"{c}\t{'|'.join(T[c][0])}\t{T[c][1]}\t{T[c][2]}\n")
print(len(T),collections.Counter(x[1] for x in T.values()))
