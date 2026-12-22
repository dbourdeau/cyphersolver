# Protocole germigny1580, mesure 3 (22/12/2026), ecrit avant l'ouverture de la vue 64
DERNIER ESSAI de ce dossier pour cette cle : aucune quatrieme mesure, quel que soit le resultat. Une contribution (commit local) sera preparee dans tous les cas, l'echec 0,616 cite en premier.
- Echecs anterieurs : mesure 2 (22/12/2026, vue 33) 0,616 pour une barre a 0,85 (diagnostic ligne a ligne apres coup : 0,799) ; mesure 1 (19/12/2026, vue 64 lignes 1-6, cle K1) 0,324.
- Change depuis la mesure 2 :
  1. alignement ligne par ligne au lieu d'un bloc (des notes imprimees coupaient le clair) ;
  2. reference = dechiffre d'epoque au lieu de l'OCR brut de Charriere ;
  3. cle CLE-V3 = CLE-V2 inchangee + 7 signes appris sur la vue 33 (deja utilisee) : P=n, s1=d, pp=est, cc=cc, fx=p, rt=z, hash=qui ;
  4. autre lettre, autre portion ; graine 20261223.
  Barres INCHANGEES : exactitude >= 0,85 ET >= meilleur temoin + 0,30.
- Portion tenue a l'ecart : tous les passages chiffres de la vue 64 (11/2/1580) a partir de la 7e ligne chiffree, jusqu'au bas de la page. Les lignes 1-6 (utilisees le 19/12) sont exclues. Aucune ligne retiree apres coup.
- Contamination declaree : aucune image de la vue 64 vue par cet agent ; il a lu l'ancienne transcription et l'ancien decodage des lignes 1-6, pas le clair. Il connait la cle, donc le sens peut influencer la lecture des signes. Aucun decodage automatique avant gel.
- Transcription : une lecture, V-f64.txt, hachee AVANT tout telechargement ou ouverture du clair.
- Reference : dechiffre d'epoque, vues 72, 73 et 74 (Gallica), entieres, transcrit par un sous-agent qui ne voit ni le chiffre, ni la cle, ni le decodage ; abreviations developpees (vre = vostre, ma.te = maieste, seigr = seigneur), orthographe gardee. A defaut (403, CAPTCHA) : Charriere III corrige d'OCR par un sous-agent, memes regles. Reference hachee avant la mesure.
- Mesure unique : mesure3.py ; 200 cles temoins. Resultat rapporte quel qu'il soit.
- Si reussite : lecture des lettres sans clair (vues 233/237, 282, 314, 432-433), rien publie.
