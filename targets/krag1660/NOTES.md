# krag1660 (Catalogue #5490): Frederick III's Chancery to Otto Krag and Gosche von Buchwaldt, Dispatch No. 12 (1660)

Status: attempted, open (decoded in part; real-word share 289/454 = 0.6366 across Frames 21r-22l; classified as `not read` / `decoded, not read`).

## Document and Archival Context

Catalogue #5490 is an undated 1660 Danish diplomatic dispatch (headed `12`, left margin `Otte Krag Buchwalt`) from King Frederik III's chancery in Copenhagen to the Danish envoys Otto Krag and Gosche von Buchwaldt in The Hague during the Dano-Swedish War (1658-1660). Shelfmark: Rigsarkivet, TKUA Speciel del, Nederlandene 8-27, Akter og dokumenter vedr. det politiske forhold til Nederlandene 1660-1665, Arkivalieronline unit 261375, frames 21r-22l, dispatch no. 12. Both pages are transcribed from full-resolution scans (`48900072` 4416x3436 and `48900073` 4435x3436, `982` numeric groups across `223` distinct types, plus 2 closing clear Danish lines on Frame 22l). No contemporary decipherment or clear copy exists for Dispatch No. 12.

## Prior Work and Credits

Brice Dudout identified unit 261375 Dispatch No. 12 (lead 4015, Issue #1193) and established the 1660 Danish Hague cipher family (`research/dudout_tkua_copenhagen_2026-12/buchwaldt1660/KEY.json`, 2 Dec 2026; unit 261383 `v360d`/`v361g` glosses). Both `new cipher` and `key or decipherment used` are credited to `dudout` in `profile.json`.

## Cipher System

Two-stratum numerical cipher with dot-separated groups and interspersed clear Danish/French words:

1. **Stratum 1 (1-99):** Three-series alphabetical homophonic substitution (`a-z`), with multiples of 5 (`5, 10, ..., 95`) as nulls.
2. **Stratum 2 (100-2025+):** Alphabetically ordered 3-4-digit Danish/French diplomatic nomenclator (`150 acceptation < 170 af < 175 alle < 177 ald < 188 ambassadeurerne < 190 anden < 191 andre < 206 at < 523 de < 524 den < 525 det < 526 denne < 532 depute < 538 der < 589 england < 591 engelske < 599 en < 606 eftersom < 611 eller < 623 er < 670 franske < 709 for < 779 gottenburg < 810 giffue < 845 hubert < 860 hage < 861 holland < 876 holland < 877 hollandske < 887 hafuer < 891 hans < 914 her < 981 i < 989 icke < 1077 kand < 1084 komme < 1090 kongen < 1097 kunde < 1173 ligemaade < 1242 med < 1252 mens < 1253 meget < 1316 nu < 1341 oc < 1345 offuer < 1355 om < 1375 os < 1441 paa < 1702 sverrig < 1704 suenske < 1717 saa < 1725 sagen < 1744 sig < 1776 som < 1835 trondhiem < 1873 tid < 1874 til < 1899 tractat < 1978 wed < 1984 were < 1989 wi < 2000 woris < 2023 wilde`).

## Pre-Registered Holdout, Post-Hoc Key Expansion, and Reading Check

- **Pre-Registered Holdout (`verification/RESULT_v1.json`, untouched):** The pre-registered blind holdout on `p1_L31..p1_L40` **failed** (`lex = 0.1466` vs controls mean `0.0985`, `z = 0.81`, best control `0.4046`, bar `0.5546`, `NOT VALIDATED`). `tools/holdout/check.py krag1660` confirms manifest/commit integrity (`result: valid`).
- **Post-Hoc Expansion:** After the pre-registered holdout failed, `key.tsv` was expanded post hoc to `144` entries by aligning Letter A (`unit 261375`, `frames 5r-9r`, Blocks 1-4), harvesting unit `261383` glosses (`1704 = suenske` verified at 12x), adding bounded Stratum-1 homophones (`41=h, 43=k, 64=y`), and refactoring `reading.md`/`replay.py` to strict zero-shard page-level continuous streams.
- **Statistical Validation (`docs/_validate.py`, `da-modern`):** `875` read tokens (`111` unread), `126` types (`6.94` tokens/type), score `-2.882` vs random keys mean `-4.463` (`z = 9.5`, `p = 0.005`), verdict `underdetermined`.
- **Exact Verbatim `docs/_check_reading.py krag1660` Output:**

```text
not a reading  0.122  6/49 sentences  holes 0.224  None reading  tr=y  decryption.txt  [decoded, not read]
not a reading  0.045  2/44 sentences  holes 0.526  da reading  tr=y  reading.md  [decoded, not read]
target: clean share 0.122, worst rigsarkivet-tkua-261375-f21r-f22l 0.122, shapes {'reading': 1}, translated 1/1, plus 1 decoded, not read
```

Because `docs/_check_reading.py` reports `not a reading` and unanchored nomenclator codes still break sentences into phrases (strict zero-shard real-word share `289/454 = 0.6366`, `0` non-words counted as read), this target is classified as `not read` (`decoded, not read`).

## Transcription doubts

- `89` (p1_L05) - read: 89; checked: image, decode, transcription; corrected from 889 on 4416x3436 12x recheck plate (anlangendis).
- `58` (p1_L20 & p1_L33) - read: 58; checked: image, decode, transcription; corrected from 56 on 4416x3436 12x recheck plate (fundament, amuserit).
- `57` (p2_L31) - read: 57; checked: image, decode, transcription; corrected from 54 on 4435x3436 12x recheck plate (tilstand).
- `73` (p2_L34) - read: 73; checked: image, decode, transcription; corrected from 43 on 4435x3436 12x recheck plate (pengemiddel).
- `97.21.58...16` (p2_L40) - read: 97, 58, 16; checked: image, decode, transcription; corrected from 94/56/71 on 4435x3436 12x recheck plate (instruction).

## Remaining gaps

- Unanchored codes across Frames 21r-22l (95 distinct 3-4-digit nomenclator types [107 tokens] and 3 open Stratum-1 types [4 tokens]) - blocker: open-codes; Letter A (frames 5r-9r, Blocks 1-4) and unit 261383/261380 glosses have been aligned and mined, and remaining singletons require additional 1660 Hague witnesses.

## Escalation

- [x] siblings: Downloaded and inspected unit 261380 (#5491-#5493) and unit 261383 glossed pages (v358, v360, v361, v365); verified 1704=suenske at 12x.
- [x] clear-pages: Completed full clear-to-cipher alignment of Letter A (unit 261375 frames 5r-9r, Blocks 1-4); no clear copy exists for Dispatch No. 12.
- [x] known-keys: Matched and extended buchwaldt1660/KEY.json, Letter A, and unit 261383 glosses to 144 entries.
- [x] print: Checked Laursen treaty edition, DECODE, Cryptiana, Lasry GL.htm, and cyphersolver sweep records; no published edition of Dispatch No. 12 found.
- [x] key-rebuild: Completed bounded Stratum-1 homophones (41=h, 43=k, 64=y), 12-locus 4.4K audit, and strict zero-shard page-level reading/replay.
- [x] retry: Retried all 982 numeric groups across Frames 21r-22l; remaining open codes stay marked [?code] and unresolved spelled fragments stay marked [?raw].
