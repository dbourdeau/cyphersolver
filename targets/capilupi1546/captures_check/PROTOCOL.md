# Protocole (23/12/2026), écrit avant toute lecture des signes
1. Source : seulement les captures faites à la main par Brice (RECUS-ARCHIVES/estense-telecharge-par-brice/capilupi-1546, SHA-256 dans captures.sha256). Aucune ancienne image.
2. Lecteur : un agent IA, sans clé, sans lecture, sans transcription. Il relève chiffre par chiffre 04r, 05r, 05v, 06r (série 1), puis, si possible, la page de 15 lignes et le folio 107 (série 2). « ? » après un signe douteux, « * » signe illisible, [a/b] hésitation, {..} rature. Chaque série est gelée par SHA-256 AVANT d'ouvrir targets/capilupi1546.
3. Alignement signe par signe avec les transcriptions du commit 5cbe5425dcd ; liste de tous les écarts et de tous les signes marqués douteux d'un côté.
4. Règle de fermeture. Chaque écart passe devant un arbitre (autre agent IA, sans clé), qui reçoit le détail agrandi et pas les deux lectures en présence.
   - Le signe du dossier change seulement si l'arbitre donne, sans doute marqué, la même forme que le relevé neuf.
   - S'il donne la forme du dossier : rien ne change. S'il donne une troisième forme ou un doute : le signe reste, marqué douteux, et le mot qui le contient n'est plus « sûr ».
   - L'effet sur le sens n'est jamais un motif de changement.
5. Clé inchangée. Un trou se ferme seulement si les signs corrigés donnent, par la clé telle quelle, un mot entier sans autre retouche. Un mot sûr dont un signe change et qui ne se lit plus est rouvert.
6. Comptes avant/après avec le barème existant du dossier. « Lu » seulement à 95 % de mots sûrs ; les pages non contrôlées gardent leur état et sont nommées.
7. Limites : avant ce protocole j'ai vu dans git les titres de commits (« 635 -> 650 of 692 sure words », et que 02r porte un « 5 1 » interligné lu suplica), et en miniature 04r haut et 05v. Aucun signe du dossier vu. Tous les lecteurs sont le même modèle d'IA ; aucun contrôle humain.
