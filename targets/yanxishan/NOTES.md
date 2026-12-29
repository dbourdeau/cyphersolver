# yanxishan: Yan Xishan papers, Academia Historica (Taipei), private four-digit codes

Status: attempted, open (key only, partial; class: not read). Two telegrams carry the plaintext written over their code groups, and from them we paired groups with characters in three private codes (今密, 平密, 備密). A third telegram (116-010108-0478-062, code 真密) is **not read**: the tables cover at most 1 of its 20 groups, which is chance level. Nothing was sent anywhere. No review record and no claim of a first break is made.

## Documents (Academia Historica, Yan Xishan papers, 116-010108-...)
- **0725-028**: Li Zongren to Jia Jingde, relayed by Wang Yicheng, 3 pages. Address and closing groups are in the public telegraph code. Wang's cover text is in 今密 (envelope), Li's text in 平密 (body). The file copy 錄存 0178-066 names both codes. The date is not settled: the catalogue and the copy say December 1936, but the item sits in a volume for 1930 and its fighting around Yueyang and Hengyang fits 1930.
- **0564-004**: Zhang Rupin to Taiyuan, 13 January 1926, 2 pages, code 備密, quoting a telegram sent in 濟密. The file copy 錄存 0097-004 names both codes.
- **0478-062**: Zhang Xiyuan to Wu Peifu, received 31 October 1924, code 真密, 20 groups, no plaintext. **Not read.**

## What was done
1. First reading of the digits (reader A) and tables from the glossed items: `single-reader-frozen/`.
2. Criterion and prediction written and hashed before any table touched 0478-062: `criterion-frozen/`.
3. Second reading of the same captures, blind to the first and hashed before comparison: `second-reading-frozen/`.
4. Consensus tables: level 1 = same four digits and same character in both readings (今密 8, 平密 20, 備密 45 pairs); level 2 = completed from both readings, to be confirmed. 78 positions disagree and are listed, not resolved (`consensus-frozen/DESACCORDS.tsv`). The main tables are `consensus-frozen/TABLE-CONSENSUS-*.tsv`; reader A's tables are an appendix.
5. Test on 0478-062 with the hashed criterion (coverage >= 0.85, >= best random table + 0.30, plausible sentence): 今密 0/20, 平密 0/20, 備密 1/20 (1731 辦), union 1/20, at every level. **Fails**, as predicted in writing (`consensus-frozen/PREDICTION.md`, `RESULTATS-4.txt`).

## Supplement of 29 December 2026 (PR #4974)
Partial tables of three more private codes from ten glossed telegrams (心密 244 groups, 昌密 81, 通密 of 1926 116, of which 29 doubtful), and failed tests on three telegrams of 1924 without plaintext: [contributor_dudout_2912/](contributor_dudout_2912/NOTES-supplement.md). Nothing more is read.

## Limits
- Both readers are models working from the same captures: a shared error is possible. Agreement on digits is 85-93% in the private-code parts.
- Many digits lie under the ink of the plaintext (`?`). Reader A had seen the target groups before the first tables were frozen.
- Plaintext check: the file copies confirm the characters (not the digits) in most positions; they may derive from the same decoding.
- Twenty groups make a very fragile test. A failure says the three tables do not read 真密; it says nothing against the tables.
- The column headers and statuses of the TSV files are in French (kept as frozen).
- Needed: full-resolution originals (in particular the character 仁, 3172 or 3173, three positions) and any other message in 真密.

## Public code
The public-code parts use the table in `targets/sunyatsen` (`tw.csv`, `cn.csv`); it is not copied here. Reader A's 23 complete public groups all match it; none of the complete private-code groups does.

## Not in this folder
- **Images.** Seen in a browser on the Academia Historica site, for private use; none is included.
- **Original scripts.** The frozen programs (`mesure.py`, `tables.py`, `construire.py`, `lancer_mesure.py`, `ctc.py`) hold absolute local paths and are not included; their SHA-256 are in `consensus-frozen/GEL-AVANT-MESURE.sha256` and `PREDICTION.md`. `scripts-portable/` has copies that differ only in paths (see its README); `lancer_mesure_portable.py` replays the test on the consensus tables and gives exactly `consensus-frozen/RESULTATS-4.txt`, and `construire_portable.py` rebuilds the consensus tables byte for byte. The first-pass programs (`tables.py`, `mesure_v3.py`, `v2.py`, `v3.py`) need first-pass files that are not here and are not replayable. Manifest lines naming files that are not here cannot be checked.

## DECODE
A search of the DECODE metadata (28 December 2026) found no record for these three catalogue numbers, the copies 0178-066 and 0097-004, the code names 真密, 備密, 濟密, 平密, 今密, or "Academia Historica". The control search on a non-Chinese record did return a result; there was no control in Chinese characters, so the search may miss records. No DECODE image was opened.

Credit: Academia Historica (documents and file copies). Readings and tests by Brice Dudout with Claude agents.
