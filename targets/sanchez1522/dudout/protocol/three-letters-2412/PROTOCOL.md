# PROTOCOLE des trois lettres restantes (R9638, R9643, R9655 ; table adoptée, sans changement)
Écrit le 24/12/2026 13:18:39 CET par un agent Claude (fil 🔓), après des vues réduites, avant la découpe en lignes, toute nouvelle copie et tout décodage.

## Images
R9638 : ff. 107r, 107v, 108r (lettre chiffrée du 11 octobre ; la lettre en clair ff. 105r-v et l'adresse f. 106 ne sont pas copiées). R9643 : ff. 189r-191r. R9655 : f. 303r.
Huit fichiers, SHA-256 identiques à ceux de la réception du 24/12/2026.

## Ce que l'auteur avait vu
Les vues réduites, le protocole et les résultats du lot des onze lettres, et des extraits du dossier : en-têtes et anciens comptes des trois lettres (441/722, 703/1 186, 91/146), débuts de leurs
traductions anglaises, passages en clair, notes sur les groupes sans valeur. Aucune ligne nouvelle décodée. Les copistes, arbitres et lecteurs ne voient rien de cela.

## Méthode : celle du lot des onze lettres, sans changement
1. Deux copies par forme de toutes les lignes, par deux agents neufs (opus), aveugles à la clé, au dépôt, à l'ancienne transcription et l'un à l'autre ; CONSIGNE-COPISTES.md inchangée.
2. Un troisième agent tranche sur l'image les écarts et les signes douteux. Copie finale hachée avant décodage.
3. Décodage par decode_forms.py, avec sign_table_forms.tsv et key_codes.tsv du commit 6b760275dc4, **inchangés**. Aucune valeur n'est ajoutée ni modifiée, quel que soit le résultat.
4. Deux lecteurs du sens, aveugles l'un à l'autre, au dépôt et aux anciennes lectures ; CONSIGNE-LECTEUR.md (seule la date de la lettre change).
5. Compte strict par compte_lot_v10.py : sûr = épelé exactement par la clé, sans code « ? » ni signe douteux, lu pareil par les deux lecteurs, sans [?]. Avec et sans noms.

## États (sur le compte noms compris)
95 % de mots sûrs ou plus : lue ; 60 % ou plus : lue en partie ; sinon décodée, pas lue. Jamais remonté après coup.
**Exception : R9638.** Elle avait 61,1 % et a été retirée du compte par la revue de la PR #2838 (note C). Une décision de revue n'est pas levée par nous : l'état reste « decoded, not read »
quel que soit le nouveau chiffre, comme R9616 après #3488. La question est posée aux responsables.

## fraction_read, règle fixée d'avance
- R9655 et le post-scriptum du 13 novembre de R9651 : même texte selon le dossier, compté une seule fois. Le chiffre compté reste celui de R9651, quel que soit celui de R9655.
- R9643 et R9640 : même lettre selon le dossier, comptée une seule fois, par R9640, quel que soit le chiffre de R9643.
- R9638 : hors compte (voir plus haut) ; fraction_read est donnée aussi avec elle.
- Donc fraction_read ne change pas (20 596 / 22 775 = 0,904), sauf si le contrôle des doublons échoue.
- Contrôle des doublons sur les décodages bruts, lettres simples et valeurs, seuil du lot précédent : 80 % des lettres alignées. Les trois lettres sont aussi comparées à toutes les autres lettres
  copiées par forme ; toute paire au-dessus de 80 % est signalée et comptée une fois. Un doublon partiel (un passage) est signalé à part.

## Contrôle annoncé
R9643 contre R9640 et R9655 contre R9651 (13 nov.), par deux_exemplaires.py : signes seuls différents placés face à face, la table donne-t-elle la même lettre ? Cela montre l'équivalence des signes,
pas leur valeur. Rapporté quel que soit le résultat. Aucun mot n'est promu par l'autre exemplaire.

## Limites
Même famille d'agents pour les copies, l'arbitrage et la lecture. Aucune personne ne contrôle les signes. Empreinte non publiée d'avance : pas de témoin extérieur.
