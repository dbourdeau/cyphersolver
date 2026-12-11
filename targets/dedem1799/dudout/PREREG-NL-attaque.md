# PREREG — attaque de la partie néerlandaise du code de Constantinople (table NL v2) et lecture de R1895
01/12/2026, Claude (Opus). Rédigé et haché AVANT toute nouvelle assignation de valeur (table-NL-v1 et table-346-v1 restent figées).

## 1. Lettre de contrôle (gelée, mise à l'écart)
- **N32** = `INV346-AUTRES/N32-0083-chiffre.txt`, SHA-256 5157153103d62bfc07ae009296101fb691fc48e54544a390ff78395e6b836712 (gel du
  01/12/2026 11:48, vérifié ce jour). Bucarest 20/08/1800, 99 groupes (échantillon p. 1).
- Choix : aucune source de contenu connue pour N32 (inv. 59 non téléchargé ; **je ne téléchargerai ni ne lirai inv. 59 pour N32**
  dans cette session) ; longueur ≈ 300 caractères de clair attendus.
- **À partir de maintenant N32 n'est plus ouvert** jusqu'à la mesure finale. Il ne sert ni aux répétitions inter-lettres ni aux
  cribs. Les valeurs de table-NL-v1 issues autrefois d'observations sur N32 (rares, « by de Porte », « alzo ») restent ce qu'elles sont ;
  aucune valeur nouvelle ne sera justifiée par N32.

## 2. Méthode d'extension (table-NL-v2.tsv)
Sources admises : (a) A5 et son clair (alignement resserré) ; (b) feuille 0239 ; (c) répétitions de groupes entre les lettres NL
**A5, R1895, N24b, XXV, XXIX, N30, 0314** (pas N32) ; (d) cribs de contenu : résumés inv. 58 (XVIII, N° 21, XXV, XXIX) et, s'il s'en
trouve, passages des lettres secrètes sortantes inv. 120-121 ; (e) morphologie néerlandaise (syllabes, flexions, orthographe de la
fin du XVIIIᵉ s. : y = ij, zo, zyn, myn) et la structure du code (homophones, marques, groupes-mots, groupes-syllabes).
**Règle d'admission** : toute valeur NOUVELLE (ou changée par rapport à v1) doit être soutenue par **≥ 2 contextes indépendants**
(deux lettres différentes, ou deux passages non contigus de la même lettre, ou un contexte + une attestation de 0239/clair A5) ; sinon
elle est notée `hypothèse` et n'est **pas** utilisée pour la mesure. Chaque entrée porte ses sources (lettre:ligne:rang + raison).
Les cribs donnent des mots attendus (Bucharest, Porte, Constantinopelen, Kleber, Egypten, Spaansche, Chargé d'affaires, onkosten,
terugkeeren, verzekeringen…), jamais une valeur à eux seuls.

## 3. Lecture de R1895 (R1895/R1895-lecture.md)
Notation : sûr / {probable} / [restitué] / ‹irrésolu› ; traduction française. Taux de lecture = caractères sûrs+probables / caractères
de la lecture (restitués et irrésolus exclus du numérateur ; irrésolu compté 5 caractères par groupe). Règle de Daniel : publication
seulement si ≥ 95 % sur ≥ 300 caractères ; sinon « lecture partielle expliquée », rien à publier ici de toute façon (images privées).

## 4. Mesure finale unique sur N32 (une passe, après gel de table-NL-v2.tsv par SHA-256)
1. **Application mécanique** de v2 (entrées sûr/probable seulement ; `hypothèse` exclue) à N32 par script → `N32-application-v2.txt`,
   non retouché. Mesure M1 : couverture ch+marque v2 vs v1 (rappel, sans critère).
2. **M2 — validation des valeurs nouvelles, à l'aveugle partiel** : le script produit deux versions de N32, (A/B dans un ordre tiré
   au hasard, graine écrite dans un fichier caché non lu avant le jugement) : la vraie, et une version où les valeurs NOUVELLES de v2
   sont permutées au hasard entre groupes nouveaux (les valeurs v1 inchangées dans les deux). Pour chaque occurrence d'un groupe
   nouveau, je note `cohérent` (forme avec ses voisins une syllabe/un mot néerlandais plausible), `neutre` (voisins non couverts) ou
   `incohérent`. Jugements écrits et hachés AVANT de lever l'aveugle.
   **Critère** : vraie version cohérent/(cohérent+incohérent) **≥ 0,70 avec ≥ 8 occurrences non neutres, ET supérieur d'au moins
   0,20 à la version permutée** → extension VALIDÉE. Entre 0,50 et 0,70, ou écart < 0,20 → MITIGÉE. < 0,50 → REJETÉE (sur-ajustement ;
   la lecture de R1895 est alors rétrogradée en hypothèse).
3. **M3 — lisibilité de N32** : part des groupes de N32 inclus dans une suite ≥ 3 groupes lisible comme néerlandais grammatical,
   sans réarranger. Rapport seulement ; LU si ≥ 95 % (non attendu).
Aucune correction de la table après la mesure. Les résultats sont écrits dans `RESULTAT-NL-v2.md`, quels qu'ils soient.

## 5. Autres engagements
- R1895 v2 (9ece957c…) et toutes les transcriptions gelées ne sont pas modifiées. Les écarts de lecture éventuels vont dans un fichier séparé.
- inv. 120-121 : téléchargés vers SPOF_2 (privé, PROVENANCE + SHA256SUMS), lus seulement pour repérer les réponses à XVIII/XXV/XXIX.
- Vérification du n° de N24b sur le scan 0658 (lecture d'image, pas de table).
