# Biermann to Marcus Gioë (England), Copenhagen 30 January 1675: cipher passage

Contributed by minimumnz (issue #1292), working with two independent OpenAI Codex sessions. Recounted and set in the
folder's marks at the maintainer review of round 11 (5 Dec 2026, an AI agent for Daniel Bourdeau, not a person).

Source: Rigsarkivet, TKUA Almindelig del, Conrad Biermanns kopibog 1675 (S-1418), p. 33, Arkivalieronline image 36
(right); the letter ends in clear on p. 33v (image 37). Key: TKUA "Chiffer" 1670-1709, image 55 (`key.tsv`),
unchanged. Transcription: `1675-01-30_gioe_transcription.txt`; mechanical decipherment:
`1675-01-30_gioe_decryption.txt` (`python decode.py minimumnz/1675-01-30_gioe_transcription.txt`); English
translation: `1675-01-30_gioe_translation.md`.

## Reading

Marks: `[?word]` a word that rests on a group with no value on the sheet (123, 273, 419) or on a sign read as a
different letter than the sheet gives (`18` = c where *partie* wants e); the three-word expansion of 123 counts as
three holes each time. Cipher words are in bold; the clear words (the greeting, the clear phrases written among the
groups and the paragraphs before and after) are not measured. Accents, apostrophes, capitals and word division are
added and not marked word by word. The sign written alike for r, t and a (`9`) is settled by the word it stands in.

À Monsieur Gioë en Angleterre, du 30 de janvier 1675.

Monsieur, il y a plusieurs points de votre relation du 12 de ce mois sur lesquels on a fait une mûre réflexion, mais
particulièrement sur celui qui parle du **peu d'apparence qu'il y a que [?le roi d'Angleterre] puisse équiper une
[?flotte] cette année**. Car on avait **un peu été alarmé par** votre relation précédente, où vous avez mandé qu'il
**avait donné des représailles contre les [?Espagnols] dans les Indes occidentales**, et que **pour soutenir cette
résolution, [?le roi d'Angleterre] mettrait une [?partie] de sa [?flotte] en mer l'été qui vient**.

Il y a déjà quelques jours que M. le duc Auguste de Plön et M. de Knesebeck sont arrivés ici de la part de M.
l'électeur de Brandebourg pour demander l'assistance de Sa Majesté contre l'invasion des Suédois dans ses terres,
laquelle il prend absolument pour une rupture ouverte. Je pourrai peut-être vous mander, Monsieur, par le premier
ordinaire la réponse que Sa Majesté leur aura donnée.

Hier se tint la seconde conférence entre Messieurs les commissaires de Sa Majesté et M. l'ambassadeur extraordinaire de
Suède, dans laquelle on lui demanda éclaircissement sur plusieurs points importants de son mémoire qu'il n'avait
touchés qu'en termes fort généraux, et particulièrement sur celui de la médiation dont il demande que Sa Majesté se
veuille charger conjointement avec la Suède, en s'informant de lui s'il ne croyait pas que l'entrée des troupes du roi
son maître dans les États de M. l'électeur de Brandebourg mettrait quelque obstacle à cette entremise commune. De quoi
il n'a pas voulu demeurer d'accord, alléguant que le séjour desdites troupes ne pouvait être pris pour un acte
d'hostilité, puisqu'elles ne faisaient autre chose que d'y prendre leur subsistance. Je suis.

## Measure

- Cipher groups: 134; the decoder gives a value to 129 (96.3%). The five without a value: `123` twice, `419` twice
  and `273`.
- Cipher words: 49 (counted again at the review; the apostrophized forms one word, the clear phrases left out).
  Holes, ten: the two [?le roi d'Angleterre] (123, three words each), the two [?flotte] (419), [?Espagnols] (273) and
  [?partie] (`18` c for e). 39 are sure: **39 of 49 = 0.796**, read in part. The contributor counted the same.
- 123 and 419: `new_values.tsv` has 123 as *l'Angleterre / le Roy d'Angleterre* and 419 as *flotte* from the
  Høeg letter of 9 January; the two uses here fit both. 273 is one digit from 276 *Espagnols* on the sheet and the
  Høeg letter of 9 January has `498 276 366 pi 10` in the same place (*les Espagnols dans*): a copy slip or a
  separate code; it stays a hole. All three are listed as probable in `new_values.tsv`, not adopted.
- The letter confirms the earlier Gioë reading as to the key (K55 reads unchanged); the three groups are the only
  gaps. Not checked on the images here; two AI sessions transcribed the scan (the second before seeing the key); no
  person has read the scan.
