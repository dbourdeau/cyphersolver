# Biermann to Gerhard Schröder, Copenhagen 23 January 1675: cipher passage

Contributed by minimumnz (issue #1289), working with OpenAI Codex and a second, blind OpenAI Codex session. Recounted and
set in the folder's marks at the maintainer review of round 11 (5 Dec 2026, an AI agent for Daniel Bourdeau, not a person).

Source: Rigsarkivet, TKUA Almindelig del, Conrad Biermanns kopibog 1675 (S-1418), p. 26 and the opening of p. 26v,
Arkivalieronline images 29 (right) and 30 (left); the heading is on p. 25v. Key: TKUA "Chiffer" 1670-1709, image 55
(`key.tsv`), unchanged. Transcription: `1675-01-23_schroeder_transcription.txt`; mechanical decipherment:
`1675-01-23_schroeder_decryption.txt` (`python decode.py minimumnz/1675-01-23_schroeder_transcription.txt`); English
translation: `1675-01-23_schroeder_translation.md`.

## Reading

Marks: `[?word]` a word that rests on a value the key does not give as written (here 279, and the figure-eight
8 in *intérêts*); `{+x}` a letter or syllable supplied where the cipher has nothing or a digit corrected (*le{+s}*,
*ce{+s}*, *{+du}ché* for the 320 written). Cipher words are in bold; the clear words (the greeting, the clear phrases
written among the groups, and the paragraphs before and after) are not measured. Accents, apostrophes, capitals and
word division are added and not marked word by word. The sign written alike for r, t and a (`9`) is settled by
the word it stands in; the doubled-loop and barred signs are as the contributor read them (see the transcription doubts
in issue #1289).

À Monsieur Schröder, du 23 janvier 1675.

Monsieur, Monseigneur le grand chancelier a lu au roi la lettre que vous m'avez fait l'honneur de m'écrire à votre
départ de Hambourg pour Hanovre, non sans louer la netteté du style dont elle est écrite.

Nous avions déjà eu avis du nouveau traité dont vous faites mention, et ce que l'on apprend ici par l'arrivée du
courrier de Son Altesse y a beaucoup de rapport et **fait assez voir que ce prince est plus attaché que jamais aux
[?intérêts] de la France**, ce qui fait craindre qu'il **ne tombe bientôt dans une guerre ouverte avec le{+s} alliez**,
puisque apparemment ceux-ci **feront** en peu de temps **une diversion dans le {+du}ché de Bremen en faveur de
l'Électeur de Brandebourg**.

Il ne s'est rien passé avec l'ambassadeur de Suède depuis ma précédente, sinon qu'il a rendu hier une visite à
Monseigneur le grand chancelier qui dura près de deux heures, de laquelle il doit être retourné fort satisfait. Mais
bien qu'il ait fait de bouche quelques ouvertures qui ne se trouvent pas dans son mémoire, **on n'y trouve pas encore
ce{+s} grands** et **glorieux avantages que les [?Suédois] ont pris plaisir de publier auparavant**.

Vous aurez déjà su, Monsieur, la résolution qui a été prise en Hollande d'assister puissamment M. l'électeur de
Brandebourg par mer et par terre, et de requérir Sa Majesté de faire la même chose. M. Høeg en a donné avis par cet
ordinaire, et que quelques troupes avaient déjà reçu ordre de marcher. Le duc Auguste de Plön doit être accompagné de
M. de Knesebeck que vous avez vu à Kolding, lequel était déjà arrivé à Hambourg à ce que dit M. Brandt aujourd'hui. Je
suis autant que personne le saurait être.

## Measure

- Cipher groups: 169 (counted once; the contributor's 168 valued groups, 99.4%). The one unvalued group is `320`.
- Cipher words: 57 (counted again at the review; the apostrophized forms one word, group 69 as *l'Électeur de
  Brandebourg*, three words). Holes, five: [?intérêts] (a lone figure-eight, 8 = m on the sheet, r wanted: in the
  folder's `new_values.tsv` already), le{+s} and ce{+s} (the plural s is not written), {+du}ché (320 written where the
  sheet's 370 *du* is wanted: a one-digit correction, a hole under the rule of 19 Nov 2026) and [?Suédois] (279: the
  sheet as transcribed here reads *Traktat? / Vertrag?*, Dudout's table *Suédois (Svenske ?)*; the sense comes from the
  Høeg letters, `new_values.tsv`). 52 are sure: **52 of 57 = 0.912**, read in part. The contributor counted 54 of 57
  with *duché* and *Suédois* as sure; 53 of 57 (0.930) if only the 320 is taken as a hole.
- The contributor adds a Folger newsletter of 17 January 1675 (Newdigate L.c.134) that names the expected diversion
  in the Duchy of Bremen, and the Dutch resolution of 21 January; not checked here.
- Not checked on the images here; two AI sessions transcribed the scans (the second before seeing the first); no
  person has read the scan.
