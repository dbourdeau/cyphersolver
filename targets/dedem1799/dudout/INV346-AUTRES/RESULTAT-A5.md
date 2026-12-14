# RÉSULTAT — A5 × clair 0509 droite (une passe, 01/12/2026, Claude Opus)

Entrées : `A5-0508-chiffre.txt` (gel 83b2ad64…, vérifié), `PREREG-A5.md` (3c2c10a0…, haché AVANT lecture du clair),
`../N24/table-N24-v2.tsv`. Images NA privées ; recadrages c509_overview, c509_r1, c509_r2, c510_overview, c510_l1 sous SPOF_2
`na-20108-346/_travail/`. Produits : `../A5/A5-clair-0509-0510.txt`, `../A5/A5-alignement-v1.txt`, `../A5/table-NL-v1.tsv`,
`../table-346-v1.tsv`.

## Le clair
0509 p. droite (21 lignes) + 0510 p. gauche (14 lignes) : « Van den Ambass. van Dedem v. d. Gelder aan de Leden uitmaakende het
Uitvoerend bewind der Bat. Rep. », Pera van Constantinopelen den 3 Dec 1798, « Secr. N° 1, Ent. 9 Jan 1799 » ; finit « Waar mede &c.
(get.) F. G. Van Dedem van de Gelder » (copie). **248 mots.** Résumé : la guerre franco-ottomane rend la situation des Bataves
désastreuse, la République batave étant tenue pour dépendante de la France et complice (le ministre anglais, la Porte) ; Van Dedem
conseille au Directoire batave de se faire admettre comme **médiateur** (crédit auprès du Sultan, privilèges commerciaux) et de faire
arrêter ce point par le gouvernement français ; « in groote Secretesse » : c'est grâce aux représentations de l'envoyé de **Prusse**,
à sa demande, que la Porte n'a pas déclaré la guerre à la République batave, et toute crainte semble écartée.

## Critères prédéclarés
| Critère | Attendu si H | Mesuré | Verdict |
|---|---|---|---|
| C1 longueur | 160-350 mots (354 groupes) | 248 mots → 1,43 groupe/mot (N24 : ≈ 1,5) ; le chiffre couvre tout le texte, de « Met de uiterste » à « schynt » | satisfait |
| C2 « de » (41~, 964=) | ≥ 5/8 | 41~ : 5/5 sur « de » ; 964= : 2 « de » + 1 « del » (mid-del) ; 888= : « de » → **8/9** | satisfait |
| C3 répétitions | ≥ 60 % | 113 / 149 occurrences de groupes répétés sur la valeur majoritaire = **75,8 %** | satisfait |
| C4 ancres | ≥ 2 sans contradiction | 82 = « de Bataafsche Republiek » ×2 (k14, k32 ; FR : la République Batave) ; 412 = « Fransche natie » (FR : la France) ; 502~ = « Fransch(en) » (FR : Français) ; 315x = « den oorlog » ×2 ; 83 = « de Bataven » | satisfait |

**Décision : CONFIRMÉ** — 0509 droite + 0510 = clair de A5 (le « N° 1 » est probablement la copie en clair, ou le déchiffrement, du « N° 2 » chiffré).
Preuve indépendante de l'alignement (non circulaire) : les groupes **sûrs** de la table FRANÇAISE présents dans A5 tombent sur la même
syllabe néerlandaise dans **16 occurrences sur 17** (888= de, 964= de, 41~ de ×5, 412 France, 502~ Français, 789x se/ze ×2, 882= da
(da-n-ken), 518~ n, 665~ is, 367x re) ; seul écart 756~ (FR la/là, NL ge). Probables FR aussi conformes : 20" sen (pry-sen), 655~ In,
178~ er, 820= den, 127" (n)us. Limite déclarée : C3 dépend d'un alignement que j'ai fait en connaissant les répétitions (part de
circularité) ; C2 et l'accord FR ne l'ont pas.

## Alignement et table NL
- 354 groupes : **326 attribués (92 %)**, 174 nets ; non attribués : en-tête (7 groupes + indicatif 432=), fin a22 (10 groupes après
  « schynt », dont la paire sans marque 340 410 — comme « 490 346 » de N24), quelques groupes isolés.
- `../A5/table-NL-v1.tsv` : 267 entrées (235 groupes) — **45 sûres, 70 probables, 152 douteuses**. Exemples sûrs : 489= aan (×6),
  740x te (×6), 816x te (×5), 44" te (×4), 41~ de, 357~ ge (×4), 39~ dat (×4), 66~ door (×3), 158" van (×3), 782~ het (×3),
  658~ in(g) + 219x gen, 261" volgens, 138x om, 273x/197x niet, 104x my, 255x myn, 862x schy, 315x den oorlog, 82 de Bataafsche Republiek.
- Homophones nets (comme en FR) : te = 740x / 816x / 44" ; niet = 273x / 197x ; de = 41~ / 964= / 888= / 116~ ; en = 472~ / 397~ / 173~.
- `../table-346-v1.tsv` : 526 groupes, sources séparées (FR 291 seulement FR, NL 198 seulement NL, 37 dans les deux : 21 accords, 16 conflits
  non tranchés, surtout des FR ou NL douteux).

## Corrections proposées pour une v2 (NON reportées : la table v1 est figée par PREREG-R1895-v3)
- a16 : « In groo te Se cre tes se dient » → 789x = tes, 56~ = se (R1895 c01-c02 et N24b ont « … 56~ 240~ 39~ » = « …se dient dat »).
- a06 : 527= 399~ = « belangen » (be-langen) et non « belangen ? » + « ? » (même suite « 527= 399~ 158" » = belangen van, dans R1895).
