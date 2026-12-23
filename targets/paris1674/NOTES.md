# Letters from Paris to Fagel's circle, 1674-1675 (Nationaal Archief 3.01.18 inv. 417)

Nationaal Archief, The Hague, archive of the Grand Pensionary Gaspar Fagel, NL-HaNA 3.01.18, inv. 417. A correspondent in Paris writes in French mixed with Dutch and hides words in numbers. His name was not found. Some letters open "Madame", others "Monsieur"; two leaves are addressed to Fagel.

**What is new and what is not**

- **The letters are known to historians.** C.-É. Levillain, "Une guerre souterraine contre Louis XIV. L'Espagne, la Hollande et les projets de révolte de 1674", *Mélanges de la Casa de Velázquez* 42-2 (2012), https://journals.openedition.org/mcv/4682, cites and prints in part letters of inv. 417, as "anon. à Fagel" (see "Comparison with Levillain 2012"). He names no writer and does not mention a cipher.
- **"New cipher" here means only this:** absent from the DECODE public list and from the catalogue of this repository on 23 December 2026. It does not mean an unknown document.
- **Already known in clear:** scan 0006 (slip), scan 0007 (letter, about 4 May 1674) and four cipher lines on scan 0004 left. The clear text of the time is on scans 0004 right, 0005 and 0006. No solution is claimed for them.
- **The key** is taken from the slip and its clear text. We did not find it published.
- **Read with that key:** scans 0014, 0016-0017, 0029-0030, 0052-0053, 0074-0076. We saw no clear text for them, but **most of the volume was not opened**, so one may exist. Of 257 cipher words, 197 are certain (77%), 59 probable, 1 not read.
- **0014 and 0016-0017 are "decoded, not read":** fewer than 60% of their cipher words are certain.

## The cipher

Homophonic, one number per letter, 101 to 199; words divided by strokes or by the clear text around them; a few codes above 200.

| a | b | c | d | e | f | g | h | i/j | k | l | m |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 101-105, 126, 127 | 128, 129, 131 | 132-135 | 136-139 | 106-110, 140-142 | 142-144 | 145-148 | 149-151 | 111-115, 152-154 | 155 | 156-160 | 161-164 |

| n | o | p | q | r | s | t | u/v | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 165-170 | 116-120, 171, 172 | 173-175 | 176, 177 | 178-181 | 182-185 | 186-189 | 121-125, 190, 191, 193 | 192 | 194, 195 | 196-198 | 199 |

The vowels come first in fives (a, e, i, o, u), then the whole alphabet in order. Codes: 201 the King, 203 the Prince [of Condé], 212 Louvois, 221 finances, 223 cavalry, 224 infantry, 282 Tournai, 308 Fagel (a gloss of the time, scans 0016 and 0017). `key.tsv` gives the ground for each value. 142 stands for e in 0007 and for f in "fond" (scan 0004 left); we cannot say whether this is a slip.

**4 and 9.** The writer's 4 looks like a q. Both blind copyists of the slip wrote 9 everywhere but noted two shapes, a straight tail and a curved one. We read the straight tail as 4. That step was taken with the clear text in view, so it is not blind.

## Test

Protocol written and hashed before scans 0004, 0005 and 0007 were opened (`verification/PROTOCOLE.md`, `hashes.txt`). The key was frozen on the slip of scan 0006 alone (33 numbers).

- One agent copied 0007 without key or clear text; another copied 0004-0005 without 0007; a third, who saw no number, key or score, said whether the clear text was that of the letter, and set the limits of each passage.
- **Single measurement: 231 of the 240 numbers with a value in the frozen key give the letter of the clear text (96.2%).** The key covers 59.4% of the 404 numbers. The rule asked for 90%, at least 60 numbers, and more than every control.
- Controls: 200 shuffled keys, three seeds; best 42.5%, 41.2% and 36.7%.
- Afterwards, with a second blind copy of 0007 (395 numbers the same of 399 and 397): 229 of 238, 96.2%.
- Afterwards, on the four lines of scan 0004 left, which had not served for the key: every number covered by the frozen key is right (46 of 46 in one copy, 50 of 50 in the other, of 84). This was not in the protocol.

Limits: an earlier survey had shown scans 0004-0007 at small size, and hypotheses on some values had been noted at that time. The agent who made the key did not open 0004, 0005 or 0007 before freezing.

## Count

Rule in `verification/REGLE-COMPTE.md`, written after decoding and before counting. A word is **certain** only if both blind copies give the same numbers, none marked doubtful, every value is known from 0006-0007 or stands in three words or more, and the letters give the word with no change.

**Third copy and fourth reader (23 December 2026, evening; the first count was known).** New rule, hashed before the third copy: `verification/REGLE-3.md`, with an addition (`REGLE-3-annexe.md`) hashed before the fourth reader. Three new agents copied all the later letters again, without key, reading or earlier copies, from the same photographs cut otherwise and enlarged. A fourth reader, equally blind, then copied 85 lines: every line with an open number or a wrong letter, and 28 others drawn at random. It was not told which was which. A number is fixed when A, B and C agree (at most one doubt, none in C), or when the fourth reader is sure and two earlier copies give the same number. A firm number that it read otherwise is open again.

- Of 1,257 numbers, 1,221 are fixed and 36 stay open. The key and the list of words did not change.
- **Certain words went from 186 to 197:** 12 gained, 1 lost (*million*, scan 0076).
- 20 of the 59 probable words have every number fixed and still differ by a letter: slips of the writer, or a wrong value. They stay probable.
- On scan 0014 the fourth reader has a firm 8 for seven middle or last figures where A, B and C have a 5 (an open S). With 8 the letters are those of the proposed words (*de, rets, altesse, etat*). The rule leaves them open: three readers of the same photograph say 5.
- Limits: all four read the same photographs, and all are Claude Opus agents. One technical repair was made after the first run of the script: numbers thrown to the end of another line were put back at their place. No reading was changed. The count did not move.

| scans | date | cipher words | certain | |
|---|---|---|---|---|
| 0007 | about 4 May 1674 | 87 | 51 | decoded, not read; known in clear at the time; 27 probable, 9 codes known from the clear text |
| 0014 | 28 May 1674 | 11 | 6 (55%) | decoded, not read |
| 0016-0017 | 25 May | 2 | 1 (50%) | decoded, not read; plus the glossed code 308 |
| 0029-0030 | 9 July 1674 | 27 | 25 (93%) | |
| 0052-0053 | undated, after 11 August 1674 | 78 | 52 (67%) | read in part |
| 0074-0075 | undated | 90 | 76 (84%) | |
| 0076 | undated | 49 | 37 (76%) | |

Most of the values marked "context" in `key.tsv` come from these same letters. The count is therefore not a test. No second reader has gone over the sense. `_check_reading.py` gives 0.42 clean sentences for the whole file and calls it "not a reading". The text mixes French and Dutch with old spelling, and has probable words in many sentences.

One gloss of the time supports the key: "Sedan" stands in brown ink over 182 140 136 127 165 (scan 0074), which the key gives as *sedan*.

## Doubts

- 5 and 8, and 6 and 0, look alike. Most doubtful numbers are of that kind; in 0014 the letters come out only with the second reading of the first copyist, which is also the fourth reader's.
- The writer slips: *price* for prince, *frasman* for fransman, *roul* for Toul, *tresueu* for Treves.
- 0052 lines 21-26: the word copied "gesonden" in clear may be "gehouden"; his h is close to an s.
- "Prisink", "Sterreberg", "Nihof" and "Danis" are given as spelled. We did not identify them.
- "conn:" before Wrangel is taken as *connétable*.
- The dates of the undated slips are not known. They lie on letters of 15 October 1674 (0052-0053) and 18 January (0074-0076).

## Comparison with Levillain 2012

Done on 23 December 2026, after `decryption.tsv`, `decryption.txt`, `key.tsv` and `reading_fr.md` had been frozen and hashed. **No reading was changed.**

| Levillain | letter cited | what he gives | in our pieces |
|---|---|---|---|
| § 19, n. 29 | 8 Nov. 1674 | short quotation: bills of exchange from Holland in Rohan's boxes | no piece of that date here |
| § 44, n. 77-79 | 4 May 1674 | four short quotations: fear of a Dutch landing, Brittany, Brest, Bordeaux | none is in 0007 or in its clear text |
| § 44, n. 80 | 13 May 1674 | one quotation: the people want peace with Holland | no piece of that date here |
| § 50, n. 91 | 9 July 1674 | three words, "insultes du peuple" | 0029 line 19 has "insultes", in clear, without "du peuple" |

- **Cipher words confirmed: 0. Contradicted: 0. Not covered: all, 87 in 0007 and 257 in the later pieces.** The article is therefore no check of the key or of the reading, for or against.
- Words such as "milice", "paix" and "Brest" occur on both sides, but in other sentences. They are not counted.
- His 4 May passages are not in 0007. He cites another letter, or leaves we did not open. A sheet lying under scan 0004 is headed "4 may de Paris", and the slip 0006, on landings on the coast, refers to a letter "de la mesme date". Our date for 0007, "about 4 May", stays an estimate.
- 9 July: he may cite another letter of that day, or quote 0029 loosely. Not settled.
- He does not say whether he read words in clear in the letters or a clear text of the time. His spelling is modernised.

## Transcription

Claude Opus agents, from images about 4,400 pixels wide, two blind copies of every cipher piece and of the clear text. For the later letters there are a third full copy and a fourth reading of 85 lines. `transcription.txt` is copy A, with a mark on the 36 numbers still open. All copies are in `verification/`. **No person has checked them.** Words in clear were not proofread.

## Prior art, 23 December 2026

- This repository at `3ad3984d`: every file with number-letter pairs (100,342 text files read) compared with this key; best agreement 31% of shared numbers, chance level. The same search finds a known key at 100%. A key shifted by a constant would not be found.
- Inv. 417 is not in the repository, in `research/nationaal_archief/`, or in `na_hits.jsonl`.
- DECODE public list, titles read: "Fagel" (90 records), "3.01.18" (85), "1674" (36), "1675" (4). No record of 3.01.18 inv. 417 or of letters from Paris to Fagel in these years.
- Literature, searched in part: Levillain 2012 (above), found after the reading was frozen. Ravaisson, *Archives de la Bastille*, vol. 7, Cauzé de Nazelle's memoirs (ed. Daudet, 1899) and L. Matte (1910) were searched as machine-read text for the names in the letters: nothing, inconclusive because the text is poor.
- **Not seen:** Klaus Malettke, *Opposition und Konspiration unter Ludwig XIV. Studien zu Kritik und Widerstand gegen System und Politik des französischen Königs während der ersten Hälfte seiner persönlichen Regierung*, Göttingen, Vandenhoeck & Ruprecht, 1976 (Veröffentlichungen des Max-Planck-Instituts für Geschichte 49), pp. 360-368. According to Levillain (notes 86 and 90), these pages print two memoirs from another Fagel archive, NA 1.10.29 inv. 447 (nos. 55 and 52), not letters of inv. 417.
- Not checked: Cryptiana, HCPortal, other studies of the Dutch agents in France in 1674.
- Neighbouring views opened: 0004-0007, 0013-0018, 0029-0031, 0051-0054, 0073-0077. Not opened: 0008-0012, 0019-0028, 0032-0050, 0055-0072, 0078 onwards.

Photographs: Nationaal Archief. No image is copied here.

## Remaining gaps

- 59 probable words and 1 not read - blocker: workable; a person could compare the 36 open numbers with the images.
- The rest of the volume - blocker: not-attempted.
- The writer's name - not identified after a partial search of the literature; Levillain 2012 leaves him anonymous. Blocker: workable; compare the hands and look for a signature or receipts in the unopened scans.

## Files

`verification/` keeps the French working names, because the files are hashed. `python3 etape2.py`, `compter3.py`, `compter-0007.py`, then `python3 build.py`, rebuild `key.tsv`, `transcription.txt`, `decryption.txt` and `decryption.tsv`; `mesure.py cle-gelee-0006.tsv paires-0007.tsv` repeats the test; `compter.py` repeats the first count, `compter3.py` and `compter-0007.py` the present ones. `lecture-suite-AVANT.tsv` is the reading before the third copy.
