# SECTIONS-FR — bornes alphabétiques estimées par marque (répertoire français 1808, Bourdeaux)
Proposition v1 (à contrôler). Base : codes HIGH/MED de KEY-FR-v1 (mots entiers, mots fréquents exclus). Rien n'est validé.

## Constat chiffré
- Valeur dans la section attendue (H/M) : **mots entiers 142/157 (90 %)**, débuts de mot (`xx-`) 62/74 (84 %), syllabes médianes/finales (`-xx`) 51/81 (63 %).
  Avec 5 sections, le hasard donnerait ≈ 20-25 %. Les fragments médians sont donc moins bien classés : soit ils sont rangés sous une autre
  entrée, soit la découpe v0 est fausse (c'est là que se trouvent la plupart des corrections v1).
- Ordre dans la section (tau de Kendall sur les codes « oui » ; témoin = 200 permutations des initiales entre codes de la même marque) :
  sans marque 0,71 (max. témoin 0,33) ; `:` 0,68 (0,47) ; `"` 0,56 (0,28) ; `v` 0,56 (0,27) ; `~` 0,54 (0,29).
  L'ordre est donc réel mais **grossier** : bon pour écarter une valeur, insuffisant pour en imposer une.
  Réserve : le tau est calculé sur des codes déjà filtrés « dans la section », ce qui le gonfle un peu.

## Bornes par marque (repères = premier / dernier mot sûr ou probable)
| marque | lettres | repères bas | repères hauts | sous-blocs observés |
|---|---|---|---|---|
| `~` petit m | A – D | 37~ à, 170~ avoir, 214~ actuel | 930~ dit, 934~ doit, 980~ de | A ≈ 37-330 (291 ad-, 316 Armée, 321 attendant, 322 avec) ; B ≈ 440-520 (442 -ble, 517 bien) ; C ≈ 458-800 (470 choses, 542 Cependant, 625 com-, 795 contre, 799 Cour) ; D ≈ 836-980 (836 Dépêche, 911 deman-, 918 devant) |
| `"` deux traits | D – I | 2" difficile, 83"/84" dis- | 880" ici, 942" hos-, 977" faut | D/E mêlés 2-540 (128 France, 300 est, 380 être, 512 effet, 532 état) ; F-G-H 600-980 (615 Guerre, 700 haute, 768 grande, 826 générale) — ordre lâche |
| `v` coche | I – O | 29v leur, 46v ja-, 68v influence | 873v opposé, 956v où, 977v ignore | L ≈ 29-300 (175 laquelle, 257 les) ; M ≈ 380-700 (382 ménace, 389 Ministère, 393 mo-, 600 mal, 610 même, 628 mois, 631 mot) ; N-O ≈ 730-960 (733 ne, 822 N.°, 873 opposé, 956 où) |
| sans marque | O – S | 8 ont, 41 pro-, 103 opinion | 882 seront, 935 Paix(?), 974 Système | P ≈ 40-490 (135 paroit, 236 pour, 241 prendre, 245 prix, 307 plus, 472 pres-, 476 Prince, 487 puis-) ; Q ≈ 184-491 (que, qui, quel-) ; R ≈ 195-600 (195/546 Ro-, 526 re-, 575 reprises, 594 re-, 705 ruine) ; S ≈ 558-980 (558 satis-, 648 seigneurs, 726 sentent, 802 selon, 865 samedi, 974 Système) |
| `:` tréma | S – V | 36: Traité, 58: soy-, 64: soutien- | 678: voeu, 833: voir, 984: -vo- | S et T mêlés 13-520 (147 Sta-, 216 sont, 258 sous, 265 tout, 513 très) ; U-V 377-984 (377 uni-, 383 va, 678 voeu, 833 voir) |
| `+` | noms propres / titres | 99+ l'Empereur, 535+ Suède | 950+ L'(Ambassadeur) | 440+/685+ Ambassadeur, 454+ Russie, 663+ 418+ l'An-gleterre, 379+ -zof- (Romanzoff) ; aussi homophones (50+ que, 872+ que, 324+ sa) |
| `=` | rare, mixte | 21= de, 27= de | 303= et, 34= France | 2 % des groupes du corps, mais 1-3 par préambule/queue (7-18 %) |

**Rupture d'ordre la plus nette** : en `~`, B (bien 517) se place après le début de C (ca- 458, choses 470) : le sous-bloc B est petit et
peut-être imbriqué dans le C, ou 517~ « bien » est un homophone.

## Exceptions (homophones et hors-section)
- Homophones de mots fréquents (codes HIGH/MED de KEY-FR-v1, liste générée) : **d'** (3) : 43, 730, 651~ ; **à** (14) : 114, 590, 814, 884, 576", 2v, 5v, 345v, 827v, 37~, 61~, 677~, 805~, 811~ ; **de** (16) : 115, 188, 58", 135", 583", 741", 540:, 656:, 662:, 21=, 27=, 115v, 406v, 38~, 383~, 980~ ; **que** (9) : 184, 491, 425", 663", 50+, 872+, 351:, 994v, 734~ ; **la** (8) : 277, 122", 725", 676+, 738+, 94v, 354v, 250~ ; **le** (4) : 348, 430, 424v, 736~ ; **l'on** (5) : 471, 893", 266v, 280v, 343v ; **Il** (5) : 489, 631, 708, 247+, 429~ ; **se** (3) : 568, 970", 662v ; **et** (9) : 654, 301", 454", 531", 169=, 303=, 269v, 966v, 581~ ; **en** (5) : 732, 290", 348:, 658:, 813v ; **ne** (4) : 739, 733", 733v, 424~ ; **l'** (4) : 116", 662", 950+, 659~ ; **des** (3) : 147", 598+, 115~ ; **les** (3) : 199", 180v, 257v ; **est** (4) : 223", 300", 14:, 284v.
- Phonétique : 799~ = Cour (N05:216, N09:137) **et** court (N09:437) ; 385~ = syllabe « an » (Gr|an|ds, mar|qu|an|ts, momen|t|an|és, persévér|an|ce, Rom|an|zoff).
- Hors section non expliqués (MED, à revoir en priorité) : 84~ Quant, 342~ main, 578~ embras-, 623~ ex-, 313~ s'appli-, 553 nombreux, 421 désas-, 456 l'usage,
  271 l'aban-, 85 ap-, 470" affaires, 830" bruit, 242: partir, 410: augmenter, 164v Gens, 95v dernier, 559v croit, 989v vouloir, 438v sincèrement, 594v Sue-.
  Plusieurs sont probablement des décalages d'alignement d'un groupe, pas de vraies exceptions.

## Les marques `'` et `-` existent-elles ?
- `'` (un trait) : **une seule occurrence** dans les deux lettres, 893'? (N05:576, déjà marquée douteuse). Sur l'image 0541L_a, la marque de 893
  ressemble à un `"` incomplet. Et 893" = l'on (N09:273) existe. **Conclusion : `'` n'est probablement pas une marque distincte** (lire 893" ; à vérifier sur l'image).
- `-` : **aucune** marque `-` transcrite. Les tirets longs visibles sur les images (ex. « 131.— 270" », « 678—795 ») sont en ligne,
  entre les groupes : ce sont des séparateurs ou des remplissages de fin de ligne, pas des marques suscrites. **Conclusion : `-` n'existe pas comme marque** dans ces deux pièces.
  Question ouverte : ces tirets marquent-ils une coupure de mot ou une ponctuation ? Non testé ici, faute de position des tirets dans la transcription.

## Même nombre, marques différentes, même valeur (à vérifier sur image)
5 cas parmi 86 paires « même nombre / marques différentes » (H/M) : 115 / 115v = de ; 145 / 145v = peu ; 521" / 521~ = encore ;
733" / 733v = ne ; 99+ / 99= = l'Empereur. Témoin : 500 tirages de 86 paires de codes H/M au hasard → médiane 0, maximum 3.
Deux lectures possibles : (a) confusion de marque à la transcription (`+`/`=` : deux traits horizontaux ; `v`/rien ; `"`/`v`/`~`) ;
(b) le compilateur a mis le même mot au même rang dans plusieurs colonnes. (b) contredirait le principe « marque = section ».
**À contrôler en priorité sur les images** (0537R_b l.? 99=/99+ ; 0538L_b « 145 » ; 0540R_a « 521" »), car ces cas touchent la fiabilité des marques.
