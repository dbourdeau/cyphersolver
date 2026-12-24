# Heemskerck and Chièze to the King of Spain, Madrid, 15 February 1676

A French memoir by the two Dutch envoys, Coenraad van Heemskerck and Sébastien de Chièze, sent in copy to Grand Pensionary Gaspar Fagel. Its last paragraph is in cipher: 370 numbers, 25 lines, with no decipherment on the page (Nationaal Archief, NL-HaNA 3.01.18 inv. 387, scan 0032).

It says that the Dutch cannot pay the subsidies of the allies. If the King cannot pay them either, both should make a tolerable peace without letting their weakness show.

**This text was not lost, and no first reading is claimed.** A clear copy of the memoir is in Heemskerck's report to the States General (NL-HaNA 1.01.02 inv. 8585, scan 98, no. 51). We found it after the decode was frozen, and it agrees (`verification/clear_copy_8585.md`). This folder adds the key and the transcription.

## System

One number per letter, several numbers for each letter, a stop after most words. No nulls and no code words in this passage. The numbers run in blocks:

- consonants: three consecutive numbers each (22-24 p, 31-33 q, 34-36 b, 37-39 f, 40-42 l, 43-45 r, 46-48 x, 49-51 c, 52-54 g, 55-57 m, 58-60 s, 61-63 y, 64-66 d, 67-69 h, 70-72 n, 73-75 t);
- vowels: 0 a, 2-5 i, 6-9 u, 10-13 a, 14-17 o, 18-21 e, then 79-92 (79-80 i, 81-82 u, 83-84 a, 85 o, 86-87 e, 88 a, 89 e, 90 i, 91 o, 92 u).

An overlined 6 and 55 stand for V. M. on scan 0048. In the passage read here V. M. is written with ordinary u and m.

## Key

From scan 0048 (memoir of 24 March 1676), which has a decipherment of the time in the margin: 461 groups, 75 codes, no conflict. Eight more values come from the blocks of three (32 q, 47 and 48 x, 52 and 54 g, 62 y, 67 h, 80 i); `key.tsv` marks them. The target uses five of them. 32, 48 and 80 are confirmed on scan 0045; 47 (one group, "exposer") and 62 (three groups, y) rest on the block and on sense.

## Test

Rule, key and scripts were hashed before the match with scan 0045 (memoir of 3 March 1676, deciphered between the lines at the time). The hashes are local; there is no public registration.

| scan 0045, right page | result |
|---|---|
| groups agreeing with the gloss | 461 of 484 (95.2%; bar 95%) |
| words the same | 93 of 100 |
| best of 200 shuffled keys | 17.4% |

The rule counts a word as wrong in full when the gloss spells it with another length. All seven differences are spelling (tems/temps, prix/pris, allies/alliez, ditte/dite ...). The same agent read the numbers and the gloss, so the two are not blind to each other.

## Reading

All 76 cipher words come straight from the frozen key, with no correction. A second Claude agent transcribed the page blind: 370 of 370 groups the same.

## Prior art, 23 December 2026

- This repository, its issues and pull requests: nothing on this letter. The inventory line of inv. 387 ("some letters partly in cipher") is a raw hit in the project's harvest of 11 November 2026 (`research/sweep_2026-11-11_dutch_oai/na_hits.jsonl`, line 4071); it never became a lead. Issues #3243 and #3244 (inv. 365 and 367) are other letters in other systems.
- DECODE, public search: no record for Heemskerck, Heemskerk or Chieze.
- F. J. L. Krämer, *De Nederlandsch-Spaansche diplomatie vóór den vrede van Nijmegen* (1892), used Heemskerck's report and lists the memoir by its date (p. 254). In the machine-read text we found neither the passage nor this key.
- Not consulted: Japikse's edition of the correspondence of William III, Spanish archives.

## Transcription doubts

- 81 (line 15, last number, blotted) - read: 81; checked: image, decode, transcription; both transcriptions give 81, the word is "commune".
- 23 (line 10, third number, blotted) - read: 23; checked: image, decode, transcription; "pour".
- 73 (line 19, overwritten) - read: 73; checked: image, decode, transcription; "quellement" ends on it.

## Second document: Chièze to the King of Spain, Madrid, 6 April 1676

Inv. 388, scan 0035 right and the first line of scan 0036 left: a memorial in Spanish, 478 numbers scattered through the clear text, no decipherment on the page. Files in `1676-04-06/`.

Chièze says that the 40,000 florins a month cover only the bread wagons and that the States can carry no more. There is little hope of the promised army of 22,000 men, since Villahermosa asks the States for eight more regiments.

**Not lost either.** The next leaf has a Dutch translation of the time, and Heemskerck's report has the Spanish text in clear (1.01.02 inv. 8585, no. 103). We saw the nature of the Dutch leaf before the decode, and read it only afterwards. The Spanish copy was found after the freeze.

The key above was used unchanged. 100 of 108 cipher words come straight from it. The other eight are listed in `1676-04-06/uncertain_words.md`: slips of the pen, two numbers on which the two transcriptions differ, and one code outside the key, 76. The clear copy settles all eight. By our 95% rule the state is "read in part" (92.6%).

True key -7.563 per letter on Spanish trigrams, best of 200 shuffled keys -9.877. A second agent transcribed the numbers blind: 476 of 478 the same.

What it adds to the key: 76 = z ("hazer"), one group only, so not put in `key.tsv`. 47 = x is now confirmed by the clear copy ("inextricable", "perplexidad"). 62 = y ("veinte y dos mil") still rests on sense, since the clear copy has "22.^m".

## Third piece: the States General's instruction for Heemskerck, 25 November 1675

NL-HaNA 1.01.02 inv. 3950, scans 72 right to 80 left: the instruction for his mission to Madrid, in Dutch, almost wholly in cipher, in the same key plus three-digit codes. Files in `1675-11-25_instruction/`.

**Already known in clear.** The clear text is in the same bundle, just before: "Instructie", dated in the margin 25 November 1675, from scan 61 right to scan 70 left. The end of another copy of it is on scan 60. We found it on 23 December 2026 by opening the neighbouring scans. Only scan 72 right is transcribed here (one reader), with the clear text of scans 61 right and 62 left (two readers, blind to the cipher and to each other).

| scan 72 right, `key.tsv` unchanged | result |
|---|---|
| numbers of one or two digits with a value | 935 of 955 |
| decoded letters found in order in the clear text | 95.2% (bar 90%) |
| best of 1,000 shuffled keys | 62.6% |

The page had been decoded before the clear text was found, and one scan of the clear text (69) had been looked through, so only the two copyists were blind. Rule and script were hashed locally before the copies were made.

What it adds: 21 three-digit codes for names, titles and small words (119 their High Mightinesses, 178 Spain, 280 Heer, 348 *ende* ...), in `codes.tsv`, and four numbers outside `key.tsv`: 25 = w, 28, 29 and 30 = k. They come from this page alone and are not tested on another, so `key.tsv` is left as it is. Scan 76 was set aside for such a test and has not been transcribed.

## Remaining gaps

- The other cipher passages of inv. 387 have period decipherments and are not transcribed here, scans 0045 (right) and 0048 aside. The Dutch letters of April 1676 (scan 0053) add three-digit codes; not studied, but `1675-11-25_instruction/codes.tsv` may open them.
- Inv. 3950: scans 73-80 in cipher, and the rest of the clear text (scans 62-70), are not transcribed. DECODE was not searched for this piece.
- Inv. 388 (Chièze, 1676-1679, 226 scans): all scans were looked at, small (900 px). Every other cipher passage we saw has its decipherment of the time, between the lines or in the margin; short undeciphered groups could have escaped us. Those passages are not transcribed here. Letters of 1677 add three-digit codes; not studied.
- DECODE's public search for Chieze was made for the first document and not repeated.

No image is copied here. The archive's file for inv. 8585 marks it as public domain; its general terms allow reuse unless stated otherwise.
