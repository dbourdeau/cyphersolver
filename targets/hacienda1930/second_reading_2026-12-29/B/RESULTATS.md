# Résultats, lecteur B : câbles 17580, 17581, 17582, 17652

Lecteur : agent IA (Claude), 2026-12-29. Aucune personne n'a contrôlé cette lecture.
Critère fixé avant transcription : CRITERE.md, SHA-256 8198985b672c59e695bd1472ff7940ca329007c8d67b832e4b8d1f97018985ce.

## Les deux décomptes

Mots chiffrés par le décalage, code privé à part. Les quatre copies en clair sont des copies du même message
(même date, même destinataire, même signataire, même suite de mots) ; celle de 17580 est rangée sous 17579.

| Câble | Mots chiffrés | (a) Lus strict, clé seule | dont sans aucune lettre douteuse | (b) Lus avec la copie du même message | Absents de la copie | Mots où B et la transcription existante divergent | Strict publié |
|---|---|---|---|---|---|---|---|
| 17580 | 26 (+1 code) | 23 | 19 | 26 | 0 | 8 | 20/27 |
| 17581 | 49 (+1 code) | 38 | 29 | 49 | 0 | 26 | 27/50 |
| 17582 | 24 | 21 | 13 | 24 | 0 | 9 | 17/24 |
| 17652 | 26 | 24 | 19 | 26 | 0 | 15 | 13/26 |
| Total | 125 (+2 code) | 106 | 80 | 125 | 0 | 58 | 77/127 |

Code privé, compté à part : DAPCA (17580, copie : DEUDA PUBLICA) et DAFES (17581, copie : DEUDAS FERROCARRILES
NACIONALES). Le total publié compte chacun comme un mot lu ; avec la même convention, (a) devient 24/27 et 39/50,
(b) 27/27 et 50/50. Le même calcul appliqué aux lettres de la transcription existante redonne exactement
les quatre chiffres publiés (19+1, 26+1, 17, 13) : les décomptes sont comparables.

Le décompte (b) est complet parce que la copie donne tout le passage. Il ne mesure pas ce que la clé lit.

## Par câble

- **17580** : (a) passe de 19 à 23 sur 26 hors code. Non lus : USTED (deux fois) et EN.
- **17581** : (a) passe de 26 à 38 sur 49 hors code. Non lus : CIUDADANO, RELATIVO, EJECUTIVO, JUEGO, DABLES, GOBIERNO,
  CONSTRUYANSE, COOPERACION, BENEFICIO, ESTOS, RUBIO. Cinq d'entre eux (JUEGO, COOPERACION, BENEFICIO, ESTOS, RUBIO) sont
  exacts avec les lettres de la transcription existante. ESTOS et RUBIO tombent sur une seule lettre de remplissage douteuse.
- **17582** : (a) passe de 17 à 21 sur 24. Non lus : FUERZA, PLAN, ASPECTOS. FUERZA et PLAN sont exacts avec la transcription existante.
- **17652** : (a) passe de 13 à 24 sur 26. Non lus : CONOCIMIENTO et PERMITALA, tous deux exacts avec la transcription existante.

Lettres divergentes : 88 sur 866 (12, 38, 17, 21). La copie donne raison à B pour 73, à la transcription existante pour 12,
à aucune des deux pour 3. Détail dans differences_*.tsv, mot par mot dans compte_*.tsv.

## Limites à lire avant d'utiliser le décompte (a)

1. **Ma transcription n'est pas aveugle au sens.** Un décalage de César se déchiffre de tête : je connaissais le mot espagnol
   probable en regardant les lettres empâtées, avant d'écrire chiffre_*.txt. Une partie de l'écart avec le décompte publié
   peut venir de là. La colonne « sans aucune lettre douteuse » est la borne prudente ; elle n'est pas exempte de ce biais.
2. En cas de conflit entre ma lecture visuelle initiale et la lettre attendue, j'ai en général gardé la lecture initiale.
   Je ne l'ai pas fait partout : dans DMWKW (17582) et ETRIX (17580), lus d'abord autrement, j'ai retenu
   les lettres compatibles avec le mot, marquées ?. Sans elles, VEO, CON et ENCARGAME tombent : 17582 à 19/24, 17580 à 22/26.
3. Les découpages de la copie ont été appliqués après coup : CONSTRUYANSE, FUERZA et PERMITALA sont un seul mot.
   Avant ouverture de la copie, decode_*.txt comptait 23/26, 39/50, 21/25 et 25/27. L'alignement n'ajoute aucun mot strict.
4. NOTES.md n'a été lu qu'après la transcription, de peur d'y trouver des mots lus ; les décalages venaient de key.tsv,
   et le tableau de NOTES.md donne les mêmes.
5. CRITERE.md dit « APARTE et les trois groupes » : il n'y a en fait qu'un groupe de code par câble concerné. Fichier laissé tel quel (haché).

## Ce que je n'ai pas pu lire

- 17580 : lettre 1 du 20e groupe, rayée sur la feuille (.RIIV) ; 2e lettre de JWVUC et de JEVUV, indécise entre K, E et W.
- 17581 : ABXWJ, deux lettres en partie sous le pointeur de la souris de la capture ; WRNBR et XNHEN, très empâtés.
- 17582 : MKTWA, 4e lettre sous le pointeur ; LWNCM SHIPI, pâles.
- 17652 : basse résolution ; E, H, R, B et U s'y confondent (FRQHF, HEPLW).
- Agrandir au-delà de 4 fois n'apporte rien : la limite est celle de l'image source.

## Remarque hors décompte

17581 : la transcription existante porte MANIFIESTALE (mot en clair) ; je lis MANIFIESTOLE sur la feuille chiffrée et sur la copie.
