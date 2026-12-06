**zablocki1792 near-miss pass: result (measured once, 6 Dec 2026, under issuecomment-7440157376 and amendments 1-3)**

Counter: measure_1792.py 85d82c7d...fc86 (v10_relabel measure_text 20c1a062...1fb1, v2_score cd3f63d5...c553b2c). Share = 1 - (holes + doubtful)/(words + holes), per piece, never pooled. s6_measure FREEZE.txt 53715a10e8d2c9685e35e8eeaf0a7ea947451636255d8bdb6dd5861495d2d5b5; MEASURE_1792.tsv 2920ad7fc1679a866360db8fe13292fecbfada834e40891b874791e456219b2a; stamp manifest e79c08415333adc8d38b9b40622eae9898a6938671e9010776488f326361451b (Sectigo + OTS; FreeTSA returned 502/504, to be re-stamped).

**Bottom line:** 34 of 39 pieces clear the 65% line; none reaches the 95% read bar. 298slip fails (0.622; 23 words). Four pieces fail lint v1.1 and are not measured (271, 272, 289, 291: counted as not read, amendment 3).

| Piece | Share | | Piece | Share | | Piece | Share |
|---|---|---|---|---|---|---|---|
| 248 | 0.863 | | 267 | 0.869 | | 286 | 0.778 |
| 249annex | 0.813 | | 268 | 0.818 | | 288 | 0.831 |
| 258 | 0.853 | | 269 | 0.849 | | 289 | lint fails |
| 259 | 0.862 | | 270 | 0.831 | | 290 | 0.752 |
| 260 | 0.856 | | 271 | lint fails | | 291 | lint fails |
| 261 | 0.837 | | 272 | lint fails | | 292 | 0.808 |
| 262 | 0.827 | | 273 | 0.825 | | 293 | 0.823 |
| 263 | 0.856 | | 274 | 0.824 | | 294 | 0.745 |
| 264 | 0.852 | | 275 | 0.817 | | 296 | 0.842 |
| 265 | 0.874 | | 279 | 0.842 | | 297 | 0.807 |
| 266 | 0.845 | | 280 | 0.843 | | 298a | 0.827 |
| | | | 282 | 0.922 | | 298slip | 0.622 FAIL |
| | | | 284 | 0.859 | | 298b | 0.844 |
| | | | 285 | 0.764 | | 300 | 0.789 |

Words, holes and arithmetic per piece are in MEASURE_1792.tsv (e.g. 248: 1 - (101 + 0)/(634 + 101) = 0.863). Doubtful = 0 for every piece. The PR #1280 first-pass figures (0.746-0.922) are given beside each in REPORT_TABLE.md; this pass does not replace them.

**Decoy check C5 (8 decoys under permuted keys):** R06 0.000, R09 0.452, R13 **0.619**, R20 0.468, R30 0.000, R34 0.000, R38 0.452, R45 0.000. R13 (batch 3) is at or above 0.50, so batch 3 (real pieces 266, 267, 268, 269, 270) goes to a fresh reader; both figures will be reported and this first figure stays of record.

**Caveat we want on record:** three other decoys sit at 0.45-0.47 because their readers, while judging the text "not French", left whole key-word values unbracketed, and the counter scores those as read. So on this counter a meaningless text can reach about 0.45-0.62, and real pieces sit at 0.75-0.92. The gap is real but narrower than the share alone suggests; the share should not be read as "percent of the despatch understood".

Disclosures: readers were 8 fresh blind Opus 5.5 agents; some used a shared scratch folder outside their batch folder (two saw another reader's file names or a few lines of code; none reports opening another batch's readings); no reader ran the lint itself; Transkribus dropped and Grok not counted; Gerlach, Starhemberg and Magdeburg had been on "stop" and Malcolm reversed that on 5 Dec 22:44 Brisbane. AI work, not checked by a person.
