# Lot 4: key B completed (v4), tested on pages of 1787-1788

**Status: decoded, not read (all passages).** Key B v4 completes **Malcolm McBratney's** key B v3 (`targets/jablonowski1791`). All copyists and readers are AI agents; no person has checked anything.

## The freeze was published first
`MANIFEST_v1.sha256`, SHA-256 `34f97c766000480e648b4be9a44a0d9b41dff10d97ee49035c0110015a1e72db`, frozen 2026-12-24 04:04:47 UTC, posted on #1023 at **04:30:07 UTC**
(https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-8020525730). First measurement after that. No value was added or changed since.

## Measurements, one run each
| Test | Scans | Date | Groups | Lex score | Best of 1,000 shuffled keys | Lex test | Groups with a value, v3 -> v4 | Against the clear copy (line 65 %) |
|---|---|---|---|---|---|---|---|---|
| T1 | 68-69 | 6 Nov. (end) and 20 Oct. 1787 | 481 | 0.2293 | 0.0475 | pass | 263 -> 390 of 464 | none found, see below |
| T2 | 96-97 | 12 Feb. 1788 (end) | 679 | 0.2051 | 0.0362 | pass | 377 -> 544 of 653 | none found |
| T3 | 132-133 | 3 June (end) and 10 June 1788 | 839 | 0.2170 | 0.0288 | pass | 482 -> 684 of 799 | none found |
| T4 | 166-167 | 21 Oct. 1788 (end) | 585 | 0.2293 | 0.0461 | pass | 294 -> 445 of 554 | none found |
| T5 | 227-228 | 28 Feb. 1789, whole | 969 | 0.2349 | 0.0494 | pass | 571 -> 754 of 927 | **721/924 = 78.0 %, pass**, rank 1 of 5,001 in all four control runs |

* The comparison announced in the protocol: key v3 on T5 matches 545 of 924 groups (59.0 %), under the line. The completed key gains 176 groups there.
* On T5, 721 of the 754 groups with a value match (95.6 %). The rest of the loss is missing values.
* Only T5 shows how complete the decoding is. The lex test on T1-T4 says that the key is the right one, not that the text is read. T5 is of 1789, as most of the training text is; T1-T4 are older.

## The key
`key/key_B_v4.tsv`: 519 codes with a value (S 453, P 66) against 218. The column `in_v3` gives Malcolm McBratney's value and status. `key/strict_audit_v4.tsv` is the key as his unchanged scripts make it (S 330, P 67); one rule was changed, the alphabetical audit (`tools/audit_v4.py`).
Known weak points: 620 = votre stands at only 26 of 52 places, because the clear copies write VMté; it is kept from v3. 3758 is printed "eprusse", what the alignment left of "roi de Prusse". Codes 2082 (moi), 1185_a (fi) and 455-480 (re-, ro-) have several neighbours with the same letters. Rare names rest on two or three places.

## Which volumes were looked at for a clear copy of T1-T4
"None found" means this and no more:
* **ZbPop 13** (428 scans): the top of every scan was looked at. It holds the originals only: cipher, some with passages in ordinary script. The test scans and the scan on each side were seen whole, as thumbnails: no clear text.
* **ZbPop 423** (573 scans): the top of every scan was looked at. Its Berlin despatches are of 1789, but for 30 December 1788.
* **Not looked at scan by scan**: ZbPop 372 (1790, 928 scans; 1-309 on contact sheets, the rest one scan in twenty) and 373 (1791, 613 scans; one in twenty). A stray piece of 1787-1788 there is possible: that is how 30 December 1788 turned up in 423.
* ZbPop 402 (Petersburg papers of 1780-1785, 228 scans; tops of all scans), 63 (1791-1792) and 429 (Dresden, 1791-1792) are other correspondences, looked at by an earlier session, not again for this.
* **Not seen at all**: ZbPop 19 and 20 (Berlin, 1780-1785 by the inventory) and every unit we do not hold. No volume was read in full, page by page.
So a Warsaw clear copy of T1-T4 may well exist: the cabinet deciphered such despatches, and those of 1789 are kept.

## Reading: one reader only, no figure of record
The protocol asks for two blind readers. **The first was stopped by a safety filter of the AI provider before it wrote any reading; it was not run again and nobody took its place.** So there is one reading, no figure of record, and no state above "decoded, not read".
Counter: `v10_relabel.measure_text`, on that one reading (`READ_SHARE_ONE_READER.tsv`).

| Test | Scan | Content, from the one reading | Words | Holes | Share | Without names |
|---|---|---|---|---|---|---|
| T1 | 68 | The King of Sweden honours his minister Carisien; a princess knights him with three strokes of the sword | 82 | 29 | 0.739 | 0.757 |
| T1 | 69 | Foreign ministers shocked by Hertzberg's memoirs read at the Academy; a pamphlet in reply is suggested | 164 | 43 | 0.792 | 0.792 |
| T2 | 96-97 | Prince Antoine's loan and the favour his wife enjoys with the queen; a supposed Russian loan called unfounded | 356 | 118 | 0.751 | 0.786 |
| T3 | 132 | Marshal Potocki awaited; Count Brühl's loan; the salt convention; Czartoryski leaves for Pyrmont | 257 | 71 | 0.784 | 0.801 |
| T3 | 133 | A former Prussian colonel recruits in Poland for Duke Frederick of Brunswick | 171 | 51 | 0.770 | 0.781 |
| T4 | 166-167 | A proposal of mediation; Möllendorf and the Duke of Brunswick named to commands; the corps for Holstein; an armistice | 285 | 118 | 0.707 | 0.745 |
| T5 | 227-228 | A go-between and Bischofswerder; General Schlichting comes for the former directors of the dissidents. Already known in clear | 465 | 185 | 0.715 | 0.782 |
| decoy | - | shuffled key: the reader wrote every group as a hole | 27 | 332 | 0.075 | 0.076 |

* On T5, 376 of the 399 words this reader left unmarked stand in the Warsaw clear copy at their place (94.2 %).
* Names in the summaries are partly the reader's guesses; in the reading they carry `[?]` or brackets.
* The decoy was weak: groups without a value keep their number in it, and the reader noticed the same run of numbers as in another piece. It says it used this for nothing.
