# Décisions de la clé Charisius v3 — 03/12/2026 (agent 🔓 Opus 5.5), écrites AVANT toute ouverture du contenu de R3

Consigne de Brice (03/12) : « les lectures proposées par Fable s'intègrent directement, sans planche obligatoire ».
Fichier : cle/CLE-CHARISIUS-v3.tsv (57 codes ; chaque code porte sa source en 4ᵉ colonne).

## Intégré (source « Fable non relu »)
- 775 = hand|han (remplace « land » de v2) ; 777 = hannem (remplace « sammen » de v2 : conflit de lecteurs Opus/Fable, tranché
  par la consigne) ; 798 = her (remplace « der|de ») ; 799 = herfra|herfraa (remplace « sverrig » ; 1583 reste sverrig).
- 547 = 747 Holland : c'est une erreur de lecture du NOMBRE dans R1 (même code qu'en C-v223d-b02a). Aucune entrée 547 dans la
  clé ; 747 = holland inchangé. (R1 est grillée : aucune re-mesure.)
- Codes nouveaux de construction : 358 continuere, 422 dage, 1150 mig, 1250 ordre.
- Codes lus par Fable sur les gloses d'époque (construction ou R1 grillée, permis pour construire) : 57 amsterdam, 62 acceptere,
  99 affection, 430 den|dend, 438 deputerede, 1137 med, 1788 tractat|tractater. Variantes ajoutées à des codes de v2 :
  91 accordere, 569 franzoske, 902 interessere, 1155 minister, 1156 ministers, 492 engeland, 567 franckrig.
- Règles d'indicateurs (rendues explicites, le modèle de v2 les contenait déjà) : 1-3 → A, 35-38 → B, 30-33 et 39 → C, purs ;
  34 = a + passage en C, même en milieu de mot ; la série persiste sur les mots suivants et passe la fin de ligne ; 37 n'a
  pas de valeur de lettre (3 contre 1). Pour R3 (dépêche mêlée de clair), la série persiste aussi à travers le clair et les
  codes ; série de départ A (règle du script r3mesure.py).

## Écarté
- « 35.10 → ieg » (ALIGNEMENT-R1) : confusion avec L18 signalée par Fable lui-même. Non appliqué.
- **Conflit 464 / 432** : 432 = denne|dens est GARDÉ ; 464 n'entre PAS dans la clé. Raisons : (1) 432 = denne est glosé deux
  fois sur des pages de construction (C-v242g-b01b, b04b), lecture sûre ; (2) 464 n'est glosé « denne » que sur R1, avec des
  gloses contradictoires dans la référence R1 (« Sml? », « Deputer… », R1-NOTES) ; (3) le répertoire est à peu près
  alphabétique (Fable : 53 inversions sur 60 codes, contre ≥ 599 pour 5 000 clés mélangées) : 464 vient après 456 « deris »,
  où « denne » serait une inversion, alors qu'un mot en « di-/do-/dr- » ou « dette/disse » y est attendu ; (4) deux codes
  pour « denne » dans un même répertoire de cette taille seraient possibles (homonymes 812/872 jeg) mais rien ne l'atteste
  hors R1. 464 reste inconnu (code non compté s'il apparaît).
- Propositions « à vérifier » de Fable : 456 deris, 464, 746 haag, 230 begynde, 1629, 1585 svenske, 1892 ved, 812 = 872 ?,
  967 keiser (sans doute 907 mal relu) : non intégrées. 1827 forsikre et 947 kiobenhaffn : gardés tels quels (v2).

## Famille (CLE-K3 de 261375, K444 de 261381) : AUCUN ajout
- K3 (261375, 1660-65) : 78 codes ; AUCUN numéro de code commun avec Charisius v2 ; les mêmes mots y ont d'autres numéros
  (af 170/102, de 523/429, det 525/431, denne 526/432, holland 861/747, kongen 1090/977, regiering 1585/1454,
  sverrig 1702/1583, jeg 985/812-872) ; écarts non constants (113-131) → nomenclateurs discordants. Ses lettres sont des
  homophones 1-99 sans indicateur (autre système).
- K444 (261381, 1655-56) : indicateur 6 → a=7, 33/34 d'autres valeurs ; codes connus seulement en commentaire (91 Bever,
  154 Holland…), discordants (91 = accorde chez Charisius).
- La consigne n'autorise un emprunt que là où les codes concordent sur du matériel glosé : aucune concordance → rien emprunté.

## Calibration (pages de construction, donc optimiste) avec le script figé mesure/tools/r3mesure.py
- Mode gloses : S = 0,959 ; témoins max 0,160 ; marge +0,799 (CALIB-R3-gloses.out).
- Mode lexique (toutes les gloses de lettres remplacées par « = ») : S = 0,950 ; témoins max 0,428 ; marge +0,522 (CALIB-R3-lex.out).
