# Biermann to Gerhard Schröder, Copenhagen 19 January 1675: cipher passage

Contributed by minimumnz (issue #1286), working with OpenAI Codex (two independent sessions). Recounted and set in the
folder's marks at the maintainer review of round 11 (5 Dec 2026, an AI agent for Daniel Bourdeau, not a person).

Source: Rigsarkivet, TKUA Almindelig del, Conrad Biermanns kopibog 1675 (S-1418), p. 22 and 22v, Arkivalieronline
images 25 (right) and 26 (left). Key: TKUA "Chiffer" 1670-1709, image 55 (K55), as transcribed in
`dudout/key_K55.tsv` and its additions, unchanged. Transcription: `1675-01-19_schroeder_transcription.txt`;
mechanical decipherment: `1675-01-19_schroeder_decryption.txt` (`python decode.py ../minimumnz/1675-01-19_schroeder_transcription.txt`
in `dudout/`); English translation: `1675-01-19_schroeder_translation.md`.

The passage is eight cipher lines (82 groups) of one letter; the paragraphs before and after are in clear. The earlier
cipher on image 25 belongs to the Lilienkron letter.

## Reading

Marks: `[?word]` a word that holds a sign or group the key does not give as written, or a letter that is not written
(here: 526 where *me* is wanted; the doubled f and the missing t; *quoon*; *tinndra*); `[123]` a code with no value.
Cipher words are in bold; the words around them are clear French of the copybook (not measured). Accents,
apostrophes, capitals and word division are added and not marked word by word. The sign that is written alike for
r, t and a (`9`) is settled by the word it stands in.

Monsieur, je manquerais de matière pour me donner l'honneur de vous entretenir cette fois, si je ne croyais vous
devoir donner avis d'un courrier que M. le duc de Han[?] nous a derechef envoyé ici. Il arriva avant-hier, mais
comme il ne s'est encore adressé qu'à la reine mère, je n'ai pu savoir jusqu'ici ce qu'il a apporté. Depuis ce que je
vous ai mandé de la négociation de M. l'ambassadeur de Suède, il ne s'est rien passé avec lui.

Je crois néanmoins que **son [?mémoire] qui [?est] [?fort] ample sera demain mis en délibération dans la junta**,
comme vous l'appellez, pour **résoudre ce [?qu'on] lui doit dire à la première conférence qui se [?tiendra] avec
lui**.

M. l'électeur de Brandebourg a écrit au roi pour lui demander du secours contre l'invasion des Suédois, et nous avons
avis qu'il était sur le point d'envoyer ici le duc Auguste de Plön pour le même effet. Je suis avec une passion très
sincère.

## Measure

- Cipher groups: 82, all with a value or alternative in K55 (the decoder's own count of 90 tokens includes the eight
  line labels). The catchword 366 at the foot of p. 22 is repeated at the head of p. 22v and counted once.
- Cipher words: 29 (counted again at the review). Five are holes: [?mémoire] (22.1 `526`, the sheet's *Majesté*, where
  *me* 516 is wanted: a one-digit slip not shown on the image here), [?est] (the t is not written), [?fort] (doubled
  f and the barred X, an addition of the folder's key), [?qu'on] (`591 20 Mbar` gives *quoon*), [?tiendra] (`650 Mbar Pi T`
  gives *tinndra*). 24 are sure: **24 of 29 = 0.828**, read in part. The contributor counted the same.
- The 64 of 82 groups the contributor gives (78.0%) are by groups, not words, and are not the figure used here.
- Not checked on the images here; two AI sessions transcribed the scans (the second before seeing the first); no
  person has read the scan.
