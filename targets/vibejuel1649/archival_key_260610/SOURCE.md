# Peder Vibe's cipher key in the Danish chancery's key register (Rigsarkivet, unit 260610)

Added 22 Dec 2026 by Brice Dudout with AI agents (Claude Opus 5.6). An archival key, set beside the key this target recovered from
the letters. Nothing here changes `../key.tsv`, `../transcription.txt`, `../reading.md` or the figures of the target.

## Where

Copenhagen, Rigsarkivet, TKUA, Almindelig del 3 nr. 112 "Chiffer", Arkivalieronline unit 260610, images 157-161 (ids
48691632-48691636, `https://api.rigsarkivet.dk/ao/v1/images/48691632` and so on). It is part of a bound register of keys that starts
at image 153, whose index lists fifteen holders ("Peder Wibe. p. 9").

| image | page | content |
|---|---|---|
| 157 right | 9 | heading "Peder Wibe."; letter table with three rows of "indices"; places from 33 |
| 158, 159 | 9v-11 | places to 209; "Nomina propria et dignitates" from 210; lands; names to 448 (429 ff. in a second hand) |
| 160 left | 11v | names 449-481, ending 480 "Peder Wibe", 481 "Peder Iuell" |
| 160 right, 161 | 12-13 | heading "Peder Wibes Ziffer"; signs for whole sentences; "Suerigis Riges Raad" (circled letters); last entry, a circled up-and-down arrow = "N. N." |

No image is committed. The archive's conditions of reuse were not confirmed; the images are linked by id only.

## Blind reading, frozen before the comparison

The contributor's main agent knew the recovered alphabet, so it did not transcribe the sheet. A fresh AI agent, given only crops with
neutral file names and told to open nothing else, wrote `table_blind.tsv` (header and three rows) and `lists_blind.tsv` (486 lines:
images 157-159, 160 left, 161 right). By its own report it opened nothing else. The files were hashed (`FROZEN.sha256`) before
`compare.py` was written. The hashes were not posted publicly beforehand. The crops did not show the heading "Peder Wibe" of image
157, but the lists contain names, so the reader could see that this is a Danish key of the time. 62 of the 486 lines are marked
doubtful; none of them is a number used in this target. The sentence signs (images 160 right, 161 left) were not transcribed.

## Letter table (`COMPARISON.txt`)

- 69 of 69 cells and 9 of 9 index numbers agree with `../key.tsv`. No difference.
- Chance: the 69 cells are not independent, since each row is one cyclic shift of the same alphabet. Of the 12,167 possible triples
  of shifts one agrees in all cells; the mean is 3 of 69. The class of each index number is a further agreement on top of that.
- **`key.tsv` goes further than the sheet**: it lists openers 24-39, the sheet has only 24-32, and 33-39 are towns there (33 København,
  35 Helsingør). All 250 openers of the ten letters are within 24-32, so no reading changes. The sheet also has no 32-34 for 1-3 in
  the body; the only body number above 23 in the ten letters is one 33 (image 69, "skuld").

## Is it the key of these letters?

Yes, on these grounds:

1. Holder and correspondent: headed "Peder Wibe" and "Peder Wibes Ziffer"; it has entries for Peder Juel (401, 481) and
   sentence signs on "Peder Juels credit" in Norway and in Denmark.
2. The letter table is identical, and all 22 code numbers of the letters and all 9 counted on register p. 115 have an entry.
3. The circled sign of N. 330 (image 74) is drawn like the last sign of image 161, a circled up-and-down arrow, entered "N. N.".
   Fridericia says of that sign that the key resolves it only as "N N": this is, or is a copy of, the key he used in 1889-92.
4. **A check outside Fridericia's edition.** The entry to Vibe on register p. 115 ends, in clear with two numbers that the filed
   transcription did not take in: "Gen: Königsmarch anholder om breff paa sin liffs tiid at maa blifue 248 udj 328". The sheet has 248
   Gouverneur, 328 Ertzstifft Brehmen. The same news stands in clear in two neighbouring entries of the same date, to Laurs Below
   (p. 114: "Königsmarchs anholdende at maa vare Gouverneur offr Stifft Bremen sin liffs tiid") and just above the entry to Vibe
   (p. 115: "forsichring paa Gouvern: offr Stifft Bremen"). Found after the key was known, and read by the main agent, not blind.

**Date.** The leaves carry none. Among the sentence signs are "Hertug Fredrich blifuer Udvalt" and its negative, which suit the time
between the death of the elected prince Christian (June 1647) and Frederick III's election (1648); this is an inference, and
the register may be a later copy. Whether the hand is Vibe's was not examined.

## What it adds (`gained_words.md`: every token in its sentence)

- **Ten letters**: 68 code tokens, 22 numbers, all with an entry. The 22 agree with the values already listed in `../NOTES.md` from
  Fridericia's print. That is no independent confirmation, since he worked from this key; for these letters the plaintext was in print.
- **Register p. 115**, which Fridericia does not print: six numbers had no value anywhere in this folder: 277 Peder Wibe,
  339 Portugall, 412 Resident, 426 Franckriig, 442 R. Canceler Axel Oxenstiern, 446 Gustaff Horn. With 212, 351 and 401 all 15 tokens
  have an entry. The sentence becomes: the Chancellor Axel Oxenstierna said to the Queen some days before that the former Resident
  of Denmark, Peder Vibe, [led] her away, and that Peder Juel shall now bring her back; then follows the order of the carriages of
  the Residents of Portugal and France. "Her" is probably the Queen Dowager, whose arrival the clear text reports.
- **Words the entries make likelier, not counted**: p. 115 `31 5 13 6 18 4` = "fogte"; with 16 for 6 it is "forte" (førte, led),
  which the sentence asks for, but the image has a clear 6. Image 72 `32.9.3.6.11` = LEHN, unresolved so far: "at dømme paa Rigens
  Hoffmester[s] lehn" (fiefs) fits.

If the entries were counted, by the rule of the page (certain words only): ten letters 280 of 318 = 88.1% (98.1% with the 32
probable words); p. 115 36 of 40 = 90.0%. These are **not** figures of record: the values are taken from an archival key, no blind
re-reading of the completed sentences was made, and on certain words both stay under 95%. Class, method and shares are unchanged.
