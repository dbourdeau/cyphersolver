# Critère fixé avant transcription et avant toute mesure (30/12/2026)

## Écart déclaré au brief
Le brief annonçait une lettre en français, sans clair, à lire avec la clé publiée de targets/wessel1771.
Le premier regard sur les pages montre : lettre en polonais mêlé de français, Dresde, 13 mai 1771 ; chaque ligne
chiffrée porte un clair d'époque sous les signes ; le scan 37 ne porte aucun signe. En contrôlant le cadrage des
bandes (une bande avec clair, s35 ligne 14), j'ai aussi VU que les valeurs ne ressemblent pas à la clé publiée
(⊓ à un point sur « o », publié « n »). Ces deux constats précèdent ce critère : le test T1 n'est donc pas aveugle.
La « qualité lexicale du français » est remplacée par l'accord avec le clair d'époque, plus exigeant.

## Données
- Signes : 24 lignes (s35 L01-L15, s36 L01-L09), deux copies A et B par deux sous-agents Opus séparés, sur des
  bandes où le clair est coupé ; ni clé, ni clair, ni langue indiqués. Des restes d'encre du clair dépassent.
- Consensus : signe identique dans A et B (alignement global par ligne) ; tout désaccord ou « ? » devient « ? ».
  Aucun arbitrage avant la mesure.
- Clair : copie G1 (moi) et G2 (troisième sous-agent). Désaccords tranchés sur l'image, listés, gelés AVANT tout décodage.
- Normalisation : minuscules ; j=i ; v=u (sauf w) ; accents français et ś ź ż ć ó ń ramenés à la lettre nue ; ą ę ł
  gardés distincts ; ponctuation retirée. Mesure secondaire, non décisive : ą=a, ę=e, ł=l.

## T1 : clé publiée
targets/wessel1771/prereg/key-frozen.tsv, sur tout le texte. Exactitude contre le clair. Seuil 0,85.

## T2 : clé apprise sur s35, mesurée sur s36 (portion tenue à l'écart)
- Apprentissage : s35 seulement, mots où consensus et clair ont le même nombre de lettres ; valeur = lettre
  majoritaire de chaque signe ; égalité = pas de valeur. Clé gelée par SHA-256 avant la mesure.
- Mesure unique sur s36 L01-L09 : alignement global par ligne (accord +1, désaccord -1, trou -1) ;
  exactitude = lettres identiques / colonnes d'alignement. « ? » et signe sans valeur comptent faux.
- Témoins : 200 permutations des valeurs de la même clé (graine 20261230), même mesure.
- Réussite : exactitude >= 0,85 ET >= meilleur témoin + 0,30. Aucun seuil changé après, aucune seconde mesure.

## Après la mesure (non aveugle, déclaré)
Arbitrage des signes en désaccord sur l'image, puis fiche mot par mot. « Sûr » = tous les signes lus de même par A et B,
décodés par la clé, égaux au clair. Tout signe qui change par arbitrage est compté à part.
