"""Clé étendue APRES la mesure : ajoute les valeurs tirées des pièces tenues à l'écart. Non mesurée."""
import json,re,collections
ADD={
'337/339':"3173=connaitre 3200=. 2726=avant 2490=hier 3763=f 1673=bourg 1094=apres 2141=combat 2663=huit 1221=fach",
'338/340':"1465=moment 2575=sort 2967=but 2070=. 1709=trompe 1462=compte 2232=encore 2479=sur 1929=reunion 2663=huit 1245=quoique 3581=celle 3788=ci 2741=avance 1354=pousse 1579=rien 2873=gagner",
'334d/336':"3708=recommande 2345=viv 2312=ment 3253=continu 1464=funeste 1722=et 1106=ses 1099=allie 1600=s 2347=opinion 3500=publique 2521=avi 2022=il_faut 2111=detail 1175=munich",
'317/320-321':"1949=z 1296=su 3224=it 1730=. 1839=k 1766=heim 3090=etait 3342=s 2904=il_est 3754=autori 2467=sollicit 1467=roi 1080=a_ce_sujet 1171=af 1251=firmat 2192=f 2452=ba 2569=ois 3523=s_ 1392=demarche 2510=le_grand_duc 1884=reponse 1584=aussitot_que 2334=j_ai 3267=je 3034=porte 1031=ai 1361=a_la 1357=connaissance 3577=j_ 3285=oblige 1265=temps 3173=connaitre 1368=resolution 2741=avance 2668=cote 1189=wal 2212=dur",
'324/325':"1470=. 2481=deliberation 1922=conseil 1732=eu 2920=resultat 3597=offensi 2857=ve 2948=satisfaire 3056=autant_que 1161=aux 2309=voeux 1099=allie 1474=de_l_ 1470=. 2111=detail 1653=e 3261=impossible 2847=suite 1698=renfor 2312=ment 3309=nombreux 2141=combat 2924=croit 3279=position 1296=su 3151=b 2825=i 1731=aucun 1128=changement 1501=notable",
'360':"1094=apres 3768=perte 2033=derniere 1821=bataille 2233=il_est_question 2629=de_rappeler 1049=sud 1499=traiter 2838=mediation 1474=de_l_",
'303-304':"1976=lo 2809=recu 3181=aujourd_hui 1467=roi 2146=lui 1552=donner 1357=connaissance 1620=. 3457=expos 1945=mo 1121=af 1551=croit 1917=trouve 1730=. 1952=consider 1033=ant 3769=urgence 2235=finir 1248=tre 2857=ve 3074=remarque 2448=expedi 2641=courrier 3591=confi 3217=rapport 2305=viv 1712=non 3251=ecrit 1071=actuel",
'341 (glose)':"3450=. 2377=peut-etre 1175=munich",
'recoupement 1863-64 x 312 x 341':"1355=ion 3623=d_une"}
EXCL={'2450':'voi- (304 voix) / verra (346)','2754':'ennemi (304) / belligerantes (346)','2416':'on (348) / Italie (360)','3286 bis':''}
if __name__=='__main__':
    J=json.load(open('table1866.json'));T=J['T'];n=lambda s:re.sub('[^a-z.]','',s.lower())
    occ=collections.defaultdict(list)
    for p,t in ADD.items():
        for q in t.split():g,v=q.split('=');occ[g].append((v.replace('_',' ').strip(),p))
    conf={}
    for g,o in occ.items():
        for v,p in o:
            if g in T:
                a,b=n(T[g]['v']),n(v)
                if a in b or b in a or a[:5]==b[:5]:
                    T[g]['src'].append(p);T[g]['grade']='S'
                    if len(a)>len(b):T[g]['v']=v
                else:conf[g]=(T[g],v,p)
            else:T[g]={'v':v,'grade':'P','src':[p]}
    for g in EXCL:T.pop(g,None)
    for g in('1917',):T[g]={'v':'trouve','grade':'S','src':['303','313']}
    json.dump({'statut':'clé étendue après la mesure, NON mesurée','T':dict(sorted(T.items())),'exclues':EXCL},open('table-finale.json','w'),ensure_ascii=False,indent=0)
    print(len(T),'S',sum(t['grade']=='S' for t in T.values()));print(conf)
