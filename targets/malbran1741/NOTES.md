# malbran1741: Malbran de La Noue (Ratisbon) to the comte de Sade, 17 April 1741: partial key rebuilt from the decipherment of the time

Status: already deciphered at the time (interlinear), so the text is not new; our part is the transcription, a partial key of
141 numbers and its consistency test. No write-up page yet.

Contributed by Brice Dudout, with Claude agents. No person has checked the figures on the image.

## Document

Centre des Archives diplomatiques de Nantes, 1AE/164, views 5-6 of 36:
<https://archivesdiplomatiques.diplomatie.gouv.fr/ark:/14366/m0klvncwqs9b>. Denis Malbran de La Noue, French minister at the Diet of
the Empire, to Jean-Baptiste, comte de Sade, minister to the Elector of Cologne. Nineteen lines in figures, 188 groups, 142 different, from
5 to 843; the start and the end of the letter are in clear. Above each line of figures stands its decipherment.

## What it says

Sade's letters of credence have become almost public at Ratisbon. In cipher: they hold nothing that Vienna could fairly complain of,
but it is dangerous that such a paper left the Elector's chancery without Sade's knowledge, since it suggests that Austria keeps partisans there and
hopes to win the Elector over. Malbran and the Bavarian minister, baron de "Vuetzele" (spelling of the letter), are looking for the person responsible.
See `reading.md` and `translation.md`.

## Key

`key.tsv`: words, syllables and letters, no alphabetical order seen, several numbers for common words (de 22, 213, 295; la 52, 119,
231; se 208, 296; que 63, 560). `alignment.txt` gives the cut, group by group. Grades:

- **confirmed** (35): two uses or more, same value each time;
- **single** (61): one use, limits fixed by words or by confirmed neighbours: probable;
- **boundary** (45): one use, and the limit with a neighbour is our choice (su/mer or sum/er): probable, the letters may shift;
- **open** (1): 643, used twice (before "Monsieur le Baron", before "cette piece"), no letters of the text left for it; perhaps a null.

The figures correct the decipherment in two places. The decipherer wrote "et que la même l'entretient"; the figures have 818 (ce, as in
"pie-ce") before 231 (la): "et que cela même l'entretient". He wrote "puisse raisonnablement faire un grief"; the figures have 296
(se, as in "con-se-quence") before "faire": "se faire un grief". He also ended line 9 with a stray "te" where the word "preste" starts.

## Test

Plan written and hashed before any alignment was computed (`controls/PROTOCOL-malbran1741.md`); some repeats had been noticed by eye while copying,
so it is a check of consistency, not a blind test. A program cuts the clear text into 188 pieces in order and counts the uses of
repeated groups that agree. Real order: 40 of 82. The same groups shuffled, 200 times: 24 at most, 13.0 on average. Pass.

The alignment kept here was then finished by hand, starting from the program's: all 82 uses of the 36 repeated groups agree,
643 apart, and the pieces put end to end give the clear text back but for one l of "college" (`controls/check_malbran.py`). This last count was reached by looking for
agreement and is not a test. There is no held-out text: the key has not been tried on another letter.

## Transcription

Two AI readers copied figures and clear text without seeing each other's copy: no firm figure differs. Both worked from the same screen
captures of the archive's viewer, so a fault of the captures would escape both.

## Prior work

Not found in this repository, nor among its tables (96 values compared: at most 2 agree with any table), nor in Tomokiyo's list of French ciphers of the
18th and 19th centuries; his Puisieulx code of 1748 has other numbers for "de". The archive's notice says that Maurice Lever, who
published the Sade family papers, printed none of the 16 letters of 1AE/164. DECODE was not searched by shelfmark.

## Remaining gaps

- 643 has no value. Blocker: open codes; one more glossed letter would settle it.
- The 45 boundary values. Same blocker.

## Escalation

- Views 1-36 were leafed through in an earlier session: no other cipher seen, views 13-36 at small size only.
- Other letters in this code: the ministry's Correspondance politique for the Diet and for Cologne, 1741 (La Courneuve). Not tried.

## Transcription doubts

- 671 (line 16) - read: 671; checked: image, second copy; pale, at the edge.
- 271 (line 14), 755 (line 12) - read: as given; checked: image, second copy; stained; 755 = le agrees with its other use.
