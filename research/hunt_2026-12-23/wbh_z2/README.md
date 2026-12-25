# wbh_z2: CAW-WBH I.301.8, parts 662/2-9, 666/3, 669/2, 670/1, 672/1

Lane of 23 December 2026. PDFs read from disk, no network. All 1,218 pages were seen on contact sheets; suspects were read at
full size. No catalogue entry cites these parts. **No new cipher system: `ready.json` is empty.**

| Part | PDF pages | Contents |
|---|---|---|
| 662/2 | 1-140 | Direction-finding summaries 1920. Bureau translations pp. 1-2, 25-28. Decrypts of the Wilno organisation, November 1919, pp. 30-38. Extracts of Volunteer Army radiograms pp. 101-104. No raw ciphertext. |
| 662/3 | 1-140 | Direction-finding summaries pp. 1-43. Bureau translations pp. 5-6, 19-20, 44-76. Clear telegrams of the Soviet legation in Warsaw, 1924, pp. 78-140. |
| 662/4-9 | 1-80, 1-100, 1-100, 1-100, 1-100, 1-39 | Clear legation, Rosta and trade telegrams 1924. No ciphertext. |
| 666/3 | 1-104 | OREOL traffic, 28-31 May 1920, many sheets glossed. See below. |
| 669/2 | 1-35 | NATISK, 5-9 August 1920, glossed (1-25). Brussels attaché telegram lists in clear (26-35). |
| 670/1 | 1-140 | Hughes apparatus log of the Polish Military Mission in Riga, 30 December 1920 to 1 September 1921. No cipher. |
| 672/1 | 1-140 | NATISK, 24 July to 11 August 1920, glossed or partly glossed. A digit-pair message of 5 June, pp. 23-27, read in full by the bureau. |

## Best find: eight more receptions of 0CA no. 4 (`attach.json`)

`targets/oreol1920/no4` (28.0% read) was made from 666/2. File 666/3 has receptions by other stations that it does not use:
pp. 4-9, 14-19, 20-25, 26-29, 30, 31-33, 35 and 61-63. They give part R whole with a complete ending, part Q complete, and
a passage between P and Q that the target lacks (transcribed in `attach.json`). Several of the target's gaps are recorded there as illegible
or for want of another copy, so it can be reopened. The receptions were not collated group by group.

**The numeric blocks look like the radio-service code** glossed in 654/2 (values in `wbh_rest/README.md`). In
context: P2 gives '. 3 ком ? 2 3 и 2 4' and R0 '2 . 2 3 и 2 4 . ком'. The unknown group 9685 may be 'бриг' (brigades 23 and
24): an inference. The held values cover 129 of the 454 clean four-digit groups in the target's `codes.tsv` and 34 of 108 in the
new passage, mostly figures, stops and short syllables, so the blocks are still unread. No chance control was run.

Pp. 41-46 are a further OREOL message, 9DG to 0KA no. 21, 30 May 1920, first part only (208 of 352 groups), with no gloss. It is attached, not decoded.

## Cribs: none

The bureau translations were compared by date, number, station and place with the open entries of May-August 1920. No match with
6957, 6964, 6978, 7078, 7079, 12177, or p045 and p094 of `targets/trud1920`. 662/2 p. 1 is no. 27 of 7 August and 12177 is no. 28 of the same
day, but sender and cipher do not agree. The four-digit entries (6975, 6976, 6983, 6986-6990, 6992, 6995-6998) are mostly
unread, so for them only number and date could be compared.
None of the translations is 0CA no. 4.

Translations by page (662/3 unless stated), for later use:
662/2: 1 (53rd Div., Łomża, 7 Aug, nr 27); 2 (53rd Div., Leskowica, 3 Aug, nr 21); 25 (22 Aug, nr 12); 26 (XVI Army, 27 Aug);
27 (1st Cavalry Army, Złoczów, 19 Aug, nr 725); 28 (1st Cavalry Army, 24 Aug, nr 2147).
662/3: 5 (Radziłowo, 31 Jul, nr 188); 6 (10th Div., 31 Jul, nr 143); 19 (XV Army, Białystok, 31 Jul, nr 0578); 20 (10th Div., 1 Aug, nr 144);
44 (21 Sep); 45 (18 Sep); 46 (1st Cavalry Army, 2 Sep, nr 48); 47 (1 Sep); 48 (XII Army, 14 Aug, nr 978); 49-50 (58th Div., 30 Aug, nrs 183-184);
51 (Pińsk, 22 Aug, nr 120); 52-53 (53rd Div., 30 Jul, nr 014); 54 (10th Div., 30 Jul, nr 143); 55 (4th Div., 26 Jul, nr 24); 56 (XII Army, 19 Jul);
57 (TRUD, XII Army, 16 Jul, nr 1055); 58 (58th Div., 14 Jul, nr 377); 59 (XV Army, 15 Jul); 60 (IV Army, 13 Jul); 61 (Budy, 7-8 Jul, nr 881);
62 (IV Army, Disna, 5 Jul, nr 0656); 63 and 65 (nr 517/op); 64 (13th Div., 1 Jul, nr 1136); 66 (53rd Div., 23 Jun, nr 785); 67 (19 Jun, nr 768);
68 (XV Army, 16 Jun, no. 01221?); 69 (Witebsk, 15 Jun, no. 01207); 70-71 (11 Jun, nos. 1605, 01151); 72 (9 Jun, no. 1138); 73 (10 Jun);
74 (7 Jun, no. 733); 75 (XV Army, 26 May, no. 01055); 76 (24 May, nr 077/op).

## Keys

- **REWOLUCJA, new coordinates** (662/3 p. 48, XII Army, 14 August 1920): line 3726941508, column 2358410769. The table's cells
  are not given. Not tested on any message.
- **The digit-pair message of 5 June 1920** (672/1 pp. 23-27): 19 values from the gloss, which runs to the end on p. 24 (`held.json`). NATISK fails at all 100
  shifts; no other pair table was tried.
- Radio-service values on 6983, 6987, 6988 and 6992: already tried in `wbh_x4`. The sheets were looked at again; nothing
  added. The visible groups of 7079 gave no reading with the NATISK table (a quick test of ten groups).

## Not checked

- Kaspij, Sevastopol, Karabin, Kwadrat, Kawalerja, Rossia, Sixteenth Army and ATH keys: not run, since no unattributed ciphertext was found.
- OREOL and NATISK sheets without gloss in 666/3 and 672/1: attributed by form, neighbours and date, not decoded.
- 666/3 pp. 57-59 and 64-65 against no. 15 and no. 16 of `targets/oreol1920`.
- The glossed OREOL sheets of 666/3 against the target's `glosses.tsv`: a possible source of missing table values.
- No prior-art search: no record was staged.

## Left

Reopen `targets/oreol1920` with 666/3: collate the receptions of no. 4, add the glosses to the table, decode no. 21.
Then use no. 4 to extend the radio-service code and retry 6988.

## Second reader, 23 Dec 2026

No record is due. The message of 5 June is fully glossed; the lane had missed the gloss on p. 24. The attachments were opened at 1,000-1,300 px and hold (`verified.json`).
