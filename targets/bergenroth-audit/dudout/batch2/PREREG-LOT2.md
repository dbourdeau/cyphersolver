# PREREG LOT 2 — mesure sur deux dépêches de 1496 jamais ouvertes (29/11/2026)

Rédigé et gelé AVANT toute lecture du chiffré du lot 2 et avant toute ouverture de ses témoins. Applique
`../pilote/PREREG.md`, `../pilote/AVENANT-2.md` et `../pilote/AVENANT-3.md` (gelés, inchangés). Les chemins d'images
sont relatifs au dossier de l'audit sur SPOF_2 ; les autres chemins sont relatifs au dossier de l'audit.

## 1. Choix des dépêches (choix déclaré, pas de tirage)
Inventaire complet (`../INVENTAIRE-BERGENROTH-COMPLET.tsv`, 50 pièces « by the editor »).
Critères d'AVENANT-3 :
- dépêche jamais ouverte par nous ;
- copie W-B nommée dans la liasse ;
- lisible avec les clés dont nous disposons.

Seules deux pièces les remplissent. Leurs notes de Bergenroth portent « K1 extante + autre perdue » ou « clé extante » ; la clé « perdue » est K2 (Tomokiyo).
Les autres K1 (n° 150, 155, 160, 170) sont D1-D5. Les dépêches de 1500-1504 ont des clés non extantes ou en fragment, hors K1/K2.

| id | unité PARES | date | CSP I | chiffré lu (images PARES) | témoins attendus |
|---|---|---|---|---|---|
| D6 | 2207766 = PTR 52/44 | 27 avr. 1496, F. et I. → Puebla | n° 133 | 1 (`aveugle/D6/img01.jpg`) ; 3 (`aveugle/D6/img02.jpg`) | W-B nommée pour img 1 (copie PARES 5-6, « Nota. El referido despacho se ha descifrado por Mr. Gustavo Bergenroth. ») ; W-R nommée pour img 3 (copie PARES 9, Ruiz de Alday, 21/2/1867) ; W-E |
| D7 | 2207851 = PTR 52/128 | 25 août 1496, Isabelle → Puebla | n° 157 | 1-2 (`aveugle/D7/img01.jpg`, `img02.jpg`) | W-B nommée (copie PARES 5, « La referida carta se ha descifrado por Mr. Gustavo Bergenroth. ») ; W-E |

Lecture : toutes les lignes chiffrées des quatre images. Les mots en clair espagnol ne comptent pas au dénominateur.

## 2. Ce qui est déjà connu (déclaré)
**Agent de segmentation** (Sonnet, jamais lecteur). Il a :
- classé les images ;
- recopié les seules formules d'attribution ;
- entrevu les titres des copies, ≈ 5 lignes de la formule de clôture de PARES 6 (D6) et 2 lignes de PARES 9.
Il n'a rien transcrit du chiffré. Fichiers : `SEGMENTATION.tsv`, `SEGMENTATION-NOTES.md`. Les lecteurs n'y ont pas accès.

**Masquage de D6 img02.** Sous le chiffré, l'image portait une note du XIXᵉ s. : « Descifrada y copiada el 6 de 7bre de 1859 por los Sres Pidal y Salvá en virtud de Real autorización ».
- L'image donnée au lecteur est recadrée à 470 px de haut, sans la note. L'original est conservé dans `non-masque/`.
- Cela signale un **quatrième témoin possible, W-P** (Pidal et Salvá, 1859, antérieur à Bergenroth). S'il est retrouvé, il sera comparé à titre indicatif, sans entrer dans les taux de Bergenroth.

**Orchestrateur.** Il a vu, sans les transcrire :
- les vignettes à ≈ 700 px des quatre images chiffrées ;
- la note de 1859.
Il ne lit pas et n'arbitre pas les valeurs.

**Agent d'inventaire.** Il a vu, par erreur, les en-têtes du chiffré de 53/56 et 53/69. Ces deux unités sont hors lot 2.

## 3. Lecteurs et accès
**L1.** Un lecteur Opus neuf par dépêche (D6, D7). Il reçoit :
- les images de `aveugle/D6/` ou `aveugle/D7/` ;
- `../pilote/K1v2.1/K1-entrees.tsv` et `../pilote/K1-REGLES.md` ;
- la table K2 (`aveugle/K2/Puebla1.jpg`) ;
- les formes η = a, lz = e, ð = x ;
- les règles 1-3 et 7 d'AVENANT-3, recopiées dans sa consigne.

**Interdits aux lecteurs :**
- `../pilote/` (hors K1v2.1/ et K1-REGLES.md), `temoins-lot2/`, `non-masque/` ;
- `SEGMENTATION*`, `../BASE-ECARTS.tsv`, `../pr/`, `../INVENTAIRE-*`, `../NOTE-DANIEL.md`, `../HANDOFF.md` ;
- les images PARES hors `aveugle/D6`, `D7` et `K2` ;
- BHO/CSP, cyphersolver, Cryptiana (texte), toute recherche web sur ces dépêches.

**K2 inadaptée.** Si K2 ne donne pas d'espagnol sur une portion à signes (attendu possible pour D6 img02), le lecteur la déclare « clé inadaptée » avant tout gel. La portion est alors exclue des taux, et l'exclusion est rapportée.

**Sorties de L1** dans `D6/` ou `D7/` :
- `transcription.tsv` (colonnes : image ligne n forme_vue ligature type valeur statut remarque) ;
- `lecture.txt` ;
- `doutes.tsv` (≤ 40, recadrages en chemins relatifs `work/lot2/Dx/...`) ;
- `NOTES.md`.

## 4. Contrôles avant gel (AVENANT-3)
1. `tools/coherence.py` (gelé ici, graine 20261129) est passé sur chaque dépêche. Il produit :
   - `transcription-controlee.tsv`, qui seule sert à la mesure ;
   - `coherence.log` ;
   - `echantillon-L2.tsv` : 20 nombres « sûrs » à ligature, tirés avec la graine fixée.
2. **L2.** Un second lecteur Opus neuf par dépêche reçoit les recadrages :
   - des doutes (≤ 40), avec leurs options, sans le choix de L1 ;
   - des 20 nombres de l'échantillon, en forme seule, sans valeur ni candidats.
   Il note pour chaque nombre de l'échantillon le compte des jambages (r / ır / mr) et la valeur.
   Si plus de 2 sur 20 divergent de L1, tous les nombres « sûrs » à ligature de la dépêche passent en {probable}.
   L'arbitrage des doutes suit AVENANT-2 (valeur qui donne une entrée existante de K1v2.1, sinon N).
3. FREEZE 3 réunit :
   - ce fichier et `tools/coherence.py` ;
   - les sorties de L1, du contrôle et de L2 ;
   - les arbitrages ;
   - un manifeste SHA-256.
   Il est envoyé à ✉. Aucun témoin du lot 2 (`temoins-lot2/`, BHO) n'est ouvert avant que ✉ ait posté l'empreinte sur #1023.

## 5. Mesure (après empreinte)
Mêmes classes et règles que le PREREG (L/O/A/C ; T à part, jamais additionné ; N non imputé ; gravité 1-3), avec un intervalle de Wilson à 95 %.

Taux rapportés séparément :
- W-B (D6 img 1 + D7) ;
- W-E (D6 + D7, parties de Bergenroth) ;
- W-R (D6 img 3) ;
- signes (K2) et nombres (K1).

Seuil : ≥ 300 mots sûrs pour le lot.
- S'il n'est pas atteint, les résultats sont rapportés quand même, avec leurs intervalles et la mention.
- Aucune dépêche n'est ajoutée après l'ouverture d'un témoin.

Résultats en lot séparé de D1-D3 et de D4/D5. Un cumul est donné à titre indicatif seulement.
