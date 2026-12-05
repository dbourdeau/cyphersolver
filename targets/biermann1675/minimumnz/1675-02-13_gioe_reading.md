# Biermann to Marcus Gioë (England), Copenhagen 13 February 1675: cipher passages

Contributed by minimumnz (issue #1296), working with two independent OpenAI Codex sessions. Recounted and set in the
folder's marks at the maintainer review of round 11 (5 Dec 2026, an AI agent for Daniel Bourdeau, not a person).

Source: Rigsarkivet, TKUA Almindelig del, Conrad Biermanns kopibog 1675 (S-1418), p. 51v, Arkivalieronline scan 56
(left); the heading is on p. 51, scan 55 (right). Key: TKUA "Chiffer" 1670-1709, image 55, as transcribed in
`dudout/key_K55.tsv` and its additions, unchanged. Transcription: `1675-02-13_gioe_transcription.txt`; mechanical
decipherment: `1675-02-13_gioe_decryption.txt` (`python decode.py ../minimumnz/1675-02-13_gioe_transcription.txt` in
`dudout/`); English translation: `1675-02-13_gioe_translation.md`.

## Reading

Marks: `[?word]` a word that holds a group with no value (365) or a value the sheet does not carry with certainty
(279, *Svenske ?*); `[?in]` the prefix of *infailliblement*, whose end is written in clear and whose first letters
the cipher does not give as written. Cipher words are in bold; the clear words (the greeting, the clear phrases written
among the groups and the other paragraphs) are not measured. Accents, apostrophes, capitals and word division are added
and not marked word by word. The signs written alike for r, t and a, and for l and t (`dag`), are settled by the word
they stand in.

À Monsieur Gioë en Angleterre, du 13 de février 1675.

Monsieur, Sa Majesté a eu beaucoup de satisfaction de voir par votre relation du 2 de ce mois le penchant que l'on
témoigne présentement en Angleterre pour ses intérêts, et on peut dire avec vérité qu'on lui rend justice en cela,
puisque peut-être jamais prince n'a eu plus d'affection pour un autre que Sa Majesté n'en a pour le roi de la Grande
Bretagne, aussi bien que pour toute la nation. Je vous dois néanmoins dire, Monsieur, que **les [?Suédois, 279] se
[365?] estre tellement asseurez d'Angleterre qu'ils croyent d'en tirer [?in]**failliblement **de l'assistence en cas de
besoin**.

J'ai déjà eu l'honneur de vous faire savoir les principaux points de la proposition que M. le comte Niels Brahe a faite
ici, au-delà de quoi vous pouvez être très certain qu'il n'a encore rien mis en avant jusqu'ici, rejetant tout ce qui
**doit estre réel sur Terlon**, et tout le reste ne consistant qu'en **paroles, ce que néantmoins vous ménagerez**, s'il
vous plaît. Le roi son maître fait cependant avancer beaucoup de troupes et d'artillerie du côté de Norvège, où il fait
élargir les chemins et établir de grands magasins, ce qui ne s'accorde guère avec les protestations que son ministre
fait ici.

Monseigneur le grand chancelier m'a commandé de vous faire savoir, sur le désir que vous témoignez de venir faire un
tour au pays, qu'il n'estime pas à propos d'en parler à Sa Majesté dans ces conjonctures où votre présence devient de
plus en plus nécessaire à la cour où vous êtes, mais dès que le temps se rendrait plus favorable pour votre dessein, il
ne manquerait pas de vous procurer la permission que vous demandez. Je ne doute point que M. Guldensparre ne vous ait
mandé l'arrivée des canons que Sa Majesté a vus aujourd'hui et les a trouvés fort beaux. Je suis.

## Measure

- Cipher groups: 90 in two passages (11 lines); the decoder gives a value to 89 (its own count of 101 tokens includes
  the eleven line labels). The one without a value is `365?` (363 possible; neither is on the sheet as transcribed).
- Cipher words: 30 (counted again at the review; the apostrophized forms one word, the clear phrases left out;
  *infailliblement* one word, half of it clear). Holes, three: [?Suédois, 279] (the sheet as transcribed reads
  *Svenske ?* in Dudout's table and *Traktat? / Vertrag?* in the folder's `key.tsv`; the sense is from the Høeg
  letters), [365?] (one slot) and [?in]failliblement. 27 are sure: **27 of 30 = 0.900**, read in part. The
  contributor counted the same.
- Group 112 *Terlon* and 214 *Angleterre* are on the sheet. The sign after 341 (*en cas*), the double-loop z of
  *asseurez* and *ménagerez*, and the two `601` groups split across *estre* and *réel* were settled on enlarged crops
  by the contributor; not checked on the images here.
- Not checked on the images here; two AI sessions transcribed the scan (the second before seeing the key); no person
  has read the scan.
