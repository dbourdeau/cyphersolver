# Hamel Bruyninx to Fagel, Vienna, 7 April 1675

Nationaal Archief, NL-HaNA 3.01.18 (Fagel) inv. 275, view 0009 (right page) and view 0010 (left page). Letter of the Dutch resident in Vienna, signed, with 251 numbers on 22 lines; the rest is in clear.

**Already known in clear; no solution is claimed.** The cipher passages were deciphered at the time, letter by letter above the numbers. **The key is not new either:** it is table 76 of this folder, taken from the [report of 23 September 1673](../conference1673/NOTES.md). New here: the transcription, a test of that table on a letter it was not made from, and three word codes.

## Which cipher

The number 76 stands before three of the passages; the decipherment leaves it without a letter. The others have no indicator, and the table goes on. The numbers that follow are those of table 76: 5 = a, 10 = b, 11 = c, and so on to 31 = y. The letter adds no letter value: q, x and z (and the numbers 24 and 30) do not occur here either, nor do f (14) and w (29).

| code | gloss |
|---|---|
| 107 | keÿser (the Emperor) |
| 430 | Generael (General) |
| 468 | volck (troops) |

Each occurs once. "Generael" stands right over 430. Nothing stands over 107, which opens a new line: *keÿser* closes the line above, and the order of the words gives it. *Volck* stands just to the right of 468; the 27 before it is the *t* of *t'volck*.

**One day, two ciphers.** The letter after this one in the volume (views 0011-0013), also of 7 April 1675, is in the cipher of [heemskerck1675](../../heemskerck1675/NOTES.md), where 113 is the Emperor. That folder calls it the second letter of the day; it is second in the volume, but the present letter says that it was written after two others of the same date. That folder also noted that the present letter looks like another cipher. This is so: the table of `heemskerck1675` gives 42 of 212 letters here.

## The test

**Not a blind test.** The author of the [rule](verification/protocol_fr.md) had seen numbers and decipherment together and had recognised the table before the rule was hashed (on our machine only). What is independent is the key: it was taken from another document and stood on GitHub (pull request #3412, commit 2c22ba03d13, 23 December 2026) before the agent who wrote the rule opened this letter. It was applied as it stood, so the whole letter lies outside the text that made the key.

| table | letters right | best of 200 shuffled | all words, nothing left out (common subsequence) | best shuffled |
|---|---|---|---|---|
| **76, report of 1673** | **209 of 212 (0.986)** | 0.335 | 0.960 | 0.404 |
| 44, Wolfsen | 176 of 212 (0.830) | 0.340 | 0.800 | 0.444 |
| 36, Wolfsen | 1 of 212 | 0.137 | 0.212 | 0.284 |
| 43, Van Haren | 0 of 212 | 0.321 | 0.276 | 0.404 |
| `heemskerck1675` | 42 of 212 (0.198) | 0.278 | 0.344 | 0.408 |

The bar was 0.90, and 0.30 above the best shuffled table. Both are met. Four words, 33 numbers, were left out of the first figure, as the rule says, because numbers and decipherment differ in length or a letter of the decipherment is doubtful; they are in the second.

To run it again: `measure.py ../../key.tsv pairs.txt ../../../heemskerck1675/key.tsv`. The three codes added to `key.tsv` since do not enter the measure.

## How it was copied

Two agents, who did not have the key, copied the numbers from strips cut close above the figures; feet of some letters of the decipherment remain visible, most of all on R09. The figures agree throughout. Three doubts were settled on the image by the directing agent, who knew the table:

- R26, first number of *verstelt*: both read 38 with a doubt. It is 28 with the 2 gone over again in darker ink, like the 13 after it. With 38 the test gives 208 of 212.
- R28, last number of *gemeene*: 13; reader 2 thought of 19.
- R21, first number of *Franschen*: both read 19 without a doubt. The figure is open at the top, unlike the clerk's other 9s, and could be a badly made 14 (*f*). It is left as 19.

The clerk writes 8 in two ways, one of them like a small *n*. Two other agents copied decipherment and clear text. They differ on one letter of the decipherment (*embarassi?eren*, R30), which stays open, and on the abbreviations of the postscript. The heading, the closing formula and the signature were read by the directing agent only.

## Reading

54 cipher words. 47 are written as in the decipherment, or are codes with a gloss (0.870). The rule counts every other word as a hole:

| line | numbers give | decipherment | |
|---|---|---|---|
| R21-22 | lransen | Franschen | slip in the first figure, or a bad 14; and no *ch* |
| R23-24 | geincorpopeert | geincorporeert | slip: 23 for 25 |
| R25 | sees | seer | slip: 26 for 25 |
| R09-10 | luytenant | Lieutenant | another spelling |
| R28 | gemeyne | gemeene | another spelling |
| R29 | saeck | saecke | another spelling |
| R30 | embarasseren | embarassi?eren | another spelling, or none |

The last four make sense as the numbers have them; with them the share is 51 of 54 (0.944). Both figures are under the 95% bar, so the numbers alone are "read in part". Nothing is unknown: the decipherment gives all seven words.

## What it says

The Emperor's troops are to go from the Meuse to the Upper Rhine; the Lieutenant General pressed for it and had his way. Bruyninx has told the Court Chancellor that the Republic and the Prince of Orange will take it badly unless eight to ten thousand men stay on the Meuse until others replace them, the more so as the French now hold the castle of Liège. Spain supports him. He hopes to overcome the stubbornness of Montecuculi, who is probably the Lieutenant General of the opening lines: that is our inference. The postscript asks Fagel to pass the letter on to the Prince, because Bruyninx has no cipher with him.

## Prior art, 24 December 2026

- **This repository:** only the notes of `heemskerck1675` mention the letter, as a different cipher not looked into. Pull requests and issues searched for the volume, for Bruyninx and for Montecuccoli: nothing else. `research/sweep_2026-11-11_dutch_oai/na_hits.jsonl` line 4075 is the inventory line of inv. 274-278. The three new codes are in no key file of this folder or of `heemskerck1675`.
- **DECODE:** "Bruyninx" was searched for `heemskerck1675`: only a key of 1721.
- **Not searched:** a clear copy in the registers of the States General (1.01.02), printed editions, Cryptiana, HCPortal.

## Not checked

- No person has checked the numbers, the decipherment or the translation.
- The docket on the left page of view 0009 was not copied.

No image is copied here.
