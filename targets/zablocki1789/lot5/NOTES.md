# Lot 5: eight whole despatches, same keys

**Status: decoded, not read, all eight.** Nos 34, 40, 41 and 42 of 1789 are **already known in clear** (Warsaw clear copies, ZbPop 423). For the four of 1787-1788 no clear copy was found, in a limited search.
Keys unchanged: **Malcolm McBratney's** key v8 (`targets/zablocki1780`), and key B v4 (`lot4/key`), which completes **his** key B v3 (`targets/jablonowski1791`). No value was added. All copyists and readers are AI agents; no person has checked anything.

## The freeze is local
`MANIFEST_v1.sha256`, SHA-256 `ff59c920c70a532e08129f8ee725729f21f8ccc75503c010c86216ba46a20f05`, 24 December 2026 23:28:12 UTC, committed locally before any key was applied and **not** published first. `measure.py` therefore ran as a dry run:
by the rule of the repository these are working measurements, not held-out evidence. The key tests of record stay those of lots 3 and 4. One run each; nothing was repeated.

## Measurements
| Test | Despatch | Scans | Groups | With an S or P value | Lex score | Best of 1,000 shuffled keys | Against the clear copy (line 65 %) |
|---|---|---|---|---|---|---|---|
| A34 | No 34, 18 Aug. 1789 | 345-346 | 517 | 442 of 517 | 0.1405 | 0.0325 | 373/493 = 75.7 % |
| A40 | No 40, 12 Sept. 1789 | 356-357 | 808 | 697 of 808 | 0.1432 | 0.0216 | 603/760 = 79.3 % |
| A41 | No 41, 15 Sept. 1789 | 358-359 | 854 | 729 of 854 | 0.1465 | 0.0285 | 635/809 = 78.5 % |
| A42 | No 42, 22 Sept. 1789 | 360-361 | 1312 | 1165 of 1312 | 0.1733 | 0.0254 | 1015/1241 = 81.8 % |
| B1 | 20 Nov. 1787 | 71-72 | 392 | 311 of 382 | 0.1723 | 0.0553 | none found |
| B2 | 29 Jan. 1788 | 92-94 | 1268 | 989 of 1224 | 0.2234 | 0.0328 | none found |
| B3 | 5 July 1788 | 143-144 | 462 | 372 of 444 | 0.2690 | 0.0423 | none found |
| B4 | 4 Oct. 1788 | 163-164 | 897 | 719 of 854 | 0.2563 | 0.0324 | none found |

All pass the lines set in `PROTOCOL.md`; the four A pieces rank 1 of 5,001 in all four control runs (best control 27.0 %, `clear_check/`). In the B rows nulls are left out of the fourth column. The lex test says that the key is the right one, not that a text is read.

## Words read
Two readers, blind to each other, with one decoy per batch. Counter `v10_relabel.measure_text`. Full table: `READ_SHARE.tsv`.

| Piece | Words, holes, reader 1 | Words, holes, reader 2 | Reader 1 | Reader 2 | Record (lower) | Without names | Both alike | Unmarked words in the clear copy |
|---|---|---|---|---|---|---|---|---|
| No 34 | 307, 115 | 307, 117 | 0.727 | 0.724 | **0.724** | 0.738 | 0.628 | 238/249 ; 247/257 |
| No 40 | 472, 188 | 476, 183 | 0.715 | 0.722 | **0.715** | 0.728 | 0.651 | 383/400 ; 399/416 |
| No 41 | 500, 191 | 497, 194 | 0.724 | 0.719 | **0.719** | 0.743 | 0.668 | 414/428 ; 418/431 |
| No 42 | 755, 241 | 752, 241 | 0.758 | 0.757 | **0.757** | 0.766 | 0.691 | 637/652 ; 647/664 |
| 20 Nov. 1787 | 192, 67 | 189, 67 | 0.741 | 0.738 | **0.738** | 0.779 | 0.714 | - |
| 29 Jan. 1788 | 631, 223 | 622, 226 | 0.739 | 0.733 | **0.733** | 0.757 | 0.710 | - |
| 5 July 1788 | 242, 71 | 241, 71 | 0.773 | 0.772 | **0.772** | 0.806 | 0.758 | - |
| 4 Oct. 1788 | 453, 133 | 447, 133 | 0.773 | 0.771 | **0.771** | 0.799 | 0.742 | - |
| decoy, v8 shuffled | 63, 787 | 63, 787 | 0.074 | 0.074 | 0.074 | 0.076 | 0.000 | - |
| decoy, B v4 shuffled | 69, 854 | 69, 854 | 0.075 | 0.075 | 0.075 | 0.075 | 0.000 | - |

"Words" is what the counter reads as text; holes are counted apart. None reaches 0.80. Both readers called both decoys senseless.
Where a value from the bare number of a lettered group occurs several times in an A piece, both readers marked every occurrence as a hole, because the pack does not say which one it is. This lowers the A shares.

## What the four despatches without a known clear copy are about
From both readings, holes and guesses included; not checked by a person.
* **20 November 1787.** Suspicions spread against Count Manuzzi; Prince Antoine Sułkowski dispels them with Princess Ferdinand. Alvensleben is to replace a minister, by the readers' guess Thulemeyer at The Hague.
* **29 January 1788.** Answer to the King, point by point, on Prince Sułkowski's loan from the bank of Berlin: interest, mortgages moved to the bank, a project for the King's treasury. No sign of a secret understanding between the Emperor and the King of Prussia.
* **5 July 1788.** Duke Frederick of Brunswick has asked for a letter; Schulenburg leaves to inspect the bank's counting-houses, some say incognito for Vienna; the dowager Princess Sułkowska has come and will hardly obtain anything.
* **4 October 1788.** Berlin not quite satisfied with Buchholtz; Lucchesini's departure delayed by the coadjutor of Mainz at Potsdam; why Schulenburg will not go to Warsaw; Goltz sent to Prince Sułkowski; an aide-de-camp of Count Ogiński, by the readers' guess, has passed through.

## Limits
* Cipher copies: 3,429 of 3,491 groups (A) and 2,991 of 3,019 (B) agree with no doubt mark; the rest are `?` (90) and were not settled on the image. Clear copies: 2,220 of 2,223 words agree.
* Clear copies of the B pieces: ZbPop 13 and 423 were looked at scan by scan in lot 4, 372 and 373 only sampled, 19 and 20 not seen. A clear copy may well exist.
* Kucharski (2000) and the editions named in `../NOTES.md` were not consulted. Nothing here is called unpublished.
* Copyists and readers are one model family and can share errors. The decoy readings were marked by script after the readers had found no sense in them. One reader listed the names of the files in the parent folder, and says it opened none.
* Not done: the rest of scans 4-376.

## Files
`PROTOCOL.md`, `DRAW5.txt`; `transcription/` (blind copies); `CIPHER_RECORD.txt`, `CLEAR_RECORD.txt`; `DRYRUN_*.txt` (the output of `measure.py`, unchanged; written as `RESULT_*.json`, the name in the frozen protocols, and renamed on 25 Dec 2026 as in the other lots, because `tools/holdout/check.py` takes every such JSON file for a held-out result); `clear_check/`; `decryptions/`, `packs/` (labels: `packs/MAP_*.tsv`); `readings/`; `READ_SHARE.tsv`; `tools/`.
