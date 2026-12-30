# CRITERE DE LA PHASE 2 (écrit et haché avant d'ouvrir les nouvelles images)

## Données
Onze paires 王治平 → 閻錫山 en 平密. À l'écart (TIRAGE.txt, gelé) : 0568-019 (02/02/1926) et 0615-002 (08/08/1926), dans leur partie capturée. Table : les neuf autres (0568-014 comprise). Deux copies indépendantes par télégramme, gelées avant comparaison. Seul le corps privé compte (après 平密 en code public, jusqu'au dernier groupe privé). Les télégrammes à l'écart ne servent ni à la table, ni à retoucher la règle.

## Règle : celle de la phase 1, FIGÉE (scripts/mesure.py, fonctions enc et dec), aucun paramètre retouché.

## Unités comptées
Occurrences où les DEUX copies donnent les mêmes quatre chiffres ET le même caractère après normalisation des variantes, caractère présent dans le code public. Variantes admises, fixées ici : 实/実=實, 师=師, 断=斷, 对/対=對, 関/关=關, 稟=禀, 馮=溤 (chacune des deux places est admise), 閆=閻, 国=國, 会=會, 来=來, 与=與, 将=將, 応=應, 点=點, 尽=盡, 号=號, 当=當, 于=於, 並=并=竝, 為=爲, 办=辦, 台=臺, 余=餘, 強=强, 旧=舊, 边=邊, 数=數, 体=體, 听=聽, 処=處=处. Un caractère absent des tables publiques est exclu et déclaré.

## M3 — la règle, hors échantillon (mesure principale)
Accord exact groupe = règle(caractère) sur les occurrences des deux télégrammes à l'écart réunis.
Témoins : 200 mélanges des caractères entre occurrences (graine 3012).
Seuil : accord >= 0,85 ET >= meilleur témoin + 0,30. La règle est VALIDÉE si M3 passe. Rapporté aussi par télégramme.

## M4 — la table, hors échantillon
Table des neuf autres : groupes complets concordants, un seul caractère (majorité si plusieurs, conflits listés). Sur les occurrences à l'écart dont le groupe est dans la table : part où le caractère est le même.
Témoins : 200 mélanges. Seuil : >= 0,85 ET >= meilleur témoin + 0,30.

## Stabilité de la clé
Groupes concordants présents dans au moins deux télégrammes : taux de groupes à deux caractères, pour toutes les paires de télégrammes, puis janvier-avril contre juillet-octobre. Clé dite stable si le désaccord est <= 0,15 pour chaque paire ayant au moins 10 groupes communs. Sinon, date du changement et mesures par période.

## Cible 0566-005
La cible a déjà été passée dans la règle en phase 1 : aucun nouvel essai aveugle n'est possible sur elle. On rapporte sa couverture par la table (toutes les paires lues, puis par les neuf seules), comparée à la couverture des télégrammes à l'écart par la table des neuf. Si la règle est validée par M3, les caractères qu'elle donne sont comptés à part, groupes sûrs seulement ; un groupe lu avec un doute est probable ; un désaccord ou un chiffre ouvert est un trou.

Une seule mesure ; aucun seuil ni aucune liste modifiés après.
Prévision écrite : M3 et M4 passent, clé stable toute l'année.
