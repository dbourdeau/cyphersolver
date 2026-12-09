# N24 — lecture complète (NA 2.01.08 inv. 346, scans 0541-0542 ; clair 0542-0543 ; feuille de déchiffrement 204A 0240-0241)

01/12/2026, Claude (Opus). Images NA privées (jamais publiées). Entrées gelées inchangées : `N24-chiffre.txt` (9a86d62a…), `table-N24-v1.tsv`.
Produits : `table-N24-v2.tsv` (table), `N24-alignement-v2.txt` (une valeur par groupe, ligne par ligne, source de la table).

## Sources de l'alignement
- Clair signé de la lettre : inv. 346 scan 0542 (p. 1) et 0543 (p. 2-3), « (Signé) F. G. de Dedem de Gelder ».
- Feuille de déchiffrement 204A : vue 0240 (début → « …officielle avec la ») et **vue 0241, récupérée ce jour** (curl, 1 requête,
  `img/204A_0241_full.jpg` sur SPOF_2, sha256 ajouté à SHA256SUMS.txt). 0241 = petit feuillet collé : fin du texte (« République Batave
  et de renvoyer son ambassadeur… » → « …haute considération. F. G. de Dedem de Gelder ») avec 6 nouveaux couples annotés :
  **581" = la Porte, 652 = pres(que), 437 = que, 638 = (avant « je saisis »), 902 = (saisis), 118 = vous**. Tous retrouvés à leur place
  dans v07-v12 (ordre conservé) → la feuille 0240-0241 couvre bien toute la lettre.
- Variantes 0240/0241 ↔ clair signé : « quelque » → « que » ; « nation » rayé ; « avez voulu m'en donner » (0240) / « me donner » (clair) ;
  « l'espace » ; 0240 lit **665~ = is** (pa-la-is), que la v1 notait « 605 » : corrigé (665~ est en r25, à sa place).

## Bilan
- 589 groupes (dont 1 effacé) ; **524 attribués (89 %)**, dont **407 nets (69 %)** et 117 douteux ; 64 non attribués
  (en-tête r01 : 6 groupes ; colonne de marge m01 : 10 ; fin v13-v14 : 16 ; quelques ponctuations/nulles probables).
- Table v2 : **353 entrées (groupe+marque → valeur) sur 328 groupes distincts : 103 sûres, 135 probables, 115 douteuses**
  (v1 : 87 entrées, ≈ 55 sûres). 23 groupes ont deux valeurs (collisions listées dans la table : homophonie syllabique ou découpage).
- Les positions de la v1 étaient décalées d'un rang après le blanc gratté de r25 (le [effacé] n'était pas compté) : la v2 donne les
  positions en « ligne:rang », sans ambiguïté.

## Lignes demandées (r10-r12, r20-r26, m01)
- r09-r10 « du 27 brumaire, qui me marque pas seulement que vous avez [bien] voulu recevoir avec intérêt » : 240x = mai (bru-mai-re,
  confirmé par se-**mai**-ne en v07), 589x = qui (×4 : r09, v02, v03, v11), 171x = me (×2 : r10, r25), 513x = que (mar-que), 407x = pas
  (×2 : r10, v04), 946x = seulement (un seul groupe). « bien » n'est pas chiffré. 333" 587" 771= = « 27 » + début de brumaire (douteux).
- r11-r12 « les bulletins que j'ai transmis au Ministre Batave, mais aussi que le Directoire Français a honoré de son approbation » :
  742= = au (×2 : au ministre, aux sept tours), 673= = Ba (Ba-ta-ve, ap-pro-**ba**-tion), **15x = mais (×2 : r12, r19)**, 832= = direct
  (×2 : **Direct**-oire, **direct**-ement), 502~ = Français (×2), 407= = a/à (×4), 749x = ré/dé (ho-no-**ré**, persua-**dé**), 799x = son (×2).
- r20-r26 « …les Anglais se trouvant parvenus à obtenir un si grand ascendant sur le Gouvernement Turc, que son ministre pendant qu'il
  étoit seul n'ayant pu obtenir la demande qu'il a faite avec acharnement depuis la rupture avec la France, de déclarer directement la guerre
  à notre République, de s'emparer de son palais, de me jetter aux sept tours et de traiter tous les Ba[taves] » :
  **789x = se (×5 : se trouvant, qui se trouvent, se-maine, empres-se-ment, sept)**, 154" = trou (×2), 471~ = ment (×3), 719x = si (×2),
  377~ = grand (×2), 363x = qu'il(s) (×3), 954~ = Ministre (×2), **412 = la France / la nation Françoise (×2, mot de code)**,
  966= = déclarer, 230~ = guerre, 204x = notre, 627x = pa (×3 : pa-trie, pa-lais, es-pa-ce), 470~ = em (×3 : em-parer, Em-pire, em-pressement),
  403x = par (×2), 178~ = er (×2), 380x = p(t) (ru-p-ture, se-pt), 834x = tours, 75" = trai (×2), 72" = tous (×2).
  **333x** : « ne » en r06 (corrigé ainsi par le déchiffreur de 0240, qui avait d'abord écrit « pendant ») et « pendant » en r22 :
  même hésitation que celle du déchiffreur, les deux valeurs sont gardées.
- **m01 (colonne de marge, 10 groupes)** : aucune lacune du clair ne reste à combler (tout le texte de 0542-0543 est couvert par
  r01-r26 + v01-v14, à l'ordre près) ; m01 reste **non placé** (groupes 159 758~ 307" 105" 722~ 548" 559~ 43x 173~ 194x). Hypothèses :
  ajout hors clair (adresse, note), ou groupes nuls. Non décidé.
- **Fin v13-v14 (16 groupes après « considération »)** : 116~ 41~ 819= 964= … 75~ 60~ 999x 490 346. 41~ et 964= = « de » → peut-être
  « F. G. de Dedem de Gelder » (819= = Dedem ?) puis nulles ; « 490 346 » sans marque clôt la lettre (voir plus bas). Douteux.

## Constats sur le code
- Code **numérique marqué** (1-999 × marques x ~ " = et sans marque), **syllabique + mots**, avec **homophones** (que : 437x, 513x, 514x ;
  de : 888=, 41~, 964=, 401= ; se : 789x, 908~ ; et : 182~, 258~) et **mots de code** (412 la France, 82 la République [Batave], 154
  Gouvernement, 581" la Porte, 946x seulement, 966= déclarer, 786x satisfaction, 134x obtenir, 285x occasion(s), 267x nation).
- **La marque fait partie du groupe** (confirmé : 510= ant / 510x pu ; 407= a / 407x pas ; 589x qui / 589~ / 589=).
- Formules : **432** au 7ᵉ-8ᵉ rang de la première ligne (N24 r01, A5 0508, N24b 0658 ; R1895 c01) ; **dernière paire sans marque**
  (N24 « 490 346 », A5 « 340 410 », N24b « 318 325 », XXV « 132x 343 ») : indicatif d'en-tête et clôture constants du système.

## Texte (clair signé de 0542-0543, résumé de contenu)
Pera de Constantinople, 25 janvier 1799. F. G. van Dedem van de Gelder, ambassadeur batave, au « Citoyen Ministre » français
(Relations extérieures, Talleyrand) :
- son premier soin a toujours été de servir sa patrie, et il a cru de son devoir d'aider ou du moins de soulager les malheureux
  Français, nation « intimement liée » à la sienne, internés depuis la rupture franco-ottomane ;
- il remercie pour la lettre du 27 brumaire (17/11/1798) : le ministre a reçu avec intérêt les bulletins transmis au ministre batave,
  et le Directoire a approuvé ses efforts en faveur des « innocents », qu'il n'a pas réussi à faire délivrer ;
- il aurait redoublé d'efforts, mais les Anglais ont pris un tel ascendant sur la Porte que leur ministre (Spencer Smith), n'ayant pu
  obtenir seul la déclaration de guerre à la République batave, la saisie du palais de l'ambassade, l'envoi de Dedem aux Sept Tours et le
  traitement des Bataves comme les Français, a obtenu — avec l'arrivée de son frère **Sidney Smith**, qui a refusé de signer le traité
  d'alliance tant que la Porte ne s'engageait pas — la **suspension de toute communication officielle avec la République batave et le
  renvoi de son ambassadeur dans la semaine** ; la Porte lui a ainsi ôté presque tous ses moyens d'agir ;
- formules finales (hommage aux talents du ministre, « haute considération »).

## Lecture alignée (groupe=valeur ; · = non attribué ; ? = douteux ; ligne = ligne du chiffre)
```
r01  930~=·  860~=·  10x=·  86x=·  20"=·  699x=·  432==[indicatif?]  612==Citoyen  954~=Ministre  36x=mon  422x=pre?  951~=mi?  178~=er  949x=soi  751x=n
r02  720==ay  510==ant  299"=tou?  588~=jours?  259~=été?  888==de  992x=rem?  493x=pli?  532x=·  761~=les  128~=devoirs?  437x=que  647~=je
r03  837==dois?  168~=·  401==à  10x=ma  627x=pa  77x=trie?  282"=·  645~=j'ai  234=c  361"=r  362"=u  439x=qu'il?  265~=exi?  62x=geoit?  964==de  10x=ma
r04  481x=part  888==de  784x=sai?  795x=sir?  532x=·  148"=tes?  761~=les  285x=occasions  964==de  717x=ser  331"=vi  361"=r  473x=ou  842==du
r05  959~=moi?  994~=ns?  888==de  725x=sou  679~=la  207~=ger  86~=·  898==des  168x=mal  633~=heu  411~=reux  401==a  481x=part  397~=e(n)?  510==ant  563==s
r06  407==à  608x=u  333x=ne  267x=nation  445==aussi  889~=in  881~=time?  471~=ment  79x=leur(lié)  921~=e  593==avec  6~=elle  758~=·  513x=que  695~=l'?  331~=est?
r07  412=France  14"=sans  397x=o  254~=ser?  95x=me  423~=flat  787==ter  820==d'en  520x=recevoir  202"=une  445x=ré?  636x*=compense?  445==aussi  423==a  571==gré
r08  479==able?  423~=flat?  410~=teu?  244~=se?  437x=que  693=*=celle  437x=que  118"=vous  612==Citoyen  31x=Ministre  442==a  532==vez  269"=vou  362"=lu  877~=m
r09  915~=e  838==donn  781==er  479x=par  345"=votre  93~=lettre  842==du  333"=27?  587"=·  771==·  611==bru?  240x=mai  918~=re  589x=qui
r10  171x=me  169x=mar  513x=que  407x=pas  946x=seulement?  437x=que  118"=vous  442==a  532==vez  193"=vou  362"=lu  520x=recevoir  593==avec  889~=in
r11  254~=té?  405=rêt?  761~=les  686==bul?  91~=le?  862==tin?  811~=s?  437x=que  645~=j'ai  227"=trans?  955~=mis?  742==au  31x=Ministre  673==Ba  401==ta?
r12  237"=ve?  15x=mais  445==aussi  437x=que  682~=le  832==direct  288x=oi  14=re  502~=Français  407==a  787*=ho  621x=no  749x=ré  888==de  799x=son
r13  661==ap  430x=pro  673==ba  662~=ti  70x=on  761~=les  350~=foibles  852==efforts  437x=que  645~=j'ai  510x=pu  494~=fai  397~=re  269~=en?
r14  103"=faveu  361"=r  898==des  655~=in  125x=no  468==cents  14"=sans  437x=que  721~=j'ai  510x=pu  669==avoir  755~=la  786x=satisfaction?  41~=de  703x=réussir?
r15  401==à  761~=les  964==dé  555x=li  736"=vrer  367x=·  532x=·  647~=je  194"=vous  353x=prie?  598x=·  888==de  269"=vou  288x=loir
r16  848~=bien  532==·  397~=en?  44"=té  186x=moi  9~=·  45x*=gner  10x=ma  331"=vi  313"=ve  367x=re  791==con  189x=nais  589~=san  937x=ce  680x=·
r17  182~=et  10x=ma  20"=sen  719x=si  757==bi  284"=li  817~=té  106~*=·  182~=et  41~=de  761~=les  423==a  254~*=gré?  571x=pour  445"*=vous  612==Citoyen  31x=Ministre
r18  662==après  695==cet  173~=en  877==cou  724==ra  25x=ment  612==Citoyen  31x=Ministre  949x=soy  674x=ez  835x=per  639x=sua  749x=dé  513x=que  391~=j'au
r19  520==rois  367x=re  142~=dou  608==blé  559==mes  852==efforts  571x=pour  79x=leur  260~=être  279"=u  804~=tile  680x=·  15x=mais  168x=mal  632~=heu
r20  262~=reu?  471~=ment  761~=les  433==An?  9~=glai?  908~=s?  789x=se  154"=trou  510==vant  403x=par  240"=ve  127"=nus  401==à  207x=ob  897x=te?
r21  664~=nir?  126"=un  719x=si  377~=grand  514==a  467==s  318==cen  882==da  386~=nt  319~=sur  889x=le  154=Gouvernement?  848"=Turc?  514x=que
r22  875x=son  954~=Ministre  333x=pendant  363x=qu'il  184~=étoit?  789x=se  201"=ul?  637==n'  725==ay?  434==ant?  510x=pu  134x=obtenir?  679~=la  970==de?
r23  89~=mande?  363x=qu'il  401==a  271~=faite  593==avec  407==a  697==char  318~=ne  396~=ment  972==depuis?  755~=la  440x=r  362"=u  380x=p  306"=tu?
r24  669x=re?  593==avec  412=France  964==de  966==déclarer?  832==direct  471~=ment  679~=la  230~=guerre  407==à  204x=notre  824"=Répu?  30x=blique?  964==de
r25  683x=s'  470~=em  403x=pa  178~=rer  41~=de  875x=son  627x=pa  756~=la  665~=is  [effacé]  888==de  171x=me  799~=jet  222x=ter
r26  536~=r?  742==aux  789x=se  380x=pt  834x=tours  68"=·  354"=·  437"=·  182~=et  41~=de  75"=trai  361"=ter  72"=tous  761~=les  673==Ba
m01  159*=·  758~=·  307"=·  105"=·  722~=·  548"=·  559~=·  43x=·  173~=·  194x=·
v01  594==taves?  882==dans  76x=cet  994~=·  771==·  470~=em  642x=pi?  604x=re?  593==avec  679~=la  23x=même  522==ba  387==r  522==ba  8"=rie
v02  363x=qu'ils  201~=font  591~=jus  798~=qu'ici  761~=les  502~=Français  589x=qui  789x=se  154"=trou  474~=vent  882==da  518~=n  238~=s  79x=leur
v03  896==dé  249~=pen  10~=dan?  589==ce  484==l'arrivée?  964==de  875x=son  279~=frè  367x=re  795x=Sid  900x=ney  268x=Smi  2*=·  683x=·  28x=th?  589x=qui
v04  559==d'ac?  421==cord?  593==avec  234x=lui  189x=n'a?  407x=pas  193"=vou  362"=lu  24"=si  45x=gner  758~=le  75"=trai  508"=té?  503==d'alliance?
v05  517==li?  707==ance?  513x=que  505"=la_Porte?  994~=·  651==·  62x=·  174~=·  964==de  961x=sus  31"=pen  397~=·  143~=dre?  148"=toute?  288"=com?
v06  700==mu?  61x=ni?  841~=ca?  839~=tion?  593==avec  82=la_République_Batave?  182~=et  41~=de  843x=ren  296x=voyer  799x=son  658==ambassadeur?  401==à  546==cette  877==cour
v07  882==dans  76x=·  894~=·  761~=l'es  627x=pa  467==ce  508"=d'?  202"=une  789x=se  240x=mai  152x=ne  401==a  277~=forcé  581"=Porte  41~=de
v08  234x=lui  494~=fai  591==re?  44"=at?  807~=tein?  143~=dre?  875x=son  687==but  258~=et  41~=de  113x=m'ô  52"=ter  479x=par  679~=là  652*=pres
v09  437x=que  72"=tous  161~=les  262x=moyens  913==dont  705==j'au  520==rois  510x=pu  95x=me  717x=ser  331"=vi  361"=r  638~=je?  860x=sai?
v10  902x=sis?  593==avec  470~=em  652x=pres  789x=se  25x=ment  546==cette  285x=occasion  612==Citoyen  31x=Ministre  571x=pour  669==avoir  10~=l'?  787~=hon?
v11  485~=neur?  41~=de  842x=ren  633~=dre?  847~=hom  13x=mage  921~=aux  441==·  377~=grand  43"=ta  912~=lents  587"=·  589x=qui  194"=vous
v12  60~=dis?  77x=tin?  658~=guent?  317"=·  258~=et  41~=de  118*=vous  515==as?  116~=su?  10x=ma  418x=plus  700~=hau?  845~=te?  25~=con?  846"=si?
v13  911"=dé?  30x=ra?  193~=tion?  428~=·  116~=·  41~=·  819==·  964==·  437~=·  254~=·  734==·  760==·  541==·  450~=·
v14  75~=·  60~=·  999x=·  490=·  346=·
```
