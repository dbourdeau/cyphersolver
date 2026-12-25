# marie1550 : protocole (23/12/2026), figé avant toute transcription
Pièces (BM Besançon, Ms Granvelle 71 ; images prises le 04/11/2026, locales, jamais republiées) :
- K : ff. 97r-98r (vues 196-198), Marie de Hongrie à Renard, 30 mars 1550 (n. st.), chiffre + déchiffrement marginal d'époque.
- H : ff. 102v-103r (vues 206-207), Marie à Renard, 22 avril 1550 (catalogue 11558). Le bas de la vue 207 porte une note
  « Dechiffrement... » aperçue sur une vignette, NON LUE. Elle reste fermée jusqu'à la mesure.
- S : f. 124r (vue 241), Maximilien et Marie, 4 août 1550 (catalogue 11559) ; glose marginale aperçue, non lue. Traitée après, à part.
Règles :
1. Transcrire K, bâtir la clé sur K et sa glose. Geler clé (SHA-256).
2. Transcrire le chiffre de H sans lire la note du bas. Geler. Décoder avec la clé gelée. Geler la sortie.
3. Ouvrir la note, la transcrire, normaliser (minuscules, u=v, i=j=y, sans espaces ni accents).
4. Mesure unique : similarité difflib (autojunk=False) entre décodage lettre à lettre et note, sur les signes conservés.
   Seuil : >= 0,85 et >= meilleur de 2000 clés permutées (valeurs mélangées entre signes) + 0,30.
   La tache d'encre détruit une partie de H (début des dernières lignes de 102v) : la note correspondante est retirée du
   calcul selon les bornes fixées par les lignes chiffrées intactes ; le score brut est donné aussi.
5. Un échec est dit. Déchiffrement d'époque présent => « already solved at the time » ; crédit « transcription » ; clé publiée
   (Pich-Ponce) à citer si c'est la même.
