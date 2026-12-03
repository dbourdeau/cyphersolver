# Vérification de la transcription (29/11/2026)

Les quatre fichiers de transcription sont **recopiés sans changement** depuis `../ww2-lombard-vercors/transcriptions/`
(passes du 25/11). `SHA256SUMS` a été vérifié : les quatre empreintes sont OK.

## Contrôle sur l'image
J'ai relu le chiffré sur `mrl-album-4081.jpg` (500 × 655 px), agrandi ×2,6 par `sips`. L'image est rangée dans
`/Volumes/SPOF_2/Archives-Veille-cyber/ww2-pistes-2511/lombard/`. Elle est sous droits : consultation seulement,
jamais republiée. Aucune image n'a été copiée dans ce dossier.

La transcription canonique concorde avec l'image. Les lettres douteuses restent celles déjà notées dans
`chiffre-passe1.txt` (PTTSX, PSRTE, CTORG, ORTTB, ULNTT, et le début de la ligne 65, IOROU, caché par le trait).

Différences avec la transcription de ShadowWolf (commentaire n° 3 chez Schmeh) : WNDAQ, ROAVQ, KNPVS, MNEAS, TOTLE.
Sur l'image, je lis WMDAQ, UOAVQ, MNPVB, MNEAR et TOTLR. Je garde donc la lecture canonique.

## Observations nouvelles (sans calcul sur le chiffre)
1. **Les lettres entre parenthèses sont des variantes de réception en Morse.**
   - P(F) apparaît quatre fois. En Morse, P = ·−−· et F = ··−·.
   - U(A) : U = ··− et A = ·−.
   - L(Z) : L = ·−·· et Z = −−··.
   - Chaque groupe de six signes contient donc une lettre et sa variante.
   - Le corps du chiffré canonique n'a aucun F. Pourtant, le clair tapé porte « EFJE ». Le déchiffreur a donc lu F
     à l'une des quatre positions P(F). Ses fautes de frappe (EFJE, PENRE) reproduisent sans doute des lettres
     reçues.
2. **SGBEZ est hors du texte transposé.**
   - Son Z ne se trouve ni dans le corps du chiffré ni dans le clair.
   - Cela confirme la lecture de Bärtl : SGBEZ est un groupe d'identification.
   - La variante VSGB (SGBEZ inclus dans le texte transposé) est donc la moins probable. L'approche A la teste
     quand même, puisque cela ne coûte rien.
3. **Il manque un groupe.**
   - 13 lignes × 5 + TOTLR + WMDAQ donnent 67 groupes lisibles. Les numéros en marge (5, 10, …, 65, 68) et
     l'en-tête « GR : 68 » en annoncent 68.
   - Le « 325 » noté à la fin vaut 65 × 5 : c'est le corps attendu, sans WMDAQ (au début et à la fin) ni SGBEZ.
   - Le groupe rayé après XDNBT (« MA? », 3 signes) est sans doute la trace du groupe perdu. D'où la variante VGAP :
     5 lettres inconnues aux positions 50 à 54 du corps, soit 325 lettres.
   - La variante V320 (corps de 320 lettres) reste aussi possible.
4. **Les écarts de fréquence ressemblent à des erreurs de Morse.**
   - Écarts chiffré − clair : S +3, Y +1, H +1, N +1, O +1, Q +1, U +1, C −2, et −1 pour D, E, G, M, P, T.
   - Ce sont des confusions à un signe près : C −·−· / Y −·−−, G −−· / Q −−·−, M −− / O −−−, S ··· / H ····.
   - Cela fait une dizaine de lettres reçues fausses. Le modèle d'erreurs de la calibration en tient compte.
