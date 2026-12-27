# Protocole : billet chiffré, HStAD D 4 487/5, vue 003, page droite (25/12/2026)
Écrit et haché avant tout calcul de déchiffrement.

## Déclarations préalables
- La piste « décalage d'une lettre » figurait dans le brief. En relisant les copies, l'agent principal a reconnu à l'œil,
  AVANT ce protocole, la plupart des mots des quinze lignes, portion tenue à l'écart comprise. La mesure n'est donc
  pas aveugle pour le lecteur. Pour limiter ce biais : la clé est ajustée par programme sur L01-L07 seulement, sans aucune valeur
  donnée à la main, et le critère B ne dépend pas de la référence.
- La référence de L08-L15 a été écrite par le même agent, qui connaissait la piste : elle n'est pas indépendante.
- Gel local seulement (aucun push autorisé) : ne satisfait pas la convention tools/holdout du dépôt (PR #1014).
- Les deux copies ont été faites par deux agents Opus sans hypothèse ni clé, sans se voir ; désaccords arbitrés sur l'image par
  l'agent principal, qui connaissait la piste. Signes arbitrés : L01 4e signe (c|e), L06 c|e, L09 a|x (gardé a), L15 o|a|c (gardé o),
  0/o (0 gardé pour le grand rond isolé), 6|b en L04 et L08.
## Données
transcription.txt, premier choix aux doutes ; traits (~), +, 0 et LL. hors clé ; signes [?] ôtés, [??] = ?.
## Hypothèses (scripts/ajuste.py, L01-L07 seulement, graine 1796)
H1 décalage 0-25 des lettres + chiffres libres ; H2 clé « constantinopolitanus » (Porta, Vigenère, Beaufort, variante ; 20 départs ;
continu ou reprise par ligne) ; H3 substitution simple libre. Classement : log-probabilité moyenne par trigramme (corpus allemand).
H3 a bien plus de paramètres : si H3 dépasse H1 de moins de 0,15, H1 est retenue. Sinon la meilleure des deux.
## Mesure unique (scripts/mesure.py, L08-L15, clé gelée, 200 clés aux valeurs mélangées, graine 1796)
- Critère A : accord en caractères avec la référence >= 0,85 ET >= meilleur témoin + 0,30.
- Critère B : couverture par le lexique ET log-probabilité trigramme au-dessus des 200 témoins.
- Réussi si A et B. Le chiffre 4 n'est pas attesté dans L01-L07 : il reste « ? » et compte comme faute là où il tombe dans l'alignement.
- Portion brûlée après la mesure ; aucune correction rétroactive.
## État
« lu » seulement si >= 95 % des mots sûrs (tronqué) ; probables, restitués et irrésolus ne comptent pas comme sûrs.
