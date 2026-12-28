# Vienna, August 1733 to July 1734 (BayHStA, Gesandtschaft Wien 215, 226, 227): French drafts of the Bavarian envoy Mörmann, copied again and read in part

Status: in progress; read in part. 1,079 of 1,630 cipher words are sure (0.661); with the probable ones 1,366 (0.838). Counted again on 27 December 2026 with the joined key of `moermann1735`; before that 847 of 1,637 (0.517).

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

**The key was built on these same drafts.** The key of 3 December 2026 (160 entries) came from Wien 215, 226 and 227; it was then extended to 285 entries on Wien 245, 246 and 253 (`moermann1735`, PR #4189; the state used here, before the two keys were joined there). Reading 215, 226 and 227 again with it is no independent control. The only pages here that never served the key are Wien 227, images 096 to 124; the tests below use those alone.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, Gesandtschaft Wien 215, 226 and 227. Drafts of Franz Hannibal von Mörmann, Vienna, to Count Törring, Munich, in French, numbers and clear text mixed. Images: BayHStA, CC0, 2000 pixels wide; not in this repository.

| Pages | Date | Cipher words | Sure | Probable | Weak | Open |
|---|---|---|---|---|---|---|
| Wien 215, images 067-068, 154-160 | 19 August; 17 October 1733 | 467 | 285 | 112 | 14 | 56 |
| Wien 226, images 004, 006-011, 024-026, 029, 031, 034 | January-February 1734 | 496 | 333 | 81 | 20 | 62 |
| Wien 227, images 009-011, 013, 033, 050, 062, 070, 085, 086, 094, 095 | May-July 1734 | 381 | 282 | 57 | 10 | 32 |
| Wien 227, images 096-099, 107, 116, 118, 123, 124 | July 1734 | 286 | 179 | 37 | 8 | 62 |

Images 113, 121 and 122 of Wien 227 were copied too; they have no cipher. The other pages of the volumes were not read here. Catalogue entry 582 (Wien 201 and 215) covers more than these pages and stays open.

## Rules for the words

*Sure*: every number has grade A (word written above it at the time, in these volumes or in Wien 245 and 253) or B (value of the first key, probable before this work, or from the rule of the strokes), and the sense holds. *Probable*: all numbers have a value, at least one of grade C or D. *Weak*: one number lacks a value but the word can be supplied, or the word is doubtful. *Open*: the rest. A value found here from the sense gets C or D, so it can never make a word sure. Two groups of the second code are not counted.

## What changed

**1. A misread figure.** In Wien 226 and 227 the figure 8 often has an open form, two small loops side by side. The copies of October and November 2026 gave it as 00, 0 or 01. Words written above the numbers at the time, on Wien 226 image 007, settle it: *m* stands over 68 (copied 60), *t* over 78 (701), *de* over 382 (3012), *tie* over 1281 (1201), *re* over 1085 (1005), *il a été* over 4188 (41000). All pages were copied again by agents without key or reading. Of 2,027 numbers, 1,554 are the same in the old copy, 315 differ only by that open 8, 22 have the 8 copied in another way, 46 differ by another figure and 90 were missing.

**2. Words, before and after,** on the 1,346 cipher words read before:

| | Sure | Probable | Weak | Open | Sure, share | With probable |
|---|---|---|---|---|---|---|
| old copies, key of 3 December | 568 | 108 | 61 | 609 | 0.421 | 0.502 |
| new copies, key of `moermann1735` unchanged | 709 | 193 | 79 | 365 | 0.526 | 0.670 |
| new copies, with the values added here | 712 | 405 | 45 | 184 | 0.528 | 0.829 |

The two causes were separated afterwards, outside the protocol (`tools/compter_croise.py`): the new copies with the key of 3 December give 607 sure words, the old copies with the key of `moermann1735` 615, both together 709. The values added here bring only 3 more sure words; their gain is in the probable ones, which rest on the sense.

**3. The key.** In the first count of this folder the key had 461 entries (106 A, 33 B, 253 C, 69 D; `verification/key-2.tsv`): 187 numbers were added, almost all from the sense and the alphabetical order. `key.tsv` is now the joined key, see "Count with the joined key".

Withdrawn, since the number does not exist and came only from the misread 8 or 9: 629, 700, 1001, 1005, 3002, 3012, 7500, 10005, 10015, 10100, 41000.

**4. Contradictions with the key of `moermann1735` as used here.** That folder has since looked at these again and settled them in its joined key (its NOTES.md, Key); for 1140 it gives *roi* alone. The joined key is used here since 27 December 2026:

| Number | There | Here | Why |
|---|---|---|---|
| 4206 | a (D) | il sera (C) | *elle sera informée*, *sera préféré*, with strokes for *il* |
| 1140 | ri (D) | roi, ro (C) | *l'end-roi-t*, *p-ro-curer* |
| 303 | chez (B) | che (C) | *che-z*; the following 84 had been missed |
| 701 | t (A) | inf (C) | *inf-or-mer* four times; the *t* of the time stands over 78 |
| 1340 | voi (A) | visi (C) | *des visi-tes*; the *voi* of the time stands over 1346 |
| 629 | gag (A) | withdrawn; 623 gag (A) | copied wrong |

60 keeps the value null; the *m* once seen above it stands over 68.

## Count with the joined key (27 December 2026)

Asked for in the review of PR #4194. The rule was written and hashed before any count (`verification/PROTOCOLE-3.md`, `GEL-5.txt`, in French). Same copies, same word division, same readings; only the key changes.

`key.tsv` is now the joined key of `moermann1735` (691 lines, no value and no grade changed) with the 101 numbers that stand only here: 792 lines (323 A, 24 B, 384 C, 61 D). It can serve as the common key of both folders. `moermann1735` itself is not changed.

| | Words | Sure | Probable | Weak | Open | Sure, share | With probable |
|---|---|---|---|---|---|---|---|
| key of 26 December (`key-2.tsv`) | 1,637 | 847 | 469 | 53 | 268 | 0.517 | 0.803 |
| joined key, count by program | 1,637 | 1,049 | 267 | 55 | 266 | 0.640 | 0.803 |
| the same, open words looked at again | 1,630 | 1,079 | 287 | 52 | 212 | 0.661 | 0.838 |

- **Second line.** 73 numbers went from grade C or D to A or B, almost all because a word of the time stands above them in Wien 245 or 253. The quick trial in the review gave about 1,033; its program is not known to us, so the difference of 16 is not explained. No word was lost: no value of the joined key contradicts a reading in a word that counts as sure.
- **Third line.** The words left open or weak in the first reading, whose numbers now all have a value, were looked at one by one in their sentence, with the strokes of the copy. 49 places changed (`verification/words-additions-3.tsv`, one line each with the reason). Pieces of one word that stood apart were joined (*i-ci*, *fort-es*, *per-son-ne-s*, *camer-ad*), so there are 7 words fewer. This step uses the sense to accept a word, never to give a value.
- **372 is *connu***, "the known one", the name the writer gives an informant; the word stands above the number in Wien 245 and 253. It tells Hart to come, "gives us the pieces", and hopes to have a copy of a letter to the Emperor. In the plural (372.77) *les connus*.
- **Names that enter by words of the time:** Prince Eugene (b.29), Count Starnberg (b.33), Count Philipp Kinsky (b.50), *S.M.I.*, the Emperor (b.13), the elder and the younger Archduchess (b.16, b.17), and *comte* (O.115). For b.29 and b.50 the two strokes at the start take away the article, as the sentence wants.
- **From the joined key, probable only:** *la poste* (3026), *cela* (1536), *malade* (1898), *Flandre* (1719), *trois personnes*.
- 1899 stays weak: the reading here had *mariage?*, the joined key has *maladie*, both from the sense.

This is no test of the key: it was built in part on these same drafts.

## Control

The protocol was hashed before any count (`verification/PROTOCOLE.md`, `PROTOCOLE-2.md`, `GEL-*.txt`, in French). The key was frozen before the reader of these pages opened Wien 227, images 096 to 124. Two agents without key copied those images; their figures agree everywhere, with doubts marked on six numbers and small differences in notation. One measurement, order-5 French letter model, 2,000 keys shuffled within the same number series, pass mark set in advance (rank 1 for the whole key, best 1 % for the added values, z at least 3):

| Values shuffled | Places | Per letter | Shuffled mean | Best | Rank | z |
|---|---|---|---|---|---|---|
| whole key of `moermann1735` | 300 | -1.899 | -2.321 | -2.177 | 1 of 2,001 | 9.2 |
| only the values added in `moermann1735` | 46 | -1.904 | -2.001 | -1.957 | 1 of 2,001 | 7.0 |
| only the values added here | 35 | -1.876 | -1.950 | -1.910 | 1 of 2,001 | 6.4 |
| whole new key (not in the protocol) | 334 | -1.876 | -2.372 | -2.244 | 1 of 2,001 | 11.0 |

The third line rests on 29 of the 191 tested additions; the others are not tested by it. On these pages the unchanged key of `moermann1735` gives 135 sure and 44 probable words of 291, the new key 135 and 64.

## Late 1731 (Wien 196/2 and 197)

Status: decoded, not read. 1010 cipher words: 624 sure (61.8 %), 274 probable, 5 supplied, 107 open; sure and probable together 88.9 %. **The French is well under 95 %, even with the probable words.** These words are not in the counts at the head of this file. `key.tsv` is applied unchanged; nothing in it comes from 1731.

Drafts of Mörmann to Count Törring, without words of the time above the numbers: Wien 197 (lead 12907, https://www.gda.bayern.de/mets/0739aff4-0611-4096-8691-6a240eb3c407), images 62-65, 142-147, 150-153, 206-211, from 26 September to November 1731; Wien 196/2 (lead 12906, https://www.gda.bayern.de/mets/d22cf328-4793-411a-bab4-45bc780d8a30), images 18-22, 24, 25, 65, December 1731. The German passages of the same volumes are in the small code, see `../moermann1731/NOTES-late-1731.md`.

**Test.** The same score as in "Control" above, 2,000 keys shuffled inside each grade:

| Lot | Numbers | With a value | Rank, all grades | z | Rank, grades A and B only | Pass mark (rank 1 of 2,001, z at least 3) |
|---|---|---|---|---|---|---|
| Wien 197, images 62-63 | 72 | 61 | 1 | 4.02 | 31 | met; not with A and B alone |
| Wien 197, images 64, 143, 147, 151, 207, 211 | 350 | 294 | 1 | 5.99 | 1 | met |
| Wien 196/2, image 19 right | 54 | 50 | 1 | 3.14 | 19 | met; not with A and B alone |
| **Wien 197, image 65** | 53 | 47 | **60** | 1.90 | 12 | **not met** |
| Wien 197, images 142, 144-146 | 193 | 166 | 1 | 5.11 | 2 | met; with A and B alone second of 2,001 |
| Wien 197, images 150, 152, 153, 206, 208-210 | 457 | 399 | 1 | 5.52 | 1 | met |
| Wien 196/2, images 18, 20-22, 24, 25, 65 | 411 | 352 | 1 | 5.55 | 1 | met; image 65 alone (48 numbers): rank 5 of 201, z 1.97 |

**Image 65 of Wien 197 fails the pass mark.** Its words are given with that warning. Two texts, images 62-63 of Wien 197 and image 19 right of Wien 196/2, do not pass with the values of grade A and B alone; for them the support rests in part on grade C and D. Images 142-146 come second of 2,001 with A and B alone, so by the strict rule they do not pass that way either.

Protocol, keys and programs were hashed before the numbers were copied (`FREEZE-0.txt`), and each copy before a program applied the key (`FREEZE-1.txt` to `FREEZE-7.txt`). These are local hashes, with no outside time stamp. Each lot was tested once. In `FREEZE-0.txt` two folder names of the working computer are cut from the paths of the corpora; the hashes are as they were.

**Not blind.** One agent made our copy, knew some values from the older folders and, for the last lot, much of the key. A second copy without the key covers 17 of the texts ([DISAGREEMENTS.md](../moermann1731/verification/late-1731/DISAGREEMENTS.md)): 950 numbers against 941, 896 the same; ten places differ in a figure, the rest is notation. The other images stand in one copy. The tests stand on the copies as hashed, before the corrections. All files are in `../moermann1731/verification/late-1731/`, for both codes.

| Volume | Piece | Cipher words | Sure | Probable | Supplied | Open | Share sure | With probable |
|---|---|---|---|---|---|---|---|---|
| 197 | A: images 62-63, 26 September 1731 | 40 | 26 | 12 | 0 | 2 | 0.650 | 0.950 |
| 197 | B: images 64-65 | 55 | 43 | 8 | 0 | 4 | 0.782 | 0.927 |
| 197 | C: image 142-146, Vienna, 24 September or November 1731 (month sign not settled) | 120 | 62 | 34 | 5 | 19 | 0.517 | 0.800 |
| 197 | C': image 143 | 38 | 19 | 11 | 0 | 8 | 0.500 | 0.789 |
| 197 | D: image 147 | 13 | 6 | 5 | 0 | 2 | 0.462 | 0.846 |
| 197 | E: images 150-153, Vienna 17 November 1731 | 145 | 89 | 40 | 0 | 16 | 0.614 | 0.890 |
| 197 | F: images 206-211, about 21-24 November 1731 | 297 | 185 | 81 | 0 | 31 | 0.623 | 0.896 |
| 196/2 | G: image 19 right | 36 | 27 | 7 | 0 | 2 | 0.750 | 0.944 |
| 196/2 | H: images 18 (four lines), 20-22, 24-25, Vienna 8 and 12 December 1731 | 235 | 146 | 68 | 0 | 21 | 0.621 | 0.911 |
| 196/2 | I: image 65 right, beginning of a letter written after the 14th of a month | 31 | 21 | 8 | 0 | 2 | 0.677 | 0.935 |
| both | together | 1010 | 624 | 274 | 5 | 107 | **0.618** | 0.889 |

**In short.** Hartmann, who works for Bavaria in Vienna, asks for money and wants no one to know what he passes on. Count {Kuefstein} leaves the court of e.91 {without success}. A paper on an {alliance} between the Elector and France is offered. The {espion} at u.138 has a {cachet}, and *connu*, the usual informant, is to give his {chiffre}. This is talk reported by an envoy. Summaries: `reading/wien197-french_en.md`, `reading/wien196-2-french_en.md`.

**Values.** `key.tsv` is not changed. Proposals and contradictions, "proposed, not validated", are in `verification/proposed-values-late-1731.tsv`. The most useful: O.117 *baron*, 21 *f*, 1350 *voy*. On image 142 of Wien 197 the clear word "detacher" is struck out and replaced by 382 1256 662, which supports *tac* and *her* (both grade C). Against the key: 484 (*eg*, not *éga*), 473, 756, and 1276 with one stroke. e.91, e.92, e.98, e.24, u.138, b.31, b.40 and b.55 stay open.

**Prior work for these two volumes**

- **In this repository** (main, pull requests, issues): the two volumes stand in `research/leads.json` (leads 12906 and 12907) and as a gap in `moermann1731`. We found no copy or reading of these pages.
- **DECODE** (public record list, 28 Dec 2026, no account): no record for "Mörmann" or "Wien197". The first of eight pages for "Bavaria" (154 records) and the first page for "1731" and "Gesandtschaft" show nothing of this legation; the further pages were not opened.
- **Cryptiana** (S. Tomokiyo): no title in the list of articles names Bavaria or this envoy. "Some German Ciphers: 1540-1815" has Bavarian ciphers of the 16th century and of the Napoleonic years, none of 1700-1745.
- **Print:** a web search found no edition or decipherment of these drafts. It shows that M. Braubach, *Prinz Eugen von Savoyen*, vol. 4, cites reports of Mörmann of 1730 and 1731. We could not open those notes, so we do not know whether he used the same letters, perhaps in their deciphered form at Munich.
- **Not searched:** the letters as received in Munich, where a decipherment may stand; Google Books in full text (it asked for a check that we are human, and we stopped); Rockinger and other printed studies of the Bavarian chancery; French and Austrian editions for 1731.

### Second lot (28 December 2026, later the same day)

Status: decoded, not read. 206 more cipher words: 120 sure (58.3 %), 67 probable, 19 open. **Far under 95 %.** Not in the count of the drafts of 1733 and 1734. `key.tsv` is unchanged.

**All views of both volumes have now been looked at**, on images 1,167 pixels wide, or full size where there is cipher: the 67 views of Wien 196/2 and the 238 of Wien 197. On those small images a single number inside a clear text can be missed. Only one word stands in clear beside its numbers: on image 131 of Wien 197 *bedencklich* is struck out and 106 118 51 12 21 737 written over it, which agrees with six published values of the small code (`moermann1731/verification/late-1731-second/LATE-IMAGE-131.txt`; found after the tests, not counted).

| Volume and piece | Cipher words | Sure | Probable | Supplied | Open |
|---|---|---|---|---|---|
| J: Wien 196/2, image 66, Vienna 19 December 1731 (continues image 65, ends in clear on image 67) | 74 | 40 | 25 | 0 | 9 |
| M: Wien 196/2, image 26 left, Vienna 8 December 1731 (end of the letter of images 20-25) | 8 | 4 | 4 | 0 | 0 |
| N: Wien 196/2, images 26 right, 30, 40, 41, headings and single numbers | 28 | 19 | 9 | 0 | 0 |
| K: Wien 197, image 168, November 1731, notes in the margins | 25 | 12 | 9 | 0 | 4 |
| L: Wien 197, image 106, note "a" in the margin, undated | 17 | 12 | 3 | 0 | 2 |
| O: Wien 197, images 5, 14, 17, 24, 44, 53, 66, 93, 136, 174, headings of copied papers | 38 | 24 | 14 | 0 | 0 |
| P: Wien 197, images 39, 103, 183, headings, and images 135, 139, single numbers in clear notes | 16 | 9 | 3 | 0 | 4 |
| together | 206 | 120 | 67 | 0 | 19 |

Files: `reading/wien196-2-french-second.md` and `reading/wien197-french-second.md`, each with an English summary (`_en`); the rest in `../moermann1731/verification/late-1731-second/`, for both codes.

**Test**, protocol, keys and copies hashed first:

| Lot | Numbers | With a value | Rank, all grades | z | Rank, grades A and B only | Pass mark (at least 40 numbers with a value, rank 1 of 2,001, z at least 3) |
|---|---|---|---|---|---|---|
| Wien 196/2, image 66 | 125 | 107 | 1 | 4.57 | 1 | met |
| **Wien 197, image 168** | 40 | 31 | **29** | 2.26 | 231 | **not met**: too few numbers, and the rank |
| **The short pieces together** (Wien 196/2 images 26, 30, 40, 41; Wien 197 image 106 and the headings) | 121 | 104 | **502** | 0.68 | 1252 | **not met** |

The short pieces are headings of the same few words, *du connu par Hartmann*, repeated; a score made for running French does not fit them, but the pass mark was set before and it is not met. Their words are given with that warning.

**Our proposed values of the first lot, tested once on these new pages** (36 values held fixed; 10 places, 9 of them used): score -2.121 with them; with the same values shuffled among the same numbers, best of 2,000 -2.132. Rank 1 of 2,001, z 4.11; the mark set before was rank 20. This supports the set, not each value, and none enters the key.

**What they say.** An envoy's report, not established facts.

- **19 December 1731** (image 66, the end of the letter of image 65). Hartmann finds the price asked too high. The usual informant gave the enclosed letter of a {spy} at u.138, for which Mörmann paid {six} {ducats}, and hopes to give the {French} {spy}'s {cipher} too. Mörmann sounded the {messenger} of u.138 and learnt nothing.
- **November 1731** (Wien 197, image 168). The {envoy}, by the clear German draft beside it Baron von Francken of the Palatinate, tried to sound Mörmann about Count {Kuefstein}; Mörmann hid what Hartmann had given him.
- **The two "known ministers"** (Wien 197, image 106). The usual informant does not know who they are, but thinks of {Wackerbart}, and will ask.
- **Headings.** The papers of the Imperial conference copied in both volumes came "from the usual informant {by} Hartmann", three of them in September 1731 from "the {new} informant". For two of them Mörmann noted {eleven} and {twelve} {ducats}. Images 39, 103 and 183 of Wien 197 have the same heading; they and four numbers in clear notes (images 135 and 139: 1082 once, 1797 three times, both persons, both open) were copied after the tests and are not in them.

Proposals, "proposed, not validated", are in `../moermann1731/verification/late-1731-second/proposed-values-second.tsv`.

## Limits

- The copies, the word division and the reading are by Claude agents. The word division was made with the reading in view and is the same for all three lines of the before-and-after table.
- Departure from the protocol: it asked that every disagreement other than the open 8 be seen again on the image. Only some were; for the rest the new copy is kept.
- Most persons and powers with a letter before the number, and the man 1512, are open.
- Grade C and D values are readings from the sense. A second reader may well correct some.
- `tools/epreuve4.py` had one fallback path of the working computer removed after the run; its hash therefore differs from `GEL-3.txt`, and it gives the same output.

## Reading, in short

August 1733: talk that the Emperor will attack the Elector, and a report to Munich. October 1733: a man written 1512 says that after the death of the Emperor his States would be divided, warns that the agent Hart is dangerous and paid by others, and reports that the alliance between France and another power is concluded. January 1734: the Princess of Brunswick repeats the talk that Törring draws a French pension that came as a dowry. February 1734: the Elector is said to do himself wrong by his mistresses. June and July 1734: letters and papers procured through Hart and others, an interview Törring is thought to have had, and caution about secrets.

## Remaining gaps

- Persons and powers: most names with a letter before the number, and 1512 - blocker: workable; pages with words above the numbers may name them.
- Disagreements between the old and the new copies: 46 numbers differ by a figure other than the 8; only some were seen again on the image - blocker: workable.
- The other pages of the three volumes: not read here - blocker: workable.
- Letters as received in Munich: not seen, may carry a decipherment - blocker: needs-physical-access.

## Escalation

- [x] siblings: Wien 245, 246 and 253 (`moermann1735`) have the same code; their key was used here.
- [ ] clear-pages: not finished; the other pages of the three volumes were not read.
- [x] known-keys: the key of `moermann1735` was applied unchanged first.
- [ ] print: not searched for these letters.
- [x] key-rebuild: 187 numbers added, almost all from the sense and the alphabetical order.
- [x] retry: the drafts were decoded and counted again with the joined key of `moermann1735` (27 December 2026).

## Files

- `key.tsv`: the joined key, with grade and source of each value.
- `transcription/`: the new copies. `decryption/`: unedited output of the key.
- `reading/drafts.md`, `reading/control-pages.md`: French reading. `reading/drafts_en.md`: condensed English version.
- `copies/`: the new copies as hashed, the old ones (`anciennes`), the two copies of the control pages (`inedites-A`, `inedites-B`).
- `verification/`: protocols, hashes, word tables, results; `K6.tsv` is the key of 3 December, `key.tsv` there is the key of `moermann1735`, `key-2.tsv` the key of 26 December as hashed, `key-3.tsv` the joined key used now, `words-3.txt` and `words-new-3.txt` the word tables used now. `tools/`: the programs.
