# AVENANT 3 — correction de l'erreur CC sur les nombres, avant le lot de mesure 2 (29/11/2026)

Rédigé APRÈS la comparaison de D4/D5 (FREEZE 2, #1023 commentaire 7255412961) et AVANT le choix, le gel et la lecture
de toute dépêche du lot 2. Complète PREREG.md et AVENANT-2.md, qui restent inchangés.

## Constat (D5, nature seulement)
10 nombres lus « sûrs » sur 131 étaient faux, tous de 100 trop bas : la ligature CC n'avait pas été vue. Les seconds
lecteurs de D4/D5 avaient décrit la forme, sans témoin : « r » seul = C ; « ır » (un jambage + r, aspect de « n ») = CC ;
« mr » (deux arceaux + r) = CCC ou CCCC, indistincts à ≈ 1 000 px.

## Règles de lecture des nombres pour le lot 2 (fixées avant lecture)
1. **Compter les jambages devant le r** de chaque ligature, sur un recadrage agrandi (×3 au moins) et le noter dans
   `forme_vue` : `r` / `ır` / `mr` / `ar` / `ar̊` / `am̊`. Un nombre dont ce compte n'est pas noté ne peut pas être « sûr ».
2. **Trois candidats obligatoires** pour chaque nombre à ligature : valeurs C/CC/CCC/CCCC compatibles avec la forme,
   et leurs mots K1v2 ; candidats écartés notés en remarque.
3. **Statut « sûr »** pour un nombre seulement si (a) le compte des jambages est net ET (b) un seul candidat compatible
   avec ce compte existe, ou les autres sont hors plage. Une ligature « mr » (CCC/CCCC) tranchée par la seule syntaxe
   reste {probable}, comme dans AVENANT-2.
4. **Contrôle automatique** avant gel : pour chaque nombre « sûr » à ligature, un script vérifie que la forme notée
   et la valeur sont cohérentes (CC ⇔ « ır »/« ar », etc.) ; toute incohérence repasse en {probable}.
5. **Seconde lecture aveugle** : en plus des 40 doutes au plus par dépêche, un échantillon tiré au hasard (graine fixée
   et notée avant tirage) de 20 nombres « sûrs » à ligature par dépêche est relu par le second lecteur (forme seule).
   Si plus de 2 sur 20 divergent, tous les nombres « sûrs » à ligature de la dépêche passent en {probable}.
6. **Clé** : K1v2 gelée (GEL.md, 29/11 12:13), avec deux corrections d'erreurs d'ENTRÉE relevées par la comparaison
   de D5, à appliquer avant le lot 2 et à déclarer : 1696 « otoño (?) » → « otrosi » ; 161 « aljamas (?) » → « aliança(s) ».
   Ces deux corrections viennent des témoins de D5 ; elles ne touchent aucune dépêche du lot 2 (déclaration).
   La nouvelle version s'appelle K1v2.1 et est gelée avant le lot 2.
7. **K2** inchangée (table Tomokiyo) ; ajouts de formes η = a, lz = e, ð = x relevés par les lecteurs de D4/D5 (sans
   témoin) transmis comme règles de paléographie.
8. Seuil : ≥ 300 mots sûrs par lot. Taux rapportés séparément pour signes (K2) et nombres (K1).

## Choix des dépêches du lot 2
Parmi l'inventaire complet (INVENTAIRE-BERGENROTH-COMPLET.tsv, à venir), dépêches « deciphered by the editor » avec copie
W-B nommée dans la liasse, jamais ouvertes par nous ; tirage ou choix déclaré dans un PREREG-LOT2.md gelé avant lecture.
