# gomez1910: the cipher of Porfirio Díaz and Miguel V. Gómez, Orizaba, June to November 1910

Status: decoded, not read here; known in clear. UDLAP already publishes the text of every telegram below. New here: the letter
table, which we did not find in this repository, rebuilt from three telegrams glossed at the time and tested on a fourth. Nothing unread is opened by it.

**Table: 72 groups in 24 cells, 56 seen with their letter written under them at the time, 16 extended by the row rule.**
Held-out test on folios 1673-1674: 366 of 379 groups right (0.9657), best of 200 shuffled tables 0.2559. An earlier test, on
4581-4582 with a smaller table, did not reach its criterion; it is reported first below.

[key](key.tsv) · [glossed witnesses](witnesses.tsv) · [word by word](words.tsv) · [sources](sources.tsv) · [hashes](freeze.hash.txt) ·
per telegram, in `texts/`: transcription, key output, reading, clear text of the time

## The documents

Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales, *Archivo Porfirio Díaz, Telegramas 1910*.
Miguel V. Gómez was *jefe político* of Orizaba. Part of each telegram is in cipher, part in clear. No image is copied here; the
record pages are in [sources.tsv](sources.tsv).

| Folio | Date | From | What it is | Use here |
|---|---|---|---|---|
| 4787 | 21 Nov 1910 | Díaz | cipher, letters of the time under the groups | builds the key (35 groups) |
| 4408-4409 | 15 Nov 1910 | Gómez | cipher, letters under the groups | builds the key (114 groups) |
| 4581-4582 | 19 Nov 1910 | Gómez | cipher, letters under the groups | measurement 1, then builds the key (95 groups) |
| 1673-1674 | 11 Jun 1910 | Gómez | cipher, letters of the time over the digits | measurement 2 (380 groups) |
| 1644-1645 | 11 Jun 1910 | Gómez | clear, held to be the same dispatch as 1673 (same office marks) | clear text of measurement 2 |
| 1750 | 13 Jun 1910 | Díaz | cipher, no gloss seen | table applied (77 groups) |
| 2501 | 16 Jul 1910 | Díaz | cipher, no gloss seen | table applied (11 groups) |
| 4190 | probably 21 Nov 1910 | Díaz | cipher, no gloss | table applied (76 groups) |
| 5083 | 25 Nov 1910 | Díaz | cipher, no gloss | table applied (87 groups) |
| 4685 | 20 Nov 1910 | Gómez | clear, with a draft reply | not compared |

The UDLAP record dates 4190 to 2 November. The heading of the sheet ("Mexico 21") and the draft reply dated 21 November on 4685,
which begins with the same words, make 21 November much more likely.

## Prior work

**The text is known.** UDLAP publishes the clear text in the field "Contenido" of each record: 1673 (it stops at "alboroto"), 1644,
1750, 2501, 4190, 5083, 4787, 4408 and 4581. The records do not say where that text comes from.

**The documents in this repository**, looked up by folio number in `catalogue.json`, `research/leads.json`, `research/` and `targets/`
(main at a163a25c346, 29 December 2026), and in the files of PR #5173 and PR #5221:

| Folios | Catalogue | Leads | Targets | PR #5173, #5221 |
|---|---|---|---|---|
| 1673-1674, 1644-1645 | none | none | none | none |
| 1750 | none | none | none | none |
| 2501 | none | none | none | none |
| 4190 | none | none | none | none |
| 5083 | none | none | none | none |
| 4787 | none | none | none | none |
| 4408-4409 | none | none | none | none |
| 4581-4582 | none | none | none | none |
| 4685 | none | none | none | none |

`gomez1920` is another Gómez (General Abundio Gómez). Not checked: DECODE, HCPortal, Cryptiana, and printed work on Mexican ciphers
such as R. Narváez (2019). Other people's branches and pull requests opened after our copy of the repository were not searched for folios 1673, 1644, 1750, 2501 and 4685.

**The three-row form is Andrew Beling's** (`ajbeling`): each letter keeps one units digit and takes three tens digits, set out in
[zuniga1910](../zuniga1910/NOTES.md) (PR #5173) and in the twelve UDLAP 1910 tables of PR #5221. We had read zuniga1910 before
building ours, so it may have guided us to the form. The rows and the letters here are different, and come from the glosses. None of his thirteen
tables is this one: equal letters over the groups in common are 6 of 66 for zuniga1910 and between 0 and 4 for the twelve others
(`compare_tables.py`; a shifted or reordered table would not be noticed).

## How the cipher works

One letter (or *ll*) per two-digit number, with three numbers per letter. The units digit gives the column, the tens digit one of three rows.

| Tens | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1, 6, 7 | g | i | - | a | b | u | h | n | - | o |
| 2, 5, 8 | - | l | f | e | t | r | ll | m | s | j |
| 3, 4, 9 | - | - | q | p | c | v | - | d | y | z |

`key.tsv` gives for every group its letter, whether it is attested by a gloss or extended by the row, and the places. One gloss goes against the
table (82, glossed r once in 4408, where the published text has *fábricas*). In 4408 the group 18 is glossed n, where 17 is expected; 18 has no value here.

**Hypotheses, outside the table and outside every count**, one occurrence each: 72 = x (a gloss in folio 4489j, *proximo*) and 96 = ch (from the
clear text of 1750, *sospechar*; no gloss). Not used in any reading.

## The two measurements, in the order they were made

Both criteria were written and hashed before the test ([freeze.hash.txt](freeze.hash.txt)): S at least 0.85, **and** at least 0.30 above the best of
200 tables with the same cells and shuffled letters. The hashes were kept on our machine; no third party saw them beforehand.
`python control.py --others` replays every figure of this section and of the next.

**Measurement 1, not reached.** Table built from 4787 and 4408-4409 only: 63 groups, rows {1,6,7}, {2,5,8}, {3,4,9}. Held out: 4581-4582, 95 groups, against the
text published by UDLAP. S counted a group only when its letter was right and its word had at most one error.

| | Result | Required | |
|---|---|---|---|
| S | 0.6105 | 0.85 | not reached |
| gap to the best of 200 controls (0.0632) | 0.5474 | 0.30 | reached |

Both were needed, so the test failed. 4190 and 5083, meant to follow a success, were left untouched and their records unopened. Causes, found
afterwards: four groups had no value (92, 32, 86, 89); the record writes "151/4 batallón" where the cipher spells *quince*; three digits were probably miscopied (93, 77, 19 for 95, 71, 10); and the
rule on words set aside 25 right letters. Letter by letter the agreement was 83 of 95. This explains the failure; it does not change it.

**Measurement 2, reached.** The glosses of 4581-4582 were added (q, ll, j), which gives the table of 72 groups. A new criterion, with S counted by letter, was
fixed at 00:43:06 CET on 30 December 2026, before the images and records of 1673-1674 and 1644 were opened. The digits were read twice, both copies were hashed before they were compared (377 of 380 groups identical),
and three differences were settled on the image before any clear text was opened. One group, whose digit is hidden by an overwritten letter, was left out by rule.

| 1673-1674 against 1644 | Result | Required | |
|---|---|---|---|
| S | 0.9657 (366 of 379) | 0.85 | reached |
| gap to the best of 200 controls (0.2559) | 0.7098 | 0.30 | reached |

54 of 67 cipher words agree exactly. With the glossed groups alone, without the 16 extended ones, S is 0.9367 (secondary, no verdict).

The 13 wrong groups, examined afterwards: 5 come from the clear text of 1644, which words the passage differently (*Antirreleccionista*, *esto*, *Ud.*; groups 56, 322, 377-379); 8 come from the cipher as received or from our
copy of it (81, 95, 208, 216, 248, 273, 339, 353).

## The table applied to four other telegrams

Same table, nothing changed. Descriptive, without a criterion.

| Folio | Letters right | Best of 200 controls | Words exact | What fails |
|---|---|---|---|---|
| 1750 | 76 of 77 | 0.2727 | 15 of 16 | group 19 is 96, no value: *sospe[...]ar* |
| 2501 | 11 of 11 | 0.6364 | 2 of 2 | nothing, but far too short to prove anything alone |
| 4190 | 75 of 76 | 0.3421 | 17 of 18 | group 45 gives m where the clear has d (*décimo*) |
| 5083 | 86 of 87 | 0.2989 | 21 of 22 | group 3 gives f where the clear has s (*se*) |

`python decode.py --check` replays the five telegrams: 629 of 631 groups have a value; 112 of 125 cipher words come straight from the key, 12 carry a letter set
from the clear (in brackets), 1 has a hole. For 1673 that is 57 of 67: three words (*antireeleccionista*, *esta*, *usted*) follow the key and differ from the 1644 text.
`docs/_replay.py` prints 126 words because it cuts *sospe[...]ar* in two.

## Limits

- **Partly blind only.** On 1673 the letters of the time are typed over the digits, and both readers knew the table: a doubtful digit may have been drawn towards
  the expected letter. Reading B was made by a copy (a fork) of the agent that made reading A, not by an outside reader. A separate copy made earlier by another agent scores 0.9605.
- Before measurement 2 we had seen, in our own index, two spellings of a name (Gavira, Gavora), a few clear words of 1644, and a pencil note on 1674 with the opening words.
- For 4190 and 5083 the digits were re-read knowing an earlier copy. On 4190 group 9 we read 63 where that copy had 83; with 83 the score is 74 of 76.
- The test compares the table with the published text of the time; it does not show that this text is right everywhere.
- 4685 carries a draft of 4190 and could check its text; it was seen on a thumbnail only and not compared.
- All readings are by AI agents. No person has checked a digit against the images.

## Transcription doubts

- 97? (1673, group 31) - read: d; checked: image, decode; readers differed (92 / 97), settled on an enlargement
- 98? (1673, group 95) - read: y; checked: image, decode; second digit doubtful, 96 would fit *dicha*; left as read
- 88? (1673, group 208) - read: s; checked: image, decode; second digit doubtful, 86 would fit *lleve*; left as read
- 93? (1673, groups 247 and 315) - read: p; checked: image, decode; fits *tiempo* and *pues*
- 71? (1673, group 256) - read: i; checked: image, decode; readers differed (77 / 71), settled on an enlargement
- 84? (1673, group 264) - read: t; checked: image, decode; fits *inutilizar*
- 99? (1673, group 268) - read: z; checked: image, decode; fits *inutilizar*
- 21? (1673, group 348) - read: l; checked: image, decode; fits *resultados*
- ## (1673, group 24) - read: no value; checked: image; second digit under the overwritten letter
- 34? (1750, group 5) - read: c; checked: image, decode; fits *hacen*
- 63? (4190, group 9) - read: a; checked: image, decode; an earlier copy has 83
- 17? (4190, group 30) - read: n; checked: image, decode; second digit overstruck, fits *en*

## Remaining gaps

- cells without a letter (12/62/72, 18/68/78, 20/50/80, 30/40/90, 31/41/91, 36/46/96) - blocker: no-key-material; 72 and 96 have one uncertain occurrence each
- 16 groups extended by the row only - blocker: no-key-material; no gloss seen for them in 4787, 4408-4409 and 4581-4582
- the eight wrong groups of 1673 due to the cipher or our copy - blocker: workable; a reader outside this work should look at the sheet
- 4190 against the draft on 4685 - blocker: workable; the image of 4685 was not opened at full size
- folios 1107, 1616 and 4489j, other cipher telegrams of the pair - blocker: workable; not measured, 1616 and 4489j are incomplete online

## Credit

- Clerks of 1910: the letters written under the groups of 4787, 4408-4409 and 4581-4582, from which the table is rebuilt.
- UDLAP, Sala de Archivos y Colecciones Especiales: the digitised telegrams and the published texts.
- Andrew Beling (`ajbeling`): the three-row form of the UDLAP 1910 letter tables (zuniga1910, PR #5173; PR #5221).
- Brice Dudout, with Claude agents (30 December 2026): transcription of the digits, the table and the two measurements.
