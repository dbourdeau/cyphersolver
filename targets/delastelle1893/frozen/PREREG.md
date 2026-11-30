# PRÉ-ENREGISTREMENT — défi final de Delastelle (1893), phrase 2
Écrit le 2026-11-29, AVANT tout déchiffrement de DEFI_S2. Aucun essai n'a été fait sur S2.
(Seuls tests faits avant gel : exemple travaillé p. 32 et exercice 2, pour vérifier la compréhension de la méthode.)

## Hypothèse
H : S1 et S2 sont chiffrées séparément (chacune depuis son début) avec UN alphabet à 3 chiffres et DEUX tours
(G1 puis G2), identiques pour les deux phrases (« le chiffrage est exactement le même »).

## Récupération de clé (utilise le crib de la phrase 1 — dit explicitement)
Le clair de S1 (DEFI_P1, 111 signes = 111 signes chiffrés) sert de crib. Recherche exhaustive, dans cet ordre :
- Alphabets : (a) p. 28 ; (b) décimation de la série des lettres, D = 2..27, départ = chacun des 27 signes ;
  (c) décimation de la série des nombres, D = 2..27, départ = chacun des 27 nombres.
- Groupements G1, G2 : uniformes 1..111 ; alternés (a,b), a≠b, 1..15 ; cycles de 3 (a,b,c) dans 1..12.
- Méthode : chiffrer P1 avec (alphabet, G1) → intermédiaire ; déchiffrer S1 avec (alphabet, G2) → intermédiaire ;
  une clé est retenue si les deux intermédiaires sont identiques (111/111).
- Repli si rien : alphabet quelconque (27!) reconstruit par contraintes/recherche locale avec groupements
  uniformes ; retenu seulement si reproduction exacte de S1.
- Si plusieurs clés reproduisent S1, toutes sont appliquées à S2 et listées.

## Décodage
Une seule exécution de mesure/decode_s2.py, qui vérifie gel/MANIFEST.sha256 avant de tourner.
Variante de lecture admise et déclarée d'avance : si le texte de S2 ne démarre pas en début de groupe
(chiffrement continu S1+S2), essayer le chiffrement de la chaîne S1+S2 concaténée (215 signes).

## Critère de réussite
1. Clé reproduisant S1 exactement (111/111).
2. S2 déchiffré = français lisible : ≥ 95 % des mots lus par le sens (sûrs + {probables}), sans retouche
   autre que la correction déclarée de coquilles typographiques isolées (chacune listée).
Le texte fait 104 signes (< 300) : seuil 300 car. impossible, à signaler.
Échec si aucune clé ne reproduit S1, ou si S2 ne donne pas de français.
