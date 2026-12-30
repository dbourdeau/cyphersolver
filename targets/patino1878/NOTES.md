# patino1878: Bruno Patiño, Morelia, to the Secretary of War, 9 and 10 April 1878 (catalogue 11483) [decoded, not read; no held-out test, key proposed, not validated]

**State: decoded, not read; no held-out test, key proposed, not validated.** This is a key only. 105 values of the code come from one telegram and its decipherment of the time. They cover
29 of 71 numbers in the telegram of 10 April and 8 of 24 in that of 9 April: names and small words, no sentences. No held-out
test was possible. No person has checked the images or the texts.

## The documents

AHSEDENA, Fondo Operaciones Militares, exp. XI/481.4/9920, on Memórica México ([PDF](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9920.pdf), SHA-256 `51c94668f51116acd7c3755711539f36231de2c03974db8091e4fe6757ad6cfc`, downloaded
22 Dec 2026). No image or crop is here: we did not find the reuse licence of the item.

| id | PDF pages | date | role |
|---|---|---|---|
| key source | 4 / 2 | 11 Apr 1878 | cipher telegram / its decipherment of the time |
| 9920-5 | 5-6 | 10 Apr 1878 | 71 numbers, 29 with a value |
| 9920-9 | 9 | 9 Apr 1878 | 24 numbers, 8 with a value |

## The code

| numbers | content | examples |
|---|---|---|
| about 1-319 | letters and syllables, alphabetical | 42 an, 67 ci, 69 co, 106 fa, 112 fu, 192 n, 195 ni, 242 re, 244 ri |
| about 400-6700 | words, alphabetical | 857 caballería, 2817 gente, 4202 oficial, 4920 que, 6200 un |
| 7000s | places, grouped, and persons | 7172 Celaya, 7187 Salvatierra, 7293 Zinapécuaro, 7977 General Ceballos |
| 8300s, 8400s | numbers and days | 8337 cien, 8338 doscientos, 8339 trescientos, 8412 domingo |

A small number with *cs* after a verb gives its ending: 3 present, 9 imperfect, 15 preterite, 27 future (all "he"), 49 *viniera*,
*estallaría*, 52 *reuniría*, 81 *-ando*, 85 *-ado*. *qs qs* marks the plural.

`key.tsv` has the values, `pair_alignment.tsv` the word-by-word alignment, with every number we did **not** take and why.
The names of the ranges are our description of the values found; no code book was seen.

## How far to trust it

One telegram, so most values are met once. The support is the order: in numerical order, the 57 word values between 400 and 6400 are in perfect alphabetical order (every pair; best of 5,000 random orders 0.689), and the 38 syllable values between 30 and 319 in 99.9% of the pairs (best 0.705). The order
did not choose any value, but it helped to leave out three numbers that break it or look like slips (3260 for *este*, 5599 for *era*,
7901 for *recibirían*). With these three put back, 60 values are in order in 99.0% of the pairs. The check was not pre-registered,
and there is no held-out test.

## What the pair and the partial decodes show

- The pair confirms where the clerk of 1878 cut the text: the cipher has *cuñado o concuño* (71 199 30 77 200 69 192 71 199 200), his
  decipherment only *cuñado*. He left a blank for 6631, and pencil lines mark the numbers that gave him trouble (83, 5599, 6631, 7901).
- **Hypothesis of 22 Dec 2026, withdrawn on 26 Dec 2026 (issue #4237):** 8310, 8312, 8314, 8315 as 10, 12, 14, 15. The list of numerals runs 1 to 20 and then 30, 40 ... 100, so 8310 = 1, 8312 = 3,
  8314 = 5, 8315 = 6; Mier y Terán's numbering (8316 = 2, 8322 = 8, 8334 = 20, five higher than here) has clear copies. 5444 (plural) on 10 April is probably *rurales*: it stands after *un oficial de*, and the ministry's reply (p. 6)
  asks who "el oficial de rurales" is.

## The telegram of 10 April with the common word list (issue #4237, 26 Dec 2026)

Joshua Farrow (warrofua), with Anthropic Claude, CC BY 4.0. This code is one numbering of a word list that seven correspondents used; the whole table is in
[ogazon1877](../ogazon1877/NOTES.md) (`key.tsv`, column `P`). With it 43 of the 62 words of 10 April are sure (69%; 41 with the first table, and *aprehendieron* and *reveló* with the second, issue #4252), 13 are probable by their place in the list and the sense, one has a changed figure,
5 are open. Still decoded, not read. The counts were recounted in the review from the posted text. [?x] = probable; [n] = open.

*En [?la] [?madrugada] de ayer fue [?asaltada] la [?hacienda] de [7500] de Queréndaro por gavilla de seis [?malhechores]. Perseguidos, se aprehendieron tres, y comunica prefecto de [7501] que al [3040] a uno de los
[?bandidos] y tomar [?declaración] reveló [?próximo] [?levantamiento] en [7010]. Parece tiene parte General Franco y un oficial de rurales que era en [5187]. [?Suspendida] [?ejecución] [?hasta] [?nuevas] [?declaraciones].*

In English: Before [?dawn] yesterday the [?hacienda] of [7500] at Queréndaro was [?attacked] by a band of six [?criminals]. They were pursued, three were caught, and the prefect of [7501] reports that on [3040] one of the
[?bandits] and taking a [?statement], this revealed a rising [?near] in [7010]. General Franco seems to have a part in it, and an officer of the rural police who was in [5187]. [?Execution] [?suspended] [?until] [?new] [?statements].

`73` in line 1 stands for *la* (173): a changed figure. `5 5 95` is 5595, *ser*. 5444 is *rurales*: the minister's reply asks who "el oficial de rurales" is.

## The telegram of 9 April with the common word list (issue #4252, 26 Dec 2026)

Joshua Farrow, with Anthropic Claude, CC BY 4.0: 15 of 23 words are sure (65%), 6 probable, 2 open. Decoded, not read. The numbers were compared with the scan in the review and agree with `transcription_9920-9.txt`; where the sentences end is a choice.

*Trasmitido á Gral. Jiménez telegrama del día seis. [?Cambio] prefecto de Zitácuaro. Gavillas de [?malhechores] aumentan; [?falta] [?ley] que [532] de una [?manera] franca. [?Preparativos] para el cinco de mayo [8213].*

In English: Your telegram of the sixth passed on to General Jiménez. I am [?changing] the prefect of Zitácuaro. Bands of [?criminals] are growing; a [?law] is [?wanting] that [532] in an open [?manner]. [?Preparations] for the fifth of May [8213].

By the contributor, not seen in the review: the telegram of the 6th (p. 8, in clear) complains of the prefect of Zitácuaro, and the answer of the 10th (p. 10, in clear) asks where the bands are. 8314 is 5 and 8398 is May by counting along the lists.

## Other codes of the same file

Mier y Terán's telegram of 22 April 1878 (PDF p. 16, clear on p. 17) and Flores's of 17 May (p. 30) use codes of the same kind with
other numbers: *que* is 5100 for Mier y Terán, 4920 here; *no* is 4235 there, 4090 here.

## Prior art

Repository, 22 Dec 2026 (main c2583d09dda, open pull requests, issues, contributor branches): nothing on Patiño 1878. Catalogue vetting of
21 Dec 2026: no decipherment of the two telegrams filed, no record in the DECODE dump or in local copies of Cryptiana's unsolved.htm
and GL.htm. **Not searched:** live DECODE, HCPortal, Cryptiana's thematic pages. No claim of priority.

## Transcription doubts

- 10 April, line 1, `95` at the end - read: 95; the blind second transcription prefers 75
- 10 April, line 1, `5 5` - may be 55
- 10 April, line 6, `3040` - overwritten; may be 30 40
- 11 April, `1009` and `1008` both stand for *casa*; both are clear on the page
- 11 April, *Gefatura* ends in 244, which is ri in *Rincon*: a slip, not taken
- decipherment, "Leon": smudged, may begin with S; 7180 falls between Celaya and Salvatierra, which suits León

## Remaining gaps

- 10 April: 19 of 62 words (13 probable, 5 open, 1 changed figure); 9 April: 8 of 23 words (6 probable, 2 open) - blocker: workable; more words from telegrams with clear copies
- 7901, 6631, 5599, 83 in the telegram of 11 April - blocker: workable; Underlined in pencil in 1878; slips of the sender or numbers the clerk could not read.

## Credit

The clerk of 1878 (decipherment on p. 2); Daniel Bourdeau's vetting pass (catalogue entry, which points to the pair); dudout (Brice
Dudout, with Claude agents): transcription; the code values are a proposal, not validated. Joshua Farrow (warrofua, issues #4237 and #4252): the texts of 10 and 9 April with the common word list.

## One more telegram (issue #5383, Tarruck Wheeler (github.com/Tarrucks))

The telegram has no clear copy. The values are those of column P of [ogazon1877](../ogazon1877/NOTES.md) (Joshua Farrow, tox5tox5) and the endings of this folder; 7005 = *Colima* and 7010 = *Guanajuato* follow from the list of states (Tarruck Wheeler). They are in key_11792.tsv. Three nouns stay open: 1493, 282 and 1376, so the text is read in part. 7010 stands in the telegram of 10 April 1878 of this folder, and the ending 6 is *han*.

| page | sender | place, date | clear copy | numbers | cipher words | from the key | from the clear copy | not settled |
|---|---|---|---|---|---|---|---|---|
| [11792 p. 62](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11792.pdf#page=62) | Bruno Patiño | Morelia, 1878-07-15 | none found | 25 | 25 | 22 | 0 | 3 |

Together: 25 numbers, 25 cipher words, 22 from the key, 0 more from the clear copies, 3 not settled.

Files: [reading](reading_11792.md) · [English](translation_11792.md) · [word by word](words_11792.tsv) · [check](decode_11792.py)

Words with a slip (the word, and in brackets what the key gives):

- 11792 p. 62: Not settled: a word (1493 = ?), a word (282 = ?), a word (1376 = ?)

Checks:

- The key was run over all the signs by script (decode_11792.py --check): the counts are in the table.
- Compared with the public scans in the review by an AI agent: 11792 p. 62 (the sheet). They agree.
- No person has checked the images or the texts.
- A short web search on 30 December 2026 found no print of these telegrams. The printed Archivo del General Porfirio Díaz, DECODE and the book of Roberto Narváez (2019) were not searched.

Gaps of these telegrams:

- 11792 p. 62: 3 of 25 words not settled - blocker: no-key-material; no clear copy of the telegram was found in the file, so nothing settles the slips or the numbers without a value.

Credit: Tarruck Wheeler (github.com/Tarrucks), with Claude (Anthropic) (issue #5383): the find, the copies and the readings.
