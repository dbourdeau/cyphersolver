# Comptes du consensus (28/12/2026)
A = 1re lecture (tables v3), B = 2e lecture à l'aveugle. Couches chiffrées seulement (293 positions ; en-têtes en code public exclus). Détail : POSITIONS.tsv ; sortie brute : COMPTES-brut.txt.

## Positions
| code | positions | identiques complets, même clair (niv. 1) | compatibles, même clair (niv. 2) | mêmes chiffres illisibles | désaccords : chiffre / rang décalé / clair seul |
|---|---|---|---|---|---|
| 今密 | 34 | 8 | 9 | 5 | 8 / 3 / 1 |
| 平密 | 165 | 21 | 64 | 31 | 28 / 6 / 15 |
| 備密 | 94 | 56 | 19 | 2 | 15 / 2 / 0 |

Chiffres lus par les deux et égaux : 今密 88/103 (85 %), 平密 289/331 (87 %), 備密 314/337 (93 %). Les 88,4 % et 93,9 % de COMPARAISON.md portent sur les pièces entières, en-têtes publics compris.

## Entrées des tables
| code | niv. 1 : entrées / caractères | niv. 2 : complètes + partielles | caractères distincts niv. 1 + 2 (complets / tous) |
|---|---|---|---|
| 今密 | 8 / 8 | 8 + 1 | 16 / 17 |
| 平密 | 20 / 20 | 21 + 39 | 40 / 69 |
| 備密 | 45 / 43 | 16 + 1 | 56 / 57 |
| total | 73 | 45 + 41 | |

En 平密, 22 des 39 partielles n'ont aucun chiffre lu par les deux : un seul lecteur y a vu quelque chose. Ce n'est pas une confirmation.

## Tables v3 face à la 2e lecture (entrées complètes)
| code | v3 | confirmées | contredites | non vérifiables (B a un ?) | groupes v3 absents du niv. 1 | absents des niv. 1 + 2 |
|---|---|---|---|---|---|---|
| 今密 | 13 | 8 | 4 | 1 | 5 | 4 |
| 平密 | 37 | 20 | 8 | 9 | 17 | 6 |
| 備密 | 54 | 45 | 8 | 1 | 9 | 8 |
| total | 104 | 73 | 20 | 11 | 31 | 18 |

- Contredites, 今密 : 1382 為, 7609 請, 8689 密, 9640 如. 平密 : 0654 征, 0867 蔣, 3172 仁, 5625 故, 6357 日, 8081 馬, 3700 銑, 5216 與. 備密 : 2409 連, 4901 頃, 5047 譯, 5523 原, 5801 勛, 6110 催, 7466 呈, 9845 回.
- 18 contredites par un chiffre, 2 par le clair seul : 3700 (A et B lisent 脫/脱, la copie donne 銑 ; B a 370?) et 5216 (groupe identique ; B lit 丹, la copie donne 與).
- 6357 日 est contredit en p2.7 (B : 6359) mais se reconstitue en p2.8 (?357 / 635?) : il figure donc au niveau 2.
- 32 groupes complets du niveau 2 n'étaient pas complets dans v3.

## Répétitions et conflits
| code | niv. 1 : paires compatibles | niv. 1 + 2 |
|---|---|---|
| 今密 | aucune paire | aucune paire |
| 平密 | 1/1 (max rebattu 0) | 11/17 (max rebattu 2) |
| 備密 | 17/21 (max rebattu 2) | 19/29 (max rebattu 2) |

- Aucun groupe complet ne donne deux caractères, à aucun niveau. Aucun groupe complet n'est commun à deux codes.
- 備密, niveau 1 : 電 = 8235 et 3616, 長 = 7840 et 7469. Les deux lecteurs voient donc deux groupes pour un même caractère. Niveau 2 : 接 1719/6648, 此 1663/7757, 濟 5803/3803. 濟 reste douteux : A n'a que ??03 aux deux endroits.
- 平密, niveaux 1 + 2 : 乘 ?220/9828, 克 3114/3914, 北 182?/5820, 擊 4371/137?, 李 ?327/8329. Homophones, erreurs de lecture ou décalage : non tranché.
- 仁 (3172 ou 3173, trois fois) sort des tables consensus.
