# PREREG R4 — inv. 363 — 4ᵉ lettre tenue à l'écart L0198 — 04/12/2026 (N09, L0109, L0127 brûlées)

Contexte : trois mesures ont échoué (N09 0,614 ; L0109 0,698 ; L0127 0,730 — seuil 0,85). Opus (045-NOTES.md) recommandait
HIGH seul (validation croisée 0,875) ; l'addendum L0127 avait pris HIGH+MED. Brice autorise un passage Fable API après
l'échec documenté d'Opus (OPUS-ESSAI-2.md). Cette 4ᵉ mesure est fixée AVANT le retour de Fable.

## Lettre tenue à l'écart (choisie AVANT toute lecture de sa copie)
**L0198** = chiffre : scan 0198 page droite (en-tête « Gelykheid Vryheid … », lignes de groupes sous l'adresse) puis scan 0199
page gauche (suite du chiffre). Copie d'époque au net : scan 0199 page droite (en-tête « Van den Chargé d'aff. Bourdeaux »)
puis scan 0200 (page gauche, signature). Repérée par vignettes basses (330 px, illisibles) lors de la cartographie ;
les pages de copie ont été vues seulement à cette échelle, aucun mot n'en a été lu. Limites de pages à confirmer à la
transcription (si la copie est introuvable, < 300 caractères, ou ne correspond pas au chiffre : « non concluant »,
aucune substitution sans nouveau PREREG).
Critères de choix : paire chiffre/copie au net non encore utilisée ; jamais transcrite, alignée, ni utilisée en
entraînement (vérifié : aucun fichier du dossier, hors scans.json / PROVENANCE-SHA256.tsv / scans-prio.json, ne la cite) ;
copie attendue ≥ 300 caractères (≈ 1,5 page d'écriture) ; absente du paquet Fable (fable-0412/).
Écartées : 0138R (continuation probable de N° 16/T0135, copie 0139L vide), 0142R/0143L (appartenance incertaine), pages
161-181 (lettres en clair ou paires déjà utilisées).
Son chiffre sera transcrit en double passe aveugle (comme L0127) ; sa copie ne sera transcrite qu'APRÈS le retour de Fable,
la fusion mécanique de sa clé, et le hachage/horodatage de l'addendum de gel de la table.

## Règle de clé (fixée d'avance)
« La clé livrée par Fable, codes classés HIGH (ou "sûr") seulement, fusionnée à la table v3 gelée ; en cas de doublon, Fable
prévaut. »
- Base : TABLE-entrainement-v3.tsv gelée, sha256 c44a843dc47dbd4c42e9b37f976c7b5855968306954db7c5a59d39f6dfcff829 (417 codes),
  intégralement conservée (aucune retouche, y compris pour les codes qu'elle partage avec Fable).
- Ajout : KEY-PROPOSAL de Fable, seules les lignes de confiance HIGH (ou « sûr ») ; MED et LOW ignorés. Pas de choix a posteriori.
- Fusion mécanique par une copie de scripts/fusion_v3_opus.py (sha256 5d2c692cac15574dc660aa1a380fdc213b2ac345e8ef85c481457f411249cdcd)
  ne changeant que les chemins et le filtre de confiance (HIGH seul) ; sortie TABLE-fusion-v3-fable.tsv, hachée avant l'ouverture de la copie.
- Si Fable ne livre pas de clé exploitable (pas de colonne de confiance, HIGH vide) : la mesure porte sur la table v3 seule.

## Métrique et seuils (INCHANGÉS depuis PREREG-L0127)
`/usr/bin/python3 -I scripts/mesure_v3.py TABLE-fusion-v3-fable.tsv transcriptions/L0198-chiffre.txt clairs/L0198-clair.txt 1799 200`
(mesure_v3.py 7f2816ee8afdab5c3cb76d364668268b536cda278b470a4144e6e498b35c974e ; outil.py cc4659d918ea0cd550f76c44788a66519bfb30f5576feaf448a7f22dbaa8c984).
Score = LCS(mots décodés, mots du clair) / nb de mots décodés ; contrôles = 200 permutations des valeurs, graine 1799 ;
normalisation de flexion et assemblage d'affixes comme dans PREREG-L0127 ; clair = corps sans en-tête ni « (get.) Bourdeaux ».
**Validé seulement si score ≥ 0,85 ET score − max(contrôles) ≥ 0,30, avec ≥ 40 mots décodés** ; sinon échec (ou « non
concluant » si < 40 mots décodés ou copie < 300 caractères). Une seule exécution, jamais assouplie ni refaite ; en cas d'échec L0198 est brûlée.

## Lecture visée si validation : 0224R (1/7/1800, sans copie)
Mêmes notations et même règle de Daniel que PREREG-L0127 (95 % de mots sûrs sur ≥ 300 caractères, sinon lecture partielle déclarée).

## Déclaration
Ce fichier est haché et horodaté (freetsa) avant l'envoi du paquet Fable. Aucun fichier de L0198 n'est dans fable-0412/.
