# Lot 3: two published keys tested on earlier despatches, 1787-1789

> **Correction, 24 December 2026 (after the readings).** P2c too is **already known in clear**: a Warsaw clear copy of the despatch of 30 December 1788, received 5 January 1789, is in ZbPop 423,
> scans 566-567, at the end of the volume and out of date order. `PROTOCOL.md` (frozen, unchanged) says that ZbPop 423 begins on 10 January 1789 and that no clear copy was found: wrong for P2c.
> All 573 scan headings of ZbPop 423 have now been looked at. The only other Berlin despatches there outside 1-340 are 6 January 1789 (568-571) and a letter of 10 January 1789 (572). None is of 1787, and none of 1788 but this one.

**Status: decoded, not read, all five passages.** P1, P2c and P2d are **already known in clear**: Warsaw clear copies are in ZbPop 423. The keys are Malcolm McBratney's,
unchanged: key v8 (`zablocki1780`) and key B v3 (`jablonowski1791`). No value was added. All copyists and readers are AI agents; no person has checked anything.

## The freeze was published first
Manifest `MANIFEST_v1.sha256`, SHA-256 `df38da5378d876a2dbf3f12194c1e5d4634a15d2356a9275dce38d9f311f189f`, frozen 2026-12-24 03:02:20 UTC, posted on #1023 at
**03:05:17 UTC** (https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-8018517694). First measurement after that. `RESULT_*.json` hold only the five official runs.

## Scans left out, and why
An earlier session of ours had tried the keys on scans 4, 14, 38, 52, 101 (key B v3) and 343 (key v8), and on ZbPop 423 scan 69 and a piece in ZbPop 402. It had also noted clear words or
groups on scans 12-15, 22-23, 36-38, 48, 52, 54, 65-66, 74, 78-82, 87-88, 115, 150, 264-265, 292, 316, 320, 333-334, 348 and 367. All were excluded, with one scan on each side because its numbers may be off by one;
376-377 too (published lot). It had looked through scans 4-341 on contact sheets, so a few matches made by eye elsewhere cannot be ruled out. The passages were drawn by number with a fixed seed before this session opened an image.

## Measurements, one run each
| Test | Key | Scans | Groups | Lex score | Best of 1,000 shuffled keys | Lex test | Against the clear copy (line 65 %) |
|---|---|---|---|---|---|---|---|
| P1 (Sept.-Oct. 1789) | v8 | 353-354, 363-364, 373-374 | 1750 | 0.1543 | 0.0237 | pass | **1357/1645 = 82.5 %, pass**, rank 1 of 5,001 |
| P2a (June 1787) | B v3 | 57-58 | 427 | 0.1196 | 0.0510 | pass | none found |
| P2b (March 1788) | B v3 | 108-109 | 466 | 0.1184 | 0.0484 | pass | none found |
| P2c (30 Dec. 1788) | B v3 | 189-190 | 610 | 0.1470 | 0.0427 | pass | exists, found later; not a frozen test: 361 of 585 groups (61.7 %) in `lot4/PREPARE.txt` |
| P2d (June 1789) | B v3 | 300-301 | 592 | 0.1235 | 0.0403 | pass | **317/566 = 56.0 %, FAIL**, rank 1 of 5,001 |

* **P2d fails its frozen line.** By the protocol it stays "decoded, not read (test failed)". Counted afterwards, not a frozen figure: key B v3 gives an S or P value to only 337 of the 566 groups, and
  317 of those 337 (94 %) match. The key is the right one, but too incomplete for this passage. The lex test does not show that; the same limit must be expected on P2a-c.
* So Zabłocki used the code of Jabłonowski's despatches of 1791 himself, on the four dates tested from June 1787 to June 1789, and the later code by early September 1789.

## Reading shares
Two readers, blind to each other, with one decoy per batch. Counter: `v10_relabel.measure_text`. A strange word is a hole. Last column, counted afterwards: unmarked words that stand in the clear copy at their place, reader 1 ; reader 2.

| Test | Scan | Content | Reader 1 | Reader 2 | Record (lower) | Without names | Both alike | In the clear copy |
|---|---|---|---|---|---|---|---|---|
| P1 | 353 | No 38, end | 0.791 | 0.802 | **0.791** | 0.796 | 0.688 | 204/210 ; 214/220 |
| P1 | 354 | No 39, beginning | 0.754 | 0.773 | **0.754** | 0.775 | 0.696 | 187/199 ; 189/202 |
| P1 | 363-364 | No 43, end | 0.846 | 0.866 | **0.846** | 0.859 | 0.787 | 255/260 ; 260/265 |
| P1 | 373 | No 46, end | 0.802 | 0.801 | **0.801** | 0.830 | 0.709 | 122/128 ; 120/126 |
| P1 | 374 | No 47, beginning | 0.81 | 0.835 | **0.810** | 0.848 | 0.757 | 139/141 ; 146/148 |
| P2a | 57 | end of a despatch, June 1787 or before | 0.488 | 0.506 | **0.488** | 0.512 | 0.479 | - ; - |
| P2a | 58 | 30 June 1787, beginning | 0.582 | 0.592 | **0.582** | 0.610 | 0.586 | - ; - |
| P2b | 108 | end of a despatch, March 1788 or before | 0.497 | 0.495 | **0.495** | 0.503 | 0.476 | - ; - |
| P2b | 109 | 18 March 1788, beginning | 0.469 | 0.486 | **0.469** | 0.488 | 0.471 | - ; - |
| P2c | 189-190 | 30 December 1788 | 0.561 | 0.559 | **0.559** | 0.564 | 0.502 | - ; - |
| P2d | 300 | No 16, end | 0.51 | 0.51 | **0.510** | 0.562 | 0.503 | 96/101 ; 90/95 |
| P2d | 301 | No 17, beginning | 0.524 | 0.537 | **0.524** | 0.551 | 0.521 | 76/87 ; 76/87 |
| decoy | - | v8 shuffled | 0.074 | 0.074 | **0.074** | 0.079 | 0.000 | - ; - |
| decoy | - | B v3 shuffled | 0.078 | 0.078 | **0.078** | 0.079 | 0.000 | - ; - |

Both readers said of both decoys that they give no sense. Three P1 pieces pass 0.80 by the lower reader; none does on the words both give alike, and `_check_reading.py` rates none a reading, so all stay "decoded, not read", as in lots 1 and 2.

## A value to look at in key v8
Group **3334**, "gagné" (S) in key v8, stands five times in P1 (scan 354 twice, 374 three times). The clear copies have **été** in all five places. The digits are plain on the image where we checked (scan 374). The key's own evidence file also has "été" or "eût" at 3334 five times. The key
was not changed; this is for its author.

## Limits
* Differences between the two blind copies were not settled on the image: they are `?` (31 of 1750 groups in P1, 20 of 2095 in P2).
* The clear text used for P1 and P2d covers whole despatches, the cipher only parts of them.
* No search in ZbPop 19 and 20, in Kucharski (2000), nor by us in DECODE. A colleague's search of 24 December 2026 found no record in DECODE ("Zablocki", "Popiel", "AGAD") and no edition in two web searches.
* The briefs name the image tool as `<python>`: a local path was taken out before the freeze.

## Files
`PROTOCOL.md`, `DRAW.txt`, `PROVENANCE.md`; `transcription/` (blind copies), `CIPHER_RECORD.txt`; `RESULT_*.json`; `clear_check/` (both scorers); `decryptions/`, `packs/` (labels R71-R88 and their scans); `readings/`; `READ_SHARE.tsv`.
