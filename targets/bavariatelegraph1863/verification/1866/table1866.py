"""Valeurs tirées des pièces de 1866 autorisées par PREREG-2 (jamais 303-304, 320-321, 325, 336, 339, 340, 360, 373). Format : pièce -> 'groupe=valeur ...' ('_' = espace)."""
SRC={
'312':"1911=d 1942=attaquer 3565=les 3483=prussiens 1202=mais 3096=le 1852=corps 1061=au 3016=lieu 1636=de 2362=tenir 2605=la 3189=route 1782=s_est 1614=retire 1311=a 2708=sans 2435=avoir 2372=ete 2711=battu 2535=un 1904=parti 2518=notre 1947=infanterie 3716=n_a 1304=pas 1602=fait 1875=tout 2879=son 3332=devoir 1059=une 1232=armes 3732=et 1117=arrangement 1635=avec 1486=la_prusse 1607=necessite",
'313':"1468=pour 1656=nous 3435=des 3017=ministre 2535=un 2263=grand 3243=embarras 2682=dans 1928=l 1410=absence 1636=de 3498=ils 1679=peu 1788=que 2605=la 1559=situation 1354=pourra 1597=vers 1059=une",
'314':"2840=ici 1782=s_est 3658=prononce 3792=contre 1875=tout 3620=negoci 1991=directe 1635=avec 1486=la_prusse 1688=qui 1656=nous 2282=est 3351=effectivement 2808=par 1928=l 1023=article 2445=six 3364=de_la 1332=convention 2468=militaire 3732=et",
'326':"1951=comte 3427=go 2837=l 1949=z 1411=a 1710=accept 1311=a 1542=paris 2067=les 1205=propositions 2926=francaises 2098=telegraphie 2808=par 3096=le 1436=quinze 3733=elle 1636=de 1414=point 1323=depart 1311=a 2605=la 3620=negoci 1202=mais 1365=on 1757=craint 3484=que 1486=la_prusse 2176=aussi 3302=en 1904=parti 1624=du 1073=moins 2095=ses 1042=anciennes 3376=pretentions 2682=dans 2431=cour 3364=de_la 2116=comme 2558=plenipotentiaire 2845=autrichien",
'331':"3557=on 1195=annonce 1636=de 1542=paris 3484=que 2067=les 3483=prussiens 2879=son 2563=dispose 1311=a 3620=negoci 1792=ce 1688=qui 1602=fait 1286=presumer 1300=abandon 1606=leurs 3376=pretentions 3565=les 2267=plus 2886=exagerees",
'332':"1951=comte 1230=me 2902=en 1622=s 3062=d 2749=or 3763=f 2935=ma 2580=reitere 2879=son 3134=desir 1636=de 2867=vous 2897=voir 2040=ici 3314=meme 2726=avant 2829=l 1507=ouverture 3435=des 3620=negoci 3732=et 2708=sans 1095=prejudice 3663=operations 2868=militaire 3565=les 3376=pretentions 3483=prussiens 1287=qui 2437=n 2418=ont 1409=pas 2372=ete 2731=communi 2808=par 2365=ecrit 1202=mais 2206=seulement 1076=verbalement 1928=l 2281=entremise 3135=la_france 2836=indemnite 3001=complete 1336=frais 1616=guerre 3692=cession 3364=de_la 1129=silesie 2845=autrichien 1041=an 1239=ne 1605=xi 3557=on 1427=saxe 1624=du 3474=hanovre",
'333':"1587=ou 3286=pre 3404=jusqua 2047=me 3045=in 1445=be 1239=ne 1636=de 2619=t 3087=i 2220=ven 2507=u 2040=ici 1624=du 1396=quartier_general 3483=prussien 3716=n_a 1579=rien 1363=apporte 1202=mais 3134=desir 3156=reconnaitre 1678=la 1559=situation 3115=politique",
'334':"3135=la_france 1411=a 1602=fait 2731=communi 1061=au 3175=gouvernement 2845=autrichien 3435=des 1295=propositions 1842=elle 2418=ont 2372=ete 2695=soumises 1261=a_l 1433=emper 1900=eur",
'335':"1414=point 3019=princip 1660=aux 2725=integrite 1636=de 2045=l_autriche 1073=moins 2579=venise 2836=indemnite 1904=parti 1468=pour 2067=les 1336=frais 1616=guerre 3483=prussiens 3491=confederation 1624=du 1108=nord 1092=allemagne 2123=dependant 1486=la_prusse 2049=separe 2708=sans 3435=des 2291=etat 1345=midi 3376=pretentions 2799=vont 3543=bien 2267=plus 3778=loin 1792=ce 1287=qui 1998=ren 2696=sa 2870=prompte 1710=accept 1679=peu 1529=probable",
'341':"3565=les 1654=force 3483=prussiens 2576=vienne 3732=et 1949=z 1261=a_l 1016=armistice 1186=possible 1453=demande 1949=z 1086=qu_on 1656=nous 2731=communi 3291=conditions",
'342':"1636=de 2113=partir 1468=pour 2576=vienne 1453=demande 1949=z 1788=que 2045=l_autriche 1453=demande 1486=la_prusse 1851=cesse 1582=hostilites 3792=contre 1338=nos 3239=troupes 3557=on 2552=dit 3380=demain 3565=les 3483=prussiens 1795=entre 2418=ont 1635=avec 2263=grand 1654=force 2808=par 2667=co 1673=bourg 2902=en 1943=baviere 2492=cela 1646=doit 1972=etre 1119=arrete 2282=est 1622=s 3102=chaque 3696=gout 2696=sa 1434=n 1935=g 1688=qui 2639=ulera 2222=encore",
'345':"2518=notre 1235=armee 1597=vers 1673=bourg 1396=quartier_general 1311=a 2118=ki 1898=t 1704=z 3087=i 1434=n 2524=ge 3096=le 2063=huit 2827=ie 2047=me 1852=corps 1411=a 3449=promis 1636=de 1656=nous 1609=y 3538=re 3443=joindre",
'346':"3135=la_france 1798=se 3391=declare 1911=d 2291=etat 1311=a 2246=mener 3682=present 2535=un 1117=arrangement 1795=entre 2067=les 2687=puissances 2754=belligerantes 2045=l_autriche 2450=verra 2862=donc 1529=probable 1654=force 2292=conclu 1016=armistice 2561=comprenant 3497=preliminaires 3364=de_la 1826=paix 1635=avec 1486=la_prusse 1059=une 2558=plenipotentiaire",
'347':"3325=bavarois 1822=devant 1609=y 1495=prend 2808=par 1898=t 1951=comte 1230=me 2633=ns 3062=d 2749=or 3763=f 3484=que 2157=votre_excellence 1798=se 1998=ren 3733=elle 3314=meme 1411=a 2576=vienne 3676=lorsque 2067=les 3620=negoci 2211=commence 1468=pour 2925=eviter 1875=tout 1819=retard",
'348':"2416=on 1311=a 3391=declare 3135=la_france 1788=que 1896=si 3733=elle 2437=n 2517=intervient 1304=pas 3557=on 1991=directe 1635=avec 1486=la_prusse 1688=qui 1796=veut 2956=faire 2808=par 1928=l 1016=armistice 3565=les 2533=base 1636=de 1826=paix 2829=l 1142=assistance 1624=du 1852=corps 2282=est 2222=encore 2694=utile 1411=a 1338=nos 3239=troupes 1365=on 3286=pre 1898=t 2040=ici 3257=ecrire 1061=au 1457=prince",
'349':"3132=d 1300=abandon 2637=franc 2039=fort",
'352':"3483=prussien 1486=la_prusse 3132=d 1684=envoyer 3435=des 3239=troupes 1585=tire 2696=sa 2263=grand 1235=armee 3792=contre 1943=baviere 2199=tant 2902=en 3263=dirige 2576=vienne 1928=l 1016=armistice 3135=la_france 1113=agit",
'372':"1115=armement 3408=tres 3111=considerable 1202=mais 1304=pas 2222=encore 1468=pour 1928=l 1235=armee 1993=entiere",
'284':"3419=il 3649=parait 3598=qu_a 1542=paris 3557=on 2211=commence 1411=a 2257=perdre 2519=patien 1792=ce"}
if __name__=='__main__':
    import json,re,collections
    O='../bayhsta-wien1705-1864/';K=json.load(open(O+'table.json'));old={**K['S'],**K['P']}
    X=json.load(open(O+'extension-apres-v602.json'));ext={**X['communes_v546_et_reponse'],**X['v546_seul'],**X['reponse_seule']}
    n=lambda s:re.sub('[^a-z]','',s.lower());occ=collections.defaultdict(list)
    for p,t in SRC.items():
        for q in t.split():g,v=q.split('=');occ[g].append((v.replace('_',' '),p))
    comp=lambda a,b:n(a) in n(b) or n(b) in n(a)
    T={};exc={};corr={}
    for g in set(occ)|set(old)|set(ext):
        o=occ.get(g,[]);h=old.get(g) or None;e=ext.get(g)
        vs=[v for v,_ in o];w=min(vs,key=lambda s:len(n(s))) if vs else None
        if w and not all(comp(w,v) for v in vs):exc[g]=o;continue
        prior=h or e
        if w and prior and not comp(w,prior):
            if len(o)>=2:corr[g]=(prior,w,[p for _,p in o])
            else:exc[g]=[(prior,'1863-64' if h else 'v602'),*o];continue
            prior=None
        c=[x for x in(w,prior) if x];val=min(c,key=lambda s:len(n(s)))
        T[g]={'v':val,'grade':'S' if len(o)+(1 if prior else 0)>=2 or g in K['S'] else 'P','src':[p for _,p in o]+(['1863-64'] if prior and h else ['v602'] if prior else [])}
    json.dump({'T':dict(sorted(T.items())),'corrigees':corr,'exclues':exc},open('table1866.json','x'),ensure_ascii=False,indent=0)
    print(len(T),'valeurs S',sum(t['grade']=='S' for t in T.values()),'neuves (hors 148)',sum(g not in old for g in T));print('corr',corr);print('exc',exc)
