# Bavarian legation in Vienna, January 1718 (BayHStA, Gesandtschaft Wien 129): code rebuilt and tested; two minutes read in part

Status: in progress; two minutes **read in part**. Four letters from Munich carry their decipherment of the time between the lines; they gave the key. The key was **tested on pages kept out: 92 of 98**. It was then used on two minutes written in Vienna, on which we found no clear text: **331 of 442 enciphered words (0.749) come from glossed values, 100 more rest on a deduced value, 11 are not read**. Another 43 numbers stand for persons or places; with them counted as open, as the read share in `profile.json` does, it is **331 of 485 (0.682)**: 217 of 315 in the express minute, 114 of 170 in that of 29 January. This is below the 80% needed to close a partial reading, so the target stays open.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

## Documents

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Wien 129**, 321 images: https://www.gda.bayern.de (digital object 8296212a-64d0-4154-b609-ea405f6634f7). 22 images were taken at full size, by hand in a browser.

| Piece | Images | Clear text |
|---|---|---|
| Letters signed de Wilhelm, Munich, 11, 18, 21 and 25 January 1718, with postscripts | 047-050, 029-033, 017-018 left, 011 right-013 | glosses above or below the numbers |
| Minute to de Wilhelm, by express, undated | 040-044 | none found |
| Minute to de Wilhelm, 29 January 1718 | 008-011 left | none found |

The envoy in Vienna is taken to be Count Törring: the volume is listed under that name in our survey, and the undated minute sends a letter to "Madame de Thering". The minutes are not signed. Image 018 right, another minute, was left aside, and so was the rest of the volume (about 60 more images with glosses or numbers).

Terms of use: the Bavarian State Archives put their digitised items under CC0 or the Public Domain Mark and ask for archive and shelfmark (https://www.gda.bayern.de/en/footer/nutzungsbedingungen/, read 23 Dec 2026). They say nothing about AI analysis or text mining. No image is copied here.

## What the minutes say

See `reading/minutes_en.md`. The subject is the marriage of the Electoral Prince of Bavaria. In the express minute the envoy is relieved at a counter-order from Munich, reports that the Emperor "could not declare for" the Electoral Prince without declaring also about the Prince of Saxony, and passes on talk about Counts Sinzendorf and Flemming and the peace with the Turks. On 29 January he tells his correspondent not to take alarm, says the Saxons are as weary of the uncertainty as the Bavarians, and complains that at so haughty a court one must be feared, not loved.

## The code

A **one-part code in French alphabetical order**: 23 *a*, 67 *au*, 119 *ce*, 177 *de*, 217 *en*, 354 *la*, 499 *pour*, 522 *que*, 565 *s*, 607 *te*, 649 *ve*, 692 *un*; then a few numerals, and persons and places from 723 on (723 the Emperor, 734 the Electress, 735 the Electoral Prince, 775 Munich; 765, 786 and others have worn glosses). The program that made the key knew nothing of the order: it is a check of its own.

`key.tsv`, 309 lines: 120 of grade A (same gloss in both copies, two places at least), 103 of grade B, **81 of grade C** (deduced from the context and the alphabetical place, or read from a worn gloss) and 5 names from worn glosses (N). It is not the syllabary of 1723 used by the same court in Gesandtschaft Wien 144 (pull request 3366).

## Test

Protocol hashed before any transcription (`verification/PROTOCOLE.md`). Held out: the letter of 21 January and a postscript slip (images 017-018 left, 013 right).

| | Result | Best permuted key (5 seeds of 1,000) | Required |
|---|---|---|---|
| Grade A values equal to the gloss | **92 of 98 (0.939)** | 0.163 | 0.80, 60 places, 0.30 above |
| Letter triples of the two minutes | -1.970 | -2.045 | above every permuted key |

One measure each. The second margin is small: the copies used for it still had the misread sign described below. With the sign read as 8 it is -1.959 against -2.110; that second figure was not a test.

## The open 8

Both copyists of the undated minute wrote 539, 469, 592 where the key has 538 *re*, 468 *par*, 582 *si*. The hand makes one sign in two strokes, a small c and a short bar, unlike its closed 9. **This was noticed after the key had been applied** (`verification/AMENDEMENT-1.md`). Two new agents copied the numbers by shape alone, without being told what was expected: 486 of 489 groups agree. Read as 8, 54 of the 71 numbers with this sign are in the key; read as 9, 21. It is taken as 8 everywhere.

## Second readings

- **Clear text, copied again.** An agent masked every number, others copied the glosses and clear words from the masked images. Against the first copy: 122 differences in about 2,900 letters of gloss (mostly worn letters and word ends), 16 in about 7,700 letters of clear text.
- **Second reader.** Another agent received the numbers of the minutes with only the glossed values, not our reading. Of 82 deduced values it reached the same one for 76, another for one, and none for five. The differing value (185, *depuis* or *dernierement*) and 505 (*pretexte*?) were put back as gaps. We still count every deduced value as probable, never as sure.

## Doubtful places

- 40 *allemand*, 338-683-206 *joye*: the number replaces that very word, struck out but legible on the sheet.
- Written 772 (044 left): we read 372 *ma*, for *mariage*.
- 458 (044 right): "is not yet ‹458›"; 548 *retour* would fit, a slip of the writer. 331 (041 left): 381 would fit, for *manqué*. 599 (042 left): *sujet* does not fit; 499 *pour* would. All three are left as gaps.
- 008 right, line 13: 371 and 69 give no sense.
- "Father Tenman" and "Father Salerno" may be the Jesuits Tönnemann and Salerno; not checked.

## Prior art (23 Dec 2026)

No key and no edition found. Searched: this repository, its pull requests and issues (catalogue row 582 is another Bavarian envoy in Vienna, 1730-1735); DECODE's public search ("Törring", "Bayerisches Hauptstaatsarchiv": no record; "Gesandtschaft": Saxon ones only); two web searches. The life of Törring in the *Allgemeine Deutsche Biographie* tells of the mission of 1717 and the marriage talks but quotes no letter. **Not done:** Cryptiana and HCPortal page by page, printed studies of the marriage talks. We do not claim that these minutes are unknown.

## Remaining gaps

- Persons and places from 723 on - blocker: workable; only a few carry a gloss, mostly worn; other letters of the volume may name them.
- 11 words not read and 100 that rest on a deduced value - blocker: workable; about 60 more images of the volume carry glossed letters or minutes, not taken at full size.

## Escalation

- [ ] siblings: about 60 more images of the same volume with glosses or numbers, not used.
- [x] clear-pages: four letters with the decipherment of the time; none found for the two minutes.
- [x] known-keys: not the syllabary of 1723 (`mirandola1723`); catalogue row 582 is another envoy, 1730-1735.
- [ ] print: see "Prior art"; studies of the marriage talks not searched.
- [x] key-rebuild: 81 values deduced from the context and the alphabetical place, grade C.
- [ ] retry: once more glossed letters are copied.

## Limits

- All copyists and readers are Claude agents; blind copies are not fully independent.
- Before the protocol was written, the coordinating agent had seen all images reduced to about 1,000 pixels, held-out pages included, to know the layout.
- Hashes are local only (`verification/GEL.txt`). Instructions to the copyists are hashed there but not included, because they name local folders.
- Protocol, programs and copies are in French or carry French comments.
