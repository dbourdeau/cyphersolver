# PROTOCOLE du lot des onze lettres (table adoptée, sans changement)
Écrit le 24/12/2026 11:57:43 CET par un agent Claude (fil 🔓), après des vues réduites et la découpe en lignes, avant toute nouvelle copie et tout décodage.

## Images
Huit lettres en main : R9607, R9610, R9633, R9636, R9639, R9640, R9647, R9651 (31 fichiers, SHA-256 identiques à sources/SHA256.txt).
**Trois sans image locale : R9638, R9643, R9655.** Aucun téléchargement : elles ne sont pas converties. Le post-scriptum du 13 novembre de R9651 (278r.14-278v.04) est
une seconde copie du texte de R9655 : il est copié et compté à part.

## Ce que l'auteur avait vu
Les vues réduites des 31 images, les en-têtes des anciennes transcriptions, quelques lignes de R9607 et de R9647, les notes du dossier (comptes de l'ancienne table compris). Aucune ligne
nouvelle décodée. Les copistes, arbitres et lecteurs ne voient rien de cela.

## Méthode (celle des lots précédents, sans changement)
1. Deux copies par forme de toutes les lignes, par deux agents neufs (opus), aveugles à la clé, au dépôt, à l'ancienne transcription et l'un à l'autre ; consigne CONSIGNE-COPISTES.md inchangée.
2. Un troisième agent tranche sur l'image les écarts et les signes douteux. Copie finale hachée avant décodage.
3. Décodage par decode_forms.py, avec sign_table_forms.tsv et key_codes.tsv du commit e99ef9e5bbc, **inchangés**. Aucune valeur n'est ajoutée ni modifiée, quel que soit le résultat.
4. Deux lecteurs du sens, aveugles l'un à l'autre, au dépôt et aux anciennes lectures ; CONSIGNE-LECTEUR.md (seule la date de la lettre change).
5. Compte strict par compte_lot_v10.py : sûr = épelé exactement par la clé, sans code « ? » ni signe douteux, lu pareil par les deux lecteurs, sans [?]. Avec et sans noms.

## États (sur le compte noms compris)
95 % de mots sûrs ou plus : lue ; 60 % ou plus : lue en partie ; sinon décodée, pas lue. Jamais remonté après coup.

## fraction_read, règle fixée d'avance
- Chaque lettre comptée remplace son ancien chiffre. R9633, si elle atteint 60 %, entre dans le compte.
- Post-scriptum de R9651 : s'il atteint 60 %, son compte remplace celui de R9655 (même texte, compté une fois).
- **R9647 et R9651 semblent être la même lettre du 8 novembre en deux copies** ; le dossier compte les deux. Si les décodages le confirment (alignement, seuil : 80 % des lettres), la lettre est comptée
  une seule fois, par R9647, comme R9614/R9613 et R9640/R9643 ; le chiffre avec les deux est donné aussi.
- R9640 reste comptée une fois avec R9643.

## Numérotation
Lignes écrites de chaque page, comptées sur l'image. Elle diffère de l'ancienne là où l'ancienne copie saute des lignes (vu à la découpe : R9607 f. 65v, R9647 f. 258v).

## Limites
Même famille d'agents pour les copies, l'arbitrage et la lecture. Aucune personne ne contrôle les signes. Empreinte non publiée d'avance : pas de témoin extérieur.
