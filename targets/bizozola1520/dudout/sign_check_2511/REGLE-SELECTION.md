# Règle de sélection — planche aveugle « Bizozola, Bologne 1529 » bizozola1520-2511, 25/11/2026

Écrite et hachée (REGLE-SELECTION.sha256) AVANT toute vignette. Lieux choisis sur les fichiers texte seulement : dépôt
de Daniel, targets/bizozola1520/ (codes.txt, texts/f156_reading.md, texts/key.md, doubtful.txt). Lieu = clé de ligne de
codes.txt (vue Gallica _ ligne) + rang du signe dans la ligne, espaces exclus (1er signe de la ligne = r1).
Vues : 246 = f. 156r, 247 = f. 156v, 248 = f. 157r, 249 = f. 157v.

Pièce : Ambrogio Bizozola à Maximilien Sforza, Bologne, 4 nov. 1529, BnF fr. 3034 ff. 156-157 (DECODE R4224).
Images Gallica publiques btv1b90600370 f246-f249 (« Source gallica.bnf.fr / BnF »), pleine résolution par tuiles IIIF
openapi.bnf.fr ; la planche reste privée (Brice seul) jusqu'à intégration. cle-PRIVEE.json sous prive/ sur SPOF_2,
jamais dans la page. Export `reponses-bizozola1520-2511.json` (téléchargé + copié + zone copiable). Noyau :
PLANCHES/_outils/planche_core.py (v2, ordre équilibré), copié tel quel. Graines 2511258 / 1529. PIL déclaré (noyau).

## Pourquoi ces questions et pas doubtful.txt
doubtful.txt (≈ 35 signes : 246_11-12, 247_08, 248_02, 248_04, date 249_09-10) liste des tronçons sans hypothèse de mot ;
une seconde passe à double échelle y a échoué et la date porte des signes absents du reste de la lettre : une planche
de formes n'y fait gagner aucun mot sûr. Le gain de lecture est ailleurs : dans les mots que f156_reading.md marque
[?mot] ou [mot] parce qu'UN signe porte une valeur que la lecture refuse. On demande si ce signe a la forme de son
étiquette ou celle d'un autre signe de la table. Chaque option = un signe différent, à valeur différente ; une réponse
« forme de l'étiquette » laisse tout en l'état.

## Questions (12 : 9 cibles + 3 contrôles cachés) — un signe encadré, libellés « forme 1… », aucune glose

Jeux d'options (exemples : deux lieux sûrs chacun, hors lignes cibles quand c'est possible) :
- X = { `+` croix haute, p : 246_01 r1 « per », 246_04 r1 « passato » ;
        `q` ꝗ, e : 246_05 r10 « molte », 247_11 r6 « Francesco » ;
        `3` ʒ, a/u : 246_04 r2 « passato », 246_13 r2 « fare » }
- G1 = { `g` g à longue boucle, t : 246_05 r9 « molte », 246_13 r8 « molte » ;
         `e` ε, m : 246_05 r6 « molte », 246_13 r5 « molte » ;
         `5` signe en 5, u/v : 246_04 r12 « suoi », 247_03 r16 « questo » }
- G2 = { `f` ʃ, f/s : 246_13 r1 « fare », 247_05 r6 « fratello » ;
         `5` (mêmes exemples que G1) ;
         `z` ʓ, l : 246_05 r8 « molte », 246_04 r23 « lo » }
- G3 = { `o` 11, o : 246_05 r7 « molte », 247_05 r24 « anno » ;
         `d` ɗ, s : 246_04 r3 « passato », 246_13 r18 « stato » ;
         `8` 8, i : 246_04 r9 « li », 247_05 r4 « il » }

Cibles (étiquette de codes.txt → valeur que demande la lecture) :
- A1 246_03 r20, `f` dans « 8fz8o » (de misere [?Iulio]) — G2, réf. `f`. `5` → « Iulio » lu.
- A2 246_07 r29, `g` dans « Jog5J8 » ([roturi]) — G1, réf. `g`. `e` → « romuri » = rumori lu.
- A3 246_12 r20, `+` dans « J+n1o » ([?Discorendo]) — X, réf. `+`. `q` → « (disco)rendo » lu.
- A4 247_01 r31, `o` dans « e3o8e8z » ([?Maximiliano]) — G3, réf. `o`. `d` → « Masimiliano » lu.
- A5 247_02 r10, `+` dans « J+2 » ([?ragione]) — X, réf. `+`. `3` → « ragione » lu.
- A6 247_03 r5, `+` dans « cJ+1o » ([?credo]) — X, réf. `+`. `q` → « credo » lu.
- A7 247_06 r4, `q` dans « J8dqodgo » ([?risposto]) — X, réf. `q`. `+` → « risposto » lu.
- A8 247_06 r26, `3` dans « 353Jnq » ([avarne]) — X, réf. `3`. `q` → « averne » lu.
- A9 247_08 r25, `5` dans « Jog53 » (tronçon douteux, « in questa ultima [...] ») — G1, réf. `5`. `g` → « rotta » lu
  (même mot que 246_06 « Jogg3 » rotta).
Toute autre réponse (forme de l'étiquette, « aucune », « illisible ») → rien ne change ; la troisième forme d'un jeu,
si elle est choisie, est consignée sans changer la lecture (mot non lu, déclaré).

Contrôles cachés (3), réponse connue (étiquette dans un mot sûr), jamais exemples ni cibles, hors lignes des cibles :
- K1 (jeu X) : `+`, 249_02 r4 (« papa »).
- K2 (jeu G1) : `g`, 247_05 r9 (« fratello »).
- K3 (jeu G3) : `d`, 246_16 r18 (« sandro »).
Un contrôle raté → rien n'est intégré ; on en parle avec Brice (sauf défaut de construction démontré, consigné).

Options texte habituelles : « aucune / autre forme », « illisible », « pas un signe » + remarque.

## Contrôle d'absence de sosie (avant envoi, leçon du 25/11 : options « identiques » signalées par Brice)
Sur crops/_contact.jpg : (1) les options d'une même question ont des formes ET des valeurs différentes, deux à deux ;
(2) les deux exemples d'une option sont la même forme ; (3) le signe de chaque contrôle n'a de sosie que dans son option
attendue. Échec → l'exemple fautif est remplacé par le jeton suivant de même étiquette dans un mot sûr (ordre vue,
ligne, rang), consigné en avenant ; si deux formes d'un jeu restent jumelles, la forme hors cible (3ᵉ forme) est
retirée du jeu (avenant), jamais une cible.

## Cadre
Boîte = le signe entier, voisin exclu, repérée par comptage des amas de la ligne puis vérifiée à l'œil sur la bande de
ligne. Cadre impossible (signes soudés, rang ambigu) → la question est retirée, consigné.

## Gain si tout tombe bien
texts/f156_reading.md : ≈ 440 mots, part lue 0,93 (v2_score, trous explicites). 9 mots passent de trou à lu
(Iulio, rumori, discorendo, Maximiliano, ragione, credo, risposto, averne, rotta) → ≈ 0,93 + 9/440 ≈ 0,95 :
la lettre peut atteindre la barre des 95 % (à mesurer au v2_score après intégration, pas promis).

## Copies
work/planche.html (SPOF_2) → _planches-serve/bizozola1520-2511/planche.html et _planches-tel/<NN>-bizozola1520.html.
