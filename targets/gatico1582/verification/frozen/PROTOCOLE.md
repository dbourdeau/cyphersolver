# Protocole, Gatico 1582 (ecrit avant tout calcul sur le chiffre)
Etat connu : transcription A (gelee) ; seconde transcription aveugle comparee (ecarts : D2 `10`/`16` devant `13`, D3 `20`/`70` devant `25`; A gardee aux deux endroits) ; frequences des groupes de A+B+D vues ; aucune cle, aucun clair connus.
Hypothese : substitution homophone, un nombre a deux chiffres = une lettre ; 100 et 109 = noms, traites comme coupures.
1. PUISSANCE : 10 faux chiffres faits de vrais passages italiens (corpus) avec le meme motif de comptes que l'entrainement ; memes reglages. On note la part de lettres justes.
2. AJUSTEMENT : `train.txt` = lettre du 30/01 seule (A+B). 3 graines ; on garde le meilleur score. Reglages : 10 fils x 6 relances x 1 500 000 iterations.
3. TEMOINS : 20 melanges de l'ordre des nombres de l'entrainement (clair voisin en place), memes reglages. Exige : score reel > les 20.
4. TEST A L'ECART : cle gelee (SHA-256) appliquee UNE fois a `hold.txt` (lettre du 13/02), contre 200 cles aux lettres permutees. Exige : aucune des 200 n'atteint le score reel.
5. Verdict : 3 et 4 passes ET mots italiens suivis = cle proposee, a relire. Sinon : echec, dit tel quel. Une retouche faite apres le test est marquee comme telle et le test ne la couvre pas.
