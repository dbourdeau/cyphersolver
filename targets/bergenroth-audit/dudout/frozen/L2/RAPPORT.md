# Second lecteur (aveugle) — rapport court

108 doutes arbitrés (D1 : 39, D2 : 25, D3 : 44) dans `arbitrages.tsv`.
Pour chaque doute, j'ai d'abord noté la forme, puis la valeur.
Confiance : environ 15 sûrs, 70 probables et 23 indécidables.

Sources ouvertes : recadrages indiqués, pages `aveugle/`, K2, clé K1 (img 10-11, 20, 22-23, 32-33, 42, 44-45, 49-50, 65, 79, 81-83, 96-97, 105, 110-111, 117, 127, 129, 138-139, 145), `K1-index.tsv` et `K1-REGLES.md`.
Je n'ai ouvert ni les lectures du premier lecteur, ni les témoins, ni le web.
Mes agrandissements sont dans `work/L2/`.

## Constats principaux
1. **ηV vaut MM, pas M** (D1-D36, sûr). La clé écrit MM « ηV » aux img 127-145.
   - « ηVcη » = 2102 « si », ce qui donne « si ello ».
   - « ηVmrLvj » = 2356 « nos », ce qui donne « nos hayamos ».
   - La plage MMCCC (img 145) contient des mots fréquents (nos, mucho, fecho, dixo), pas des noms de nombres.
2. **Ligatures C dans la main des dépêches.**
   - « σr / ar » (2 bosses) = CC : « Dσr Lxxvj » = 776 despues.
   - « mr » (3-4 bosses) = CCC : « jVDmrLxxxv » = 1885 que ; « jVmrxx/x » = 1329 y.
   - Je confirme donc la règle WAINUT, mais sous une forme propre au scripteur (la marque suscrite est remplacée par la forme « mr »).
3. **Le scripteur omet l'o de m̊.** Un « m » final vaut donc iij ou iiij, et c'est le contexte qui tranche. Exemples : 144 alla, 574 cosas, 1694 otro.
4. Quelques lectures de K2 sont confirmées par des mots entiers : lleuaua, pequeña, triplicar, Diego Lopez, don Pedro de Ayala, obterná, deudo.
   - « 5 » vaut z dans D2 (paz, traza).
   - H barré (ɱ) vaut u.

## Limites
- Les mots de la clé ne sont relus que pour les nombres vérifiés sur image. D3-50 (838) reprend le mot de l'option, sans relecture.
- Les doutes de comptage (nombre de x, CC/CCC sur une seule occurrence) restent souvent indécidables à cette résolution (environ 1000 px de large).

## Accord L1/L2 (29/11, après comparaison des VALEURS, non des mots)
Script scratch accord2.py (nombres « = N », formes romaines partielles compatibles, mots), 16 lignes revues à la main
(colonne `regle`). 108 doutes : D1 25 accord / 14 N ; D2 19 accord ou compatible / 6 N ; D3 29 / 15 N.
Total 73 retenus (68 %), 35 « N » (deux options gardées, aucun écart imputé sur ces points).
