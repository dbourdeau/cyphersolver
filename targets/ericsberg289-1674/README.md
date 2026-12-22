# Karl XI to Bengt Oxenstierna, Stockholm, October-December 1674: cipher numbers and period glosses (`ericsberg289-1674`)

Four letters of King Karl XI of Sweden to his extraordinary legate Bengt Oxenstierna at Vienna, in the volume *Karl XI:s brev till Bengt Oxenstierna* of the Ericsberg archive:

> Stockholm, Riksarkivet, Ericsbergsarkivet, *Svenska kungliga autografer, kronologiskt*, SE/RA/720266/01/Vol. 282-302/289 (IIIF manifest `https://lbiiif.riksarkivet.se/arkis!A0040370/manifest`, 408 images).

| Letter | Images with cipher numbers | Numbers | Distinct (clean strings, reader A) | Reader agreement on the number strings |
|---|---|---:|---:|---|
| 21 Oct 1674 (begins before image 108) | 109, 111, 112 | 535 | 155 | 512 of 535 (95.7%) |
| 30 Oct 1674 | 123, 126, 127 | 397 | 141 | 387 of 397 (97.5%) |
| 18 Nov 1674 | 128, 129, 130, 131, 132 | 757 | 184 | 738 of 757 (97.5%) |
| 2 Dec 1674 (begins on 133) | 135 | 72 | 56 | 61 of 72 (84.7%) |

The cipher is a run of dot-separated numbers (11 to 3525, two to four digits) mixed with clear Swedish. Over many groups of numbers a contemporary hand, not identified, wrote an interlinear gloss (a word or fragment). **No clear text of these letters is known to us and none was found in images 108-136, so nothing here is a decryption or a reading.** Images 133, 134 and 136 carry the clear text of the letter of 2 December; only 135 has numbers.

## What is in this folder

| File | Content |
|---|---|
| `transcription_1674-10-21.txt`, `transcription_1674-10-30.txt`, `transcription_1674-11-18.txt`, `transcription_1674-12-02.txt` | The numbers and glosses of each letter as written by two readers (A and B), side by side and not merged. The clear text between the groups is not transcribed. |
| `disagreements.tsv` | Every position where A and B differ (61 rows: 21 + 11 + 19 + 10 rows; 63 differing positions, 23 + 11 + 19 + 10, plus one string written identically but doubtful by both readers on 2 Dec). |
| `human_check_211.tsv`, `human_check_211_rule.md` | A person's re-reading of 20 positions where A and B differ (letters of 30 October and 18 November): readings, status (18 probable, 2 doubtful) and the tie-break rule, written after the answers were known. Not applied to any other file. One person has checked 27 positions against image crops, 7 of them controls where the two readers agree; nothing else in the transcriptions has been checked by a person. |
| `key.tsv` | **Partial table (version 2), validated against contemporaneous glosses only**: 151 numbers with a learned value (learned on the letters of 21 Oct, 30 Oct and 18 Nov). Not a key to the letters. |
| `key_v1_used_for_D.tsv` | Version 1 of the table (123 numbers, learned on 21 and 30 Oct), as used for the measurement of 18 Nov. |
| `measurement_D/` | The pre-registered one-shot measurement on the letter of 18 November (protocol, hashes, scripts, frozen inputs, raw output). In French, as run. |
| `measurement_E/` | The pre-registered one-shot measurement of table version 2 on the letter of 2 December (protocol, hashes, scripts, frozen inputs, raw output). In French, as run. |
| `measurement_P112_inconclusive/` | An earlier measurement, on image 112 alone, that **did not reach its criterion** (not conclusive). In French, as run. |
| `NOTES.md` | Method, results, limits and failures. |
| `profile.json` | Machine-readable profile (class: not read; key: partial). |

## Result in four lines

1. Two readers who read the images independently agree on 95.7%, 97.5% and 97.5% of the numbers of the first three letters and on 84.7% (61 of 72) of those of the letter of 2 December; the disagreements are listed.
2. A table of 123 numbers (version 1), learned from the glosses of the letters of 21 and 30 October, predicts the glosses of the letter of 18 November (held out until one measurement) at 0.629 (reader A) and 0.581 (reader B) against at most 0.22 for controls; the criterion fixed beforehand was met for both readers. This is a **partial table validated against contemporary glosses**, not a reading of the cipher.
3. A second portion held out until then, the letter of 2 December (image 135: 18 glossed groups and 33 to 37 known numbers per reader), was then measured once with table version 2 (151 numbers, learned on 21 Oct, 30 Oct and 18 Nov): agreement 0.649 (A) and 0.667 (B) against at most 0.273 for controls; the criterion fixed beforehand (at least 0.50, control + 0.15, at least 30 known numbers) was met for both readers. The portion is very small, and if each gloss is attached to the neighbouring group the agreement falls to the level of the controls or below.
4. It is weaker than it sounds: a gloss is not a clear text, its hand is not identified, two thirds of the glosses measured on 18 November and 2 December are marked doubtful, whole words (single numbers over a word) are almost never predicted, and an earlier measurement on image 112 alone was not conclusive.

## Images

No image of the Riksarkivet volume is reproduced in this folder or in this repository; the folder gives the shelfmark and image numbers only. Images: Riksarkivet, Stockholm.

Prepared with Claude agents, for Brice Dudout.
