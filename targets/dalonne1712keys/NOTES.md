# Code tables of Abel Tasien d'Alonne, The Hague, "fourteen cipher keys 1707 to 1712" (Nationaal Archief 1.02.20 inv. 17, scans 60-97)

Status: **key sheets, transcribed; not a cipher text.** Fifteen tables of French and Bavarian diplomatic codes, rebuilt at the time from intercepted letters. This folder gives their numbers and values, as we believe for the first time. One of them, scan 94, is the code of two later groups of Bavarian letters in this repository, [torring1718](../torring1718/NOTES.md) and [torring1721](../torring1721/NOTES.md), and closes most of their gaps: see `../torring1718/contributor_beling/` and `../torring1721/contributor_beling/`.

Andrew Beling (ajbeling), with AI agents, 25 December 2026. No person has checked the copies against the images.

## Who knew these tables before us

- **They were solved in 1707-1712.** Karl de Leeuw found the folder and identified the hand as that of Abel Tasien d'Alonne (1646-1723), private secretary of Grand Pensionary Heinsius: "The Black Chamber in the Dutch Republic during the War of the Spanish Succession and its Aftermath, 1707-1715", *The Historical Journal* 42 (1999), pp. 133-156, again as a chapter of his thesis *Cryptology and statecraft in the Dutch Republic* (Amsterdam 2000, https://dare.uva.nl/id/2d5163aa-e69b-4c90-8624-1bd4b5a04d0d). He describes the sheets, quotes seven of the headings, and gives a few values. He does not print the tables.
- **Scan 94** is, by his account, the code of Rouillé, French envoy at the Bavarian court, in letters of 1707 to Bonnac in Sweden. His details fit the sheet: about 900 numbers in alphabetical order, the first 50 without meaning, 140 *c*, 145 *cause*, 339 *i* or *j*, 340 *ja*, 343 *je*, 361 *intelligence*. William Blencowe solved the same letters in London on his own (British Library, Add MS 61567, ff. 26v-27r, not seen by us). A second copy by d'Alonne is in the Heinsius archive, inv. 2315 (not seen).
- **Scan 61** is the code of Malknecht, secretary of the Elector of Bavaria, with "David van Putten" in Rotterdam, 1711-1712. D'Alonne wrote the solution over the letters (Heinsius archive, inv. 1649 and 1737).
- The others De Leeuw takes to be d'Alonne's compilations from letters solved in Hanover by Neubourg.
- **Tarruck Wheeler** used other scans of the same volume for three targets here: [rumpf1716](../rumpf1716/NOTES.md) (issue 3538), [haersolte1703](../haersolte1703/NOTES.md) (3539), [buys1714](../buys1714/NOTES.md) (3541). The letters of Rossi in the volume are treated in [rossi1715](../rossi1715/NOTES.md).

## How the cipher works

A number stands for a letter, a syllable, a word or a name. On scan 94 the values run through the alphabet with the numbers: 50 *a*, 140 *c*, 204 *de*, 381 *la*, 526 *pour*, 592 *s*. So 291.241.353.305 gives *fl* + *em* + *in* + *g*, Fleming. Scans 60 and 66 have the same kind of order, scans 75 and 93 short runs of it. The other tables have none (two-part codes): 100 *les*, 101 *general*, 102 *convoquer* on scan 71. Some tables put a line over or under a number to give it another value; `^` and `_` in the files.

## What was happening

In the War of the Spanish Succession the Dutch opened letters between the French court, its envoys in Sweden, Poland and at the court of the exiled Elector of Bavaria, and the Elector's own servants. Jaupain, postmaster in Brussels, copied them. The first went to Hanover to be solved; from 1707 d'Alonne worked at them in The Hague (De Leeuw, pp. 144-153). The headings name the people: Le Maire, Le Peletier, Bonnac, Besenval, Maron, Des Alleurs, Pontchartrain, Torcy, Count Solar and his brother Monasterol.

Scans 60 and 61 lie just before the leaf with the title; we count them with the folder because hand, paper and matter are the same.

## The files

- `headings.tsv`: the volume, scan by scan, with the headings as written.
- `tables/scanNNN.tsv`: number, value, how the copies stand, note. Several values are divided by ` | `. *both* = the two copies agree; *settled* = they differed and a third reader, who saw both, decided on the image; *unsure* = still doubtful, mostly words written between two numbers.

| Table | Numbers with a value | Both copies agree | Settled | Unsure |
|---|---|---|---|---|
| scan060 | 433 | 431 | 1 | 1 |
| scan061 | 373 | 359 | 1 | 13 |
| scan064 | 724 | 658 | 46 | 20 |
| scan066 | 488 | 463 | 23 | 2 |
| scan070 | 519 | 508 | 10 | 1 |
| scan071 | 636 | 589 | 32 | 15 |
| scan073 | 690 | 666 | 13 | 11 |
| scan074 | 348 | 337 | 10 | 1 |
| scan075 | 524 | 506 | 12 | 6 |
| scan076 | 253 | 223 | 26 | 4 |
| scan093 | 315 | 307 | 7 | 1 |
| scan094 | 756 | 714 | 28 | 14 |
| scan095left | 58 | 55 | 2 | 1 |
| scan095right | 528 | 486 | 36 | 6 |
| scan096 | 541 | 525 | 16 | 0 |

Each table was copied twice by agents that did not see each other's work; only the 19 names on scan 62 left (`scan062left.tsv`) were copied once. No copyist was told of the letters in `torring1718` and `torring1721`.

## The code of scan 94 lived on in Munich

`check_same_code.py` compares scan 94 with the two keys that Brice Dudout's agents rebuilt from decipherments written over letters of 1718-1722 (names of persons left out):

| Key | Best shift | Same value | Next best shift | Best of 1,000 shuffled tables |
|---|---|---|---|---|
| torring1721 | none | 263 of 317 | 6 | 4 |
| torring1718 | number + 27 | 221 of 260 | 5 | 3 |

So the letters of 1718-1719 and those of 1721-1722 use one and the same list of words, with the numbers moved by 27. The names do not carry over: the persons after 720 are others in 1707. Rouillé wrote from the Elector's court; whether he used a Bavarian code or the Bavarians later used his is not known to us.

**Scan 66 is the same list again.** The sheet "Chiffre du 5. Decemb.r 1713." has the words of scan 94 with every number 50 higher (270 of 443 values equal; next best shift 7, best of 1,000 shuffled tables 4), only the words in *v* stand at the head (89-96) and the numerals one place on. So this list of words was numbered at least three ways: scan 94 (1707, and again in 1721), scan 66 (1713) and the minutes of 1718-1719. Its names are again others, so it adds no person to the Törring letters; it confirms single values, such as 289 *el*, where scan 94 has *elec* (239), and 606 *quoy*. Scans 75 and 93 share some runs only (24 of 252 with the number moved by 64; shuffled 5).

None of the tables opens another number text held in this repository. We tried fourteen of them on every transcription in numbers (318 texts) with a test of the joins between numbers, shuffled tables as control; the two Törring groups were found by comparing keys.

**Leads that this explains.** Catalogue 1789 (The National Archives, SP 87/4, ff. 645-671, letters from Namur, 1712) is, by De Leeuw's note 83, a copy of Malknecht's letters to van Putten: the key is scan 61, and the originals with d'Alonne's solution are in Heinsius inv. 1649 and 1737. Catalogue 11626 (Max Emanuel to Monasterol, Marburg) is another letter of the same circle; no image is online, so nothing could be tried.

## Transcription doubts

- Rows marked *unsure* in the tables (96): not settled by a third look; each has its note.
- Scan 94, 760-898: almost every number is written over; the corrected number is given.
- Scan 94, 694-698: *voye*, *vos*, *vostre*, *voul*, *vous* in both copies. The letters have *vos* at the place of 694 and *vous* (glossed) at 697: d'Alonne's list, or the Munich one, is one number off here.
- Headings: "Bonc.", "Ra", "Bnrpx", "Four=nier", "ma...ire" as they look; the names behind them are De Leeuw's or ours.

## Remaining gaps

- Letters in the codes of scans 60, 64, 66, 70, 71, 73-76, 93, 95 and 96 - blocker: needs-physical-access; the intercepts are in the Heinsius archive (Nationaal Archief 3.01.19) and the British Library; De Leeuw reports those of the Hanover office lost. No image online of the volumes he names was found on 25 December 2026.
- The *unsure* rows - blocker: needs-physical-access; a second copy of the sheet would settle them. For scan 94 there are two: Heinsius inv. 2315 and British Library Add MS 61567.
- Who "Bnrpx" and "Bal." are - blocker: no-key-material; only a letter with its address would tell.

## Sources and rights

Images: Nationaal Archief, The Hague, 1.02.20 (Legatie Turkije), inv. 17, scans from the archive's own viewer, one at a time. No image is copied here. De Leeuw's article was read in the open copy of his thesis.
