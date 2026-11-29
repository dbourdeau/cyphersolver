# Segmentation lot 2 (PARES 2207766 = PTR 52/44 ; 2207851 = PTR 52/128) — 29/11/2026

## Méthode
- Téléchargement avec `tools/fetch_pares.py` (zoom 10 par défaut, délai par défaut, 18 requêtes, aucun 429, aucun CAPTCHA, aucun compte). Images dans `pares/<id>/NN.jpg` (relatif au dossier SPOF_2 de l'audit), SHA256 dans `pares/SHA256.txt`. Les images d'en-tête de `inventaire/` ont été retéléchargées en pleine page (elles n'étaient que des recadrages).
- Classement d'après de petites vignettes (420 px de haut, texte illisible) : mise en page, écriture, papier. Pour les copies XIXe, recadrage à pleine résolution des seules lignes d'attribution. Pour le chiffré, un recadrage de 2 à 3 lignes par unité (pas de transcription) pour fixer le type.
- Copié dans `aveugle/D6/` (2207766, img01 = PARES 1, img02 = PARES 3) et `aveugle/D7/` (2207851, img01 = PARES 1, img02 = PARES 2) avec `SOURCE.tsv`. Les copies XIXe et « autre » sont dans `temoins-lot2/<id>/` (nom = n° d'image PARES).

## Vu par mégarde (à connaître pour l'aveugle)
- 2207766 img 3 (donc `aveugle/D6/img02.jpg`) : sous le chiffré figure une note manuscrite XIXe en bas de page (« Descifrado… copiado el 6 de … de 1859 por los Sres …) ; elle est visible dans l'image à livrer. Elle ne contient pas de clair du chiffré, mais attribue un déchiffrement à des personnes autres que Bergenroth (je ne l'ai lue que de façon partielle sur la vignette). À masquer par recadrage avant de donner l'image à un lecteur aveugle, ou à accepter en connaissance de cause.
- Toutes les images portent le tampon « PR 52-44 / 52-128 » et le pied PARES : pas de contenu.
- En lisant les attributions, j'ai vu l'en-tête des copies : 2207766 img 5 « Copia de despacho original en cifra de los Reyes Católicos al Doctor de Puebla, su Embajador en Inglaterra, fecha en Almazán a 27 [d'avril 1496] » ; 2207851 img 5 « Copia de carta original en cifra de la Reina Católica al Doctor Puebla, fecha en Laredo a [25 d'août] » ; ces mentions sont des titres, pas du déchiffrement.
- 2207766 img 6 (fin de copie) : j'ai vu les cinq dernières lignes du clair espagnol de la copie (formule de clôture « … al Rey de Inglaterra nuestro hermano. Rúbrica del Rey, rúbrica de la Reyna. Por el Rey y la Reyna al doctor de Puebla ») et 2 lignes de l'image 9 (« …que nos escribiesedes que le parece dello al Rey de Inglaterra nuestro hermano ») en cherchant l'attribution. Une portion du clair a donc été entrevue ; elle ne concerne que la formule finale. Les images de copie ne sont pas dans `aveugle/`.
- Les recadrages de chiffré (2 à 3 lignes) montrent des chiffres romains mêlés de lettres et de quelques signes ; rien n'a été transcrit ni noté.

## Problèmes
- Les vignettes sont dans le dossier de travail partagé (scratchpad), non dans l'audit.
- La distinction « signes non alphabétiques » est grossière : quelques caractères non alphabétiques mêlés aux chiffres romains, pas de système de signes pur.
- Estimations de lignes à ±20 %.
- La copie de 2207766 img 9 est datée de 1867 (formule), celle de img 5 n'en porte pas ; la note de 1859 sur le chiffré (img 3) est à rapprocher de l'inventaire.
