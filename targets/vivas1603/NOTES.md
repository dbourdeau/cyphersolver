# vivas1603: the Spanish embassy in Genoa to Philip III in the cipher Cp.39, three letters: Juan Vivas, 8 November 1603 (AGS EST,LEG,1432,169), and the Count of Binasco, 11 February 1600 (EST,LEG,1430,169 and 170)

Status: in progress (23 December 2026). One letter is already solved, two are read in part:

| letter | state | strict count |
|---|---|---|
| Vivas, 1432,169 | already solved at the time: the chancery's decipherment is 1432,61 | - |
| Binasco, 1430,169 | read in part | 291 of 379 words (76.8%) |
| Binasco, 1430,170 | read in part | 104 of 144 words (72.2%) |
| Binasco, 1430,55 and 59 (1599), one passage each | already solved at the time: the decipherments are 1430,56 and 60 | - |

The two Binasco letters together: 395 of 523 words (75.5%), under the 80% floor for a finished partial reading. 93 values proposed from context are marked as such in `key.tsv` and do not enter this count; two tests of them were not conclusive, and 81 have never been tested. Everything on these two letters is in `binasco1600/` (`binasco1600/NOTES.md`). Two letters of Philip III to the Count of Fuentes, October 1602, in the same cipher and solved at the time, are in `fuentes1602/`: they test the key again (pass) and check 20 of the proposed values, 15 of them for the first time. Two passages of the Count of Binasco of October and November 1599, also solved at the time, are in `binasco1599/` (Carlos Ortega, issue #6062, 2 January 2027): the key passes again (210 of 215 letters of the second are in its decipherment in the same order), two more proposed values are right, and 25 new values are in a file of their own there. The rest of this file is about the Vivas letter and the key.

## The Vivas letter

**Already solved at the time.** PARES lists the cipher letter as no. 169 and, without linking the two, the chancery's clear copy as no. 61 of the same legajo. The text is theirs; no new reading is claimed. The cipher is one already published: Cp.39 (1595) in Devos's numbering, partly reconstructed by S. Tomokiyo (Cryptiana) and by George Lasry (`targets/sessa1597`). For this letter the folder adds the pairing, the transcriptions, a table of 295 values and one held-out test.

## Documents

| | shelfmark | PARES | images | what it is |
|---|---|---|---|---|
| cipher | AGS EST,LEG,1432,169 | 3578468 | 6 | four pages of cipher, clear ending, signed, "Genova a 8 de Noviembre 1603"; docket: received the 24th, "Descifrada" |
| clear | AGS EST,LEG,1432,61 | 3576849 | 4 | headed "Descifrada", same date; the last pages also carry a summary and a note |

Origen de los datos: Ministerio de Cultura (España), Archivo General de Simancas, PARES. Both records say "Libre reproducción". No image is in this folder.

Catalogue entry 754 lists no. 169 among 58 Genoa items; the entry is not edited here.

## What the letter says

The envoy of the King of England is back in Genoa from Florence and Venice: "Antonio Standen", that is Sir Anthony Standen, sent by James I to Italy in 1603. He carries presents from the Pope to the Queen of England. By his account Rosny ("Roni"), in England for the King of France, offered 6,000 foot and 2,000 horse for war against Spain and the Indies; the Venetians warned James against leaving the States (of the Netherlands); everything depends on winning Secretary Cecil; Henri IV wants his son to marry the Infanta; the Prince of Wales has a Huguenot tutor from La Rochelle. Standen offers to work for peace and for religion. Vivas leaves it to the King's judgement.

These are Standen's claims as Vivas reports them.

## The system

Three-digit groups. Without dots: syllables, roughly in alphabetical order by hundreds (183 con, 246 en, 412 le, 589 que, 941 tra). With two dots: words or word beginnings (300: *Inglaterra*, 473: *rey*, 553: *V. Md.*, 579: *pro*). Signs: r-like sign a, K s, barred 7 e, f o, ff n, barred 4 i. An underlined group seems to double its first consonant (409 la, 409_ lla; 412_ lle; 650_ *ssa* in Lasry's table): seen after the test, not used in it.

`key.tsv` is the one key of this folder, 467 values. Its status column says where each comes from:

- `once`, `attested`: 232 values learned on cipher images 1-2 and frozen before the test (`key_src.txt`).
- `added after test`: 63 more, from the held-out part or, for three, from the published tables.
- `proposed`: 93 from the context of the Binasco letters, not validated; two of them are out of use, one `proposed, in conflict` (337:) and one `proposed, withdrawn` (189).
- `1602, ...`: 79 from the two letters to Fuentes (`fuentes1602/NOTES.md`), 34 of them also in the published tables. The scripts of `binasco1600/` skip them.

`COMPARE-CP39.txt`: of the learned values, 92 of 103 shared with Tomokiyo's table are equal, 68 of 76 shared with Lasry's; most of the others differ by one letter. 141 values are in neither table.

The same cipher is behind the short passage of the count of Binasco, Genoa, 10 April 1597 (BnF es. 336 no. 52) on Tomokiyo's page: 29 of 33 shared values are equal. So it served the Genoa embassy from 1597 at the latest to the end of 1603. On 4 April 1604 Vivas acknowledges two new ciphers, sent with a royal letter of 14 February and received in Genoa on 19 March 1604, and says he will use them as ordered (AGS EST,LEG,1432,148, PARES 3578169; read on screen on 23 December 2026, no second reader). So this table should not be assumed to hold for his letters after March 1604.

It is not the cipher Vivas used from Turin in 1610 (`vivas1610`).

## Test

Rule in `PROTOCOL.md`, hashes in `FREEZE.txt`, result in `MEASURE.txt`. Learned on images 1-2 (636 groups), tested once on images 3-4 (433 groups): coverage 0.801, similarity 0.716, best of 200 shuffled keys 0.295. Bars: 0.70, 0.60, best + 0.20. Pass.

The key was built before the published tables of Cp.39 were consulted; their agreement is a second check.

## Limits

- One AI agent made the transcriptions, the key and the test. No second transcription; no person has checked the signs. Hashes were kept on the contributor's machine only.
- Page 1 of the clear had been seen as a small screenshot before the protocol was written; it belongs to the learning part.
- Conflicts: 479: stands for "Rey de Inglaterra" at 1.1 and "Reyna de Inglaterra" at 2.2; 114: is "carta" at 1.2 (as in Tomokiyo's table) but the clear has "nuestra" at 3.7; 489 is "no" but the clear has "que" at 1.1. Some may be misread digits.
- Groups still open: 750 (3.9), 609 (3.10), and 205: in "gran amistad" (3.23).

## Prior art, 23 December 2026

This repository, its pull requests and issues; Cryptiana `spanish3.htm`, `spanish4.htm`; two web searches. No publication of this letter found. Not consulted: Devos 1950, which describes Cp.39 and may print the table; the articles on Standen's embassy in *British Catholic History* (only the first page is open).

DECODE's public list of records (10,106 entries, metadata only, copy of 23 December 2026), searched for Vivas, Genova/Génova/Genoa, Simancas/AGS, 1432, 1603 and Cp.39: no entry for this letter, its clear copy, Vivas or legajo 1432. Its Simancas entries are of the 16th century, the latest in Genoa being Miguel de Oviedo's of 1571 (record 2698). Images and undated Spanish keys there (for instance 7077 and 7450, dated only 1601-1800) were not compared.

## Erratum

23 December 2026, 02:36 (Paris time), written after the test score was known. `clear_learn.txt` has "havia su amo"; the image (EST,LEG,1432,61, image 1, line 26) has "haria". The file is hashed in `FREEZE.txt` and is left as it is.
The key does not change: the cipher has 336 626 r at 2.8, ha-ri-a, and `key.tsv` already gives 626 = ri, from seven places. The line is in the learning half, so the test score is not affected either. The reading in `binasco1600/`, which uses this table, is not affected.
The error was found by a check of ten lines drawn at random, made against the images by a new agent: no difference on 71 cipher signs, one on 39 words of the clear.

## Files

`cipher.txt`, `clear_learn.txt`, `clear_test.txt`: transcriptions. `learn.py` then `learn2.py`: alignment (the second, with length priors, is the one used; the key was then settled by hand). `score.py`: the measure, reading `key_src.txt`. `published_cp39.txt`: the published values, typed for comparison. `key.tsv`: the key, with a status for each value. `binasco1600/`: the two letters of 1600. `binasco1599/`: the two passages of 1599.
