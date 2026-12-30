# CRITÈRE, écrit et haché avant tout décodage

- Texte mesuré : copie-A/copie.txt (gelée, GEL-1). Accord avec la copie B : 598/598 nombres.
- Clé : cle_gelee.tsv, key.tsv du dépôt à a163a25c, 23 valeurs, inchangée. 16 et 17 n'y ont pas de valeur.
- Une « suite » = nombres consécutifs sans texte clair entre eux, à travers les fins de ligne. La ponctuation imprimée est ignorée.
- Tout signe hors clé (16, 58, 78, 80, 162, 0, « 1s », « á », « s ») = signe sans valeur, compté au dénominateur. « 14-18 » = deux nombres. AUCUNE coquille n'est corrigée pour la mesure.
- Score : part des signes couverts par des mots portugais (scripts/score2.py), lexique tiré du texte clair OCR du même volume, sans les zones des deux lettres (lignes 9100-9400 et 18900-19200) ni celle du calibrage. Un mot court ne compte que rattaché à un mot plus long.
- Témoins : 200 permutations des 23 lettres de la clé, graine 30122026.
- RÉUSSITE si, sur les deux lettres ensemble : score >= 0,85 ET score >= meilleur témoin + 0,30. Sinon ÉCHEC du critère, dit tel quel. Scores par lettre donnés dans le même passage, à titre descriptif.
- Une seule mesure ; aucun seuil, lexique ou script modifié après.
- Attente dite d'avance (CALIBRAGE2.txt, texte clair seul) : vrai portugais sans faute 0,92-0,98 ; avec 4 % de signes fautifs 0,77-0,90. Une impression fautive peut donc échouer au seuil 0,85 sans que la clé soit en cause.
- Ce qui était connu avant : la clé, vue dans key.tsv, et les nombres, vus sur les pages. held.json et l'ébauche du dépôt n'ont pas été lus. Un premier lexique (score.py) a été remplacé par score2.py au seul vu du calibrage sur texte clair.
