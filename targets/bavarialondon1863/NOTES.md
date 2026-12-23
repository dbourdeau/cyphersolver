# Bavarian telegraph code, London legation, 1863 (BayHStA, Gesandtschaft London 349): partial key rebuilt from the glosses of the time

Status: **already solved at the time**: the legation wrote the clear text between the lines of all three telegrams. New here are the transcription and a **partial key rebuilt from those glosses**. No new reading is claimed; no write-up.

Contributed by Brice Dudout, with Claude agents. No person has checked the transcription or the key against the images.

## Documents

Three telegrams from Baron Schrenck, minister at Munich, to the Bavarian legation in London, on forms of the Submarine Telegraph Company, in the legation's political correspondence of 1863 (Bayerisches Hauptstaatsarchiv, Gesandtschaft London 349, 468 images looked through; no other cipher seen).

| Id | Image | Date | Groups | Distinct | Clear text of the time |
|---|---|---|---|---|---|
| l070 | 70 | 19 Feb 1863 | 62 (same count on the form) | 56 | two groups without a gloss |
| l146 | 146 | 15 Mar 1863 | 68 (same count on the form) | 58 | two glosses doubtful |
| l156 | 156 | 27 Mar 1863 | 35 (no count on the form) | 34 | complete |

The subject is the Greek throne after the fall of King Otto in October 1862: the rights of the Bavarian dynasty, and rumours about "Monsieur Elliot", probably Henry Elliot, the British envoy sent to Greece. French texts and English translations are in `reading/`.

## System

A code of four-figure groups (2031-4789 seen) for French words, parts of words, single letters and a few phrases (*j'ai reçu*, *les bons*). Common words have more than one group: *de* 4377 and 3689, *du* 3267 and 4285, *la* 3069 and 2273, *des* 3543 and 3839, *e* 2446, 3124 and 3413. No alphabetical order was found: four rank tests on the 117 values (by number, hundred, last two figures, last figure) give |tau| up to 0.054, p from 0.43 to 0.83.

## Key

`key.tsv`: group, value, number of attestations, positions (piece:line.position), grade, note. **It is a reconstruction from the glosses, not the code book, and it covers only the 122 groups seen in these three telegrams.**

| Grade | Groups | Meaning |
|---|---|---|
| sure | 82 | the two readers agree at a place where the second had no doubt, or the value is seen at two or more places |
| probable | 35 | seen once; the second reader had a doubt, or the two differed and the enlarged image settled it |
| doubtful | 2 | 3807 *aussi?*, 3855 *par?*: the gloss cannot be read with certainty |
| none | 3 | 2670 and 4760 have no gloss; 3644 has only a horizontal bar above it |

Since the key comes from the glosses, `decryption/` gives the same text back. That is no test of the key; no held-out test was possible with three telegrams.

2670 and 4760 stand for names. The sense ("the restoration of King ...", "Prince ..., son of Prince Luitpold") suggests King Otto and his nephew Ludwig. **This is an inference from the context; it is not in the key.**

### Not the code of the Vienna legation

The code of the Bavarian legation at Vienna (target `bavariatelegraph1863`, pull request #3053) is another table. With its 489 values, 18 London groups are covered and **0 of 18** agree; the best of 2000 permuted keys reaches 0.222. A constant shift between the two tables was tried as well: at best 6 of 12, against up to 10 for permuted keys, so there is no sign of the same book renumbered. The protocol was hashed before the transcription (local freeze, no outside time stamp). The test used the first reading; with the settled values it is still 0 of 18. Files, in French: `verification/vienna-test/`.

## Transcription

Two readings by separate Claude agents. The files of the first do not record its model. The second reader (claude-sonnet-5-6) had only the three images and did not know the first reading; its file is `verification/reader2.tsv`, with "-" put in empty note cells.

- Groups: **165 of 165** the same.
- Glosses, before any correction: **145 of 165** the same (accents, capitals and punctuation left aside).
- The 20 differences were looked at again on enlarged images by a third agent (claude-opus-5-6), who knew both readings and the sense of the text: 18 settled, 2 left doubtful. `transcription/aligned.tsv` gives both readings, the value kept and the reason for every group.

## Transcription doubts

- 3807 (l146, line 5, sixth group) - read: aussi?; checked: image, second reader; first reader could not read it, second has aussi or nufis; undecided.
- 3855 (l146, line 6, first group) - read: par?; checked: image, second reader; first reader could not read it, second has cert, vert, part or ont; undecided.
- 2832 (l156, line 2, sixth group) - read: russe; checked: image, second reader; end of the gloss unclear (russ, Russel); 4573 "ll" follows.
- 3798 (l156, line 1, fifth group) - read: un; checked: image, second reader; the image can also be read "une".
- 3214 and 3455 (l146, line 4) - read: na, u; checked: image, second reader; second reader has ta, o; the name Ber-na-u is not identified, so the sense does not help.
- 3647 (l146, line 6, fifth group) - read: cour; checked: image, decode; the end of the gloss is struck out.
- 3650 (l070, line 9, first group) - read: 3650; checked: image, second reader; the last figure could be 3 or 8 for the second reader.
- 4760 (l070, line 7, first group) - read: 4760; checked: image, second reader; the last figure could be 8 for the second reader.
- 2513 (l156, line 1, fourth group) - read: 2513; checked: image, second reader; the third figure could be 6 for the second reader.
- the other differences between the readers - read: as in `transcription/aligned.tsv`; checked: image, second reader; reason in the last column.

## Prior work

Searched on 22 December 2026: this repository (catalogue, leads, targets, open and closed pull requests), and the web in four queries. No key, edition or study of these telegrams or of this code was found. DECODE and Cryptiana were searched on the same day for `bavariatelegraph1863` (its NOTES.md, pull request #3053): the archive, the legations, Schrenck and the year 1863 gave nothing on a Bavarian telegraph code (DECODE lists 154 records for "Bavaria", none dated 1863). No separate search was made there for the London volume by name. Not opened: Barbara Jelavich, "Russia, Bavaria and the Greek Revolution of 1862/1863", *Balkan Studies* 1961, which may quote the correspondence.

## Remaining gaps

- 2670 and 4760: no gloss; another telegram in the same code would be needed.
- 3807 and 3855: a better image or the sheet itself would settle them.
- The rest of the code: the volume has clear drafts of telegrams from London to Munich (images 27, 31, 37, 81, 83, 85-86, 132-133, 144-145, 157, 166-167, 173, 195-196). If their enciphered copies survive at Munich, they would extend the key. Shelfmark not found.

## Images

Supplied by Brice Dudout, 1800 pixels wide. They are not in this repository; their conditions of reuse have not been confirmed.
