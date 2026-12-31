# Van Wijngaerden to The Hague, Copenhagen, 1673-1674

Seven cipher passages in letters of the Dutch envoy in Copenhagen, D. van Wijngaerden (the last one with Le Maire), kept among the papers of Grand Pensionary Gaspar Fagel: Nationaal Archief, NL-HaNA 3.01.18 inv. 346, scans 0046, 0047, 0155, 0159, 0173, 0188 and 0194. No decipherment is written on these pages.

**These texts were not lost, and no first reading is claimed.** The letters stand in clear in the States General's registers of incoming secret letters, NL-HaNA 1.01.02 inv. 11671 (1673) and 11672 (1674). We found the copies after the decode was frozen. This folder adds the key, the transcription and the match.

## System

A 24-letter alphabet (a b c d e f g h i k l m n o p q r s t u w x y z), three consecutive numbers per letter, 28 to 99. A small number from 1 to 24, alone and followed by a point, says which letter 28-30 stands for; the count runs on from there and wraps round. It holds until the next such number. Three-digit numbers are names. Commas or gaps separate the numbers; words are usually set apart.

## Key

The rule comes from one page of the same volume, scan 0019, where the decipherment of the time is written between the lines (indicators 9 and 4). It also gives 138, 204, and 264 with 220 as a pair. The other names in `key.tsv` come from the clear copies.

## Test

Rule and measure were hashed locally before the seven passages were transcribed; there is no public registration. The first three numbers of scan 0155 ("tot") had been tried before that.

| passage | letters | true key | best of 200 keys | mean |
|---|---|---|---|---|
| scan 0155 (the registered test) | 216 | -3.120 | -4.654 | -5.471 |
| scan 0159 | 80 | -3.188 | -4.792 | -5.486 |
| scan 0173 | 57 | -3.051 | -4.632 | -5.469 |
| scan 0194 | 86 | -3.178 | -4.606 | -5.473 |

Mean log10 score of Dutch letter trigrams. The 200 control keys keep the blocks of three and shuffle the 24 letters. The corpus is the 1672-1675 Dutch readings already in this repository (`scripts/trigram_control.py`); those files also hold some English notes. The measure was run after the clear copies had been found.

## Count

- 98 words in letters: 93 come out exactly, 5 have a slip of the cipher clerk: *sodbnig* (soodanich), *sonde* (sonder), *contuntement* (contentement), *ministe* (minister), *stisitten* (stilsitten). The clear copies confirm all five.
- 14 name codes: 5 were known from scan 0019, 9 only from the clear copies.
- With the frozen key alone: 98 of 112 (87.5%), so the profile says "read in part" for the decode. The clear copies supply the rest.

A second Claude agent transcribed the seven passages blind: every number is the same.

**Count with the register (31 December 2026).** By the answer to #4889 a word that stands in a clear copy of the same message counts as read. Rule, word table and limits: `count_2026-12-31/README.md`.

| letter | cipher words | key alone | with the register |
|---|---|---|---|
| 31 October 1673 | 46 | 40 | 44 (95.6%) |
| 4 November 1673 | 22 | 17 | 19 (86.3%) |
| 9 December 1673 | 14 | 11 | 14 (100%) |

The letter of 4 November has one more code than we copied: 137 on scan 0159, line 13 ("tegens 137 sal treeden"). The register has a number there too, 105 (inv. 11671 scan 0580).

## What the comparison shows

| cipher letter | clear copy | date |
|---|---|---|
| scan 0046 | inv. 11671 scan 0078 | February 1673 (received 3 March) |
| scan 0047 | inv. 11671 scan 0079 | same letter |
| scan 0155 | inv. 11671 scan 0571 | 21/31 October 1673 |
| scan 0159 | inv. 11671 scan 0580 | 25 October / 4 November 1673 |
| scan 0173 | inv. 11671 scans 0669-0670 | 29 November / 9 December 1673 |
| scan 0188 | inv. 11672 scan 0123 | 27 January / 6 February 1674 |
| scan 0194 | inv. 11672 scans 0262-0263 | 18/28 April 1674 |

The cipher letters correct or complete the register in three places:

- Scan 0159: the register says that the King *of Denmark* "groote sommen laet aenbieden". The cipher has 265 aen 182: the King of France has large sums offered *to* the King of Denmark if he will only keep still. The register's copyist skipped a name.
- Scan 0159: the register names the Duke "van Cöln" with Wolfenbüttel; code 123 there is the Duke of Celle in all likelihood (scan 0019 opens on the "Hertoch van Cel").
- Scan 0155: "op een ander voet" is in the cipher and not in the register.

The clear pages were transcribed twice. Reader A had read the machine transcription first and knew the decode; reader K worked from the images only, without seeing the cipher or reader A's text. They agree on every word that answers the cipher.

## Transcription doubts

- 94 (scan 0047, second number) - read: 94; checked: image, decode, transcription; "waerby".
- 53 (scan 0155, "werden") - read: 53; checked: image, decode, transcription; both blind readers of 24 December 2026 give 53 first.
- 137 (scan 0155) - read: 137; checked: image, transcription; the middle digit is blotted, 157 is possible. On 24 December 2026 two more Claude agents, without key or text, read the 5000 px image: both give 157 first (65%) and 137 second. Not settled; the meaning, Ho: Mo:, comes from the clear copy and does not depend on it.
- 60 and 52 (scan 0159, "spel", "ministers") - read: 60, 52; checked: image, decode, transcription.
- 6 (scan 0194, second indicator, blotted) - read: 6; checked: image, decode, transcription; the only one of the 24 that gives Dutch.

## Prior art, 23 December 2026

- This repository, its issues and pull requests: nothing on these letters. The harvest of 11 November 2026 has the inventory line of inv. 346 as a raw hit (`research/sweep_2026-11-11_dutch_oai/na_hits.jsonl`, line 4081), never made a lead. The `new cipher` credit is asked under the rule in issue #2630. A note in `research/leads.json` says that inv. 346-370 (Wijngaerden and others) are "partly in cipher", with no scan and no key. Catalogue 377 is another cipher (Wijngaerden 1671-72, 1.01.02 inv. 12586). Issue #3244 (Rumpf, inv. 367) describes a system of the same family; it is not ours and is not used here.
- DECODE, public search: no record for Wijngaerden; the "Fagel" records are the 18th-century keys of 1.10.29 inv. 5345 and States General letters of other years.
- Printed editions: two web searches found nothing; no edition was opened.

## Remaining gaps

- Scan 0194 has nine more name codes inside the clear text between the two passages copied here, in this order: 182, 204, 264, 204, 265, 181, 204, 264, 112 (seen on the image in the review of #3307). They are not in `transcription.txt` or in the counts above. The frozen key knew five of them (204 three times, 264 twice). With them the frozen key gives 103 of 121 words (85.1%), and 20 of 25 (80%) for this letter.
- Only the passages on the seven scans are done. The rest of inv. 346 was looked at in reduced images only.
- Looked at in reduced images, for more letters in this key: inv. 345 (Wijngaerden to the States of Holland, 66 scans) and inv. 352 (le Maire, Copenhagen, 1672-79, 198 scans). No cipher seen. In inv. 346, the letter of Beaumont of 2 May 1673 (scans 0104-0107) is in another cipher and has a decipherment of the time. Inv. 347 was not looked at.
- The small gloss on scan 0019 is hard to read in places (`verification/gloss_0019_second_reader.txt`).

No image is copied here.
