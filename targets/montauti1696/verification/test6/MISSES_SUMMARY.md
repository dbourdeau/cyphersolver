# Test 6: the 221 missed interline letters, by cause

Codex 531 ff. 34r-35r (Cosimo III, 12 May 1696). Written 22 Dec 2026, after the score. The result does not change: **FAIL, 510 of 731 = 69.8%** (pass mark 90%).

The misses are taken from the global alignment that `scripts/heldout7.py` scores. That alignment gives 221 misses; the per-line view in `alignment_by_line.txt` gives 240. There are 146 missed stretches, and each one is classed in `MISSES.tsv`. Where one stretch had two causes it is split, so the file has 160 rows. Nothing in the test files was changed.

## Counts

| Cause | Letters | Kinds |
|---|---:|---|
| interline | **126** | 105 copy misreadings by helper I, 16 abbreviations, 5 slips by the original writer |
| transcription | **57** | 23 dots the reader's copy lacks, 30 wrong figures, 4 alignment shifts caused by wrong figures |
| division | **19** | 11 inflections of word codes, 5 other divisions, 3 codes |
| unsettled | **18** | |
| clerk | **1** | |
| key value | **0** | |
| **total** | **221** | |

Interline and transcription are roughly even across the test. The worst stretch is 34v:15-18 (44 misses), where the reader's copy is badly wrong (the reader said it did not trust it) and part of the interline cannot be read.

## Interline (126)
- **Copy misreadings (105).** Helper I misread the hand of the original decipherer in a regular way:
  - the looped t copied as b, about 25 times (e.g. 34r:8 "sbone" for *stone*, 34r:15/17/23 "lab" for *lat(o)*, 34v:19 "precedenbe");
  - f and the looped p copied as b ("biglio" for *figlio*; "barbi o non barbl" for *parli o non parli*, 34v:7);
  - long s copied as l, i or d ("Maelba" for *Maestà*; "d i procare" for *si procuri*);
  - r copied as u or d; "inco" copied as "lungo" (*incolato*, three times);
  - n copied as a; "ggi" copied as "ff l" (*vantaggi*).
- **Abbreviations (16):** Pr^pe/Pr^pa copied as "Re^le"/"Roya" (34r:7, 10, 12); Ser^ma copied as "pera"; "per" (p with a stroke) copied as "st" (34r:23, 24); q^ta and q.sto (code 2); "non" written with a stroke.
- **Slips by the writer (5):** "con" over 25 (34r:5, where the sentence needs *per ringraziar*); "valer" over the figures for *voler* (34r:7); "procure" over 19 20 (34v:1).

## Transcription (57): the figures on the page give the interline's letters
- **Dots lost (23).** The masking whitened the band above the figures, and the dots there went with it. The rules already turn these dots into the interline's letters:
  - 14' = 14 4 "ma" in *Maestà* and *prima*: seen on the image at 34r:6, 34r:14, 34r:21 and 35r:5, inferred at 34r:9 and 34v:7;
  - 21' 6 = 21 16 "se": 34r:2, 3, 5, 17 and 18; at 34r:17-18 the reader saw the dot but put it on the 10;
  - 22' 8 = 22 28 "to" (34r:8 *Gastone*, 34v:17 *appunto*); 22. 8 = "tto" (34r:2 *atto*); 22' 0 = "ti" (34r:22 *pratica*);
  - 12' 1 = 12 21 "es" (35r:5 *Cesaree*); 24' = 24 4 (34v:5).
- **Wrong figures (30):**
  - 26 copied as 20 (*non*: 34v:2, 34v:7);
  - 7 28 copied as 1 1 8 (34r:11 *do*);
  - 36 copied as 26 or 30 (34v:5, 34v:17, 35r:7);
  - the whole of 34v:16-18 (*al mandarli*, *che le uene da me*) and 35r:6 (*in s i n uando*);
  - lead-in strokes copied as a figure 1 (34r:24 *sicurezza*).
- **Alignment shifts (4):** letters the reader did give, which the alignment set against wrongly copied figures next to them.

## Division (19): the reader's own figures and the key give the interline's letters
- **Inflections (11):** 33 read as *nel/nella*, 34 as *la*, 31 as *dalla/dal*, 30 as *della*. The reader chose *in*, *il*, *da* or *di*.
- **Codes (3):** 31 43 "dalla Sua Maestà" and 31 | 101 "Imperatore" (34r:5, using the reader's own alternative 0).
- **Other divisions (5):** 19 1 1 27 "con" (34r:25), 1 | 36 "u" (34r:2, where the reader made 136, which is not in the key), and 21 | 1 | 8 | 40 (34v:5).

## Clerk (1)
- 34r:14: *loro* is written 13 2 19 28. The 2 gives no o; elsewhere the word is 13 28 19 32.

## Unsettled (18)
- 34v:15 (8 letters): the interline over 20 15 28 19 15 8 cannot be read on the image either.
- 34r:3: "l'Ing^e" is an abbreviation over 1 1 3 1 0/6 that the figures do not spell (3 letters).
- 34r:6: an s written over a figure shaped between 21 and 28.
- 34v:5: a long s that no figure gives.
- 34v:16: an alignment shift.
- 34v:18 (3 letters) and 35r:7 *averli* (1 letter): both the figures and the interline are unclear.

## Key value: none found
No number has a key value that disagrees with the interline, other than through abbreviation, copying or a slip. The candidates checked on the image and rejected:
- 25 under "con" (34r:5). The sense needs *per*, and 25 = per ten times elsewhere. Classed as a writer's slip, with moderate confidence.
- s over a figure like 28 (34r:6, unsettled).
- s after 36 (34v:5, unsettled).
- l over 2/12 (35r:7, unsettled).

## Rule note
At 34r:7 the page has 19' 8, and the decipherer reads it as 19 9 8 "rfa" (*favorire*). As written, rule dot_last_nojoin doubles a consonant before a vowel, so it would give "rra". The interline needs the repeat-the-letter reading to come first here. This is counted as transcription (the dot was lost), but the rule order deserves a check against other dotted 19s.

## What this means for the test (it does not change the result)
- About 57% of the misses (126) come from the reference interline copy, not from the cipher reading.
- The masked crops removed the dots that the rules depend on. That accounts for 23 misses, and many of the 30 wrong-figure misses come from crops cut at the top.
- Division choices cost 19 letters, mostly inflections of word codes.

## Checked and inferred
- **Checked on the full-size images at 1-4x zoom:**
  - 34r lines 2, 3, 5, 6, 7, 8, 9, 10-11, 12, 14, 16, 17, 21, 22, 24, 25;
  - 34v lines 1, 2, 5, 7, 15-18;
  - 35r lines 5-8.
- **Inferred without a close image check**, from figures that plainly spell the word and implausible copied letters:
  - copy misreadings on 34r:15, 18, 19, 20, 23, 26; 34v:3, 6, 8, 19; 35r:4;
  - the dot on 14 at 34r:9 (crop cut) and 34v:7.
- **Limits:**
  - The per-letter attribution follows the scorer's edit-distance alignment. In garbled stretches (34r:2, 34v:15-18) a "miss" can be an alignment artefact; those cases are named in the notes.
  - A single analyst built this classification. Under project rules it is not to be believed until someone who did not build it has checked it.

Scripts: `scripts/t6_misses_align.py` (the global alignment with traceback, the same scoring as heldout7.py; run from the folder) and `scripts/t6_misses_decisions.py` (the decisions table by stretch). `MISSES.tsv` holds every row with its note.
