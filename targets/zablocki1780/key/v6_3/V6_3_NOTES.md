# Zabłocki Berlin code: key v6.3 notes

Version 1.0, 3 Dec 2026 (built 2026-12-03T10:41:46Z). Made by an AI agent. No person has checked it. PRIVATE: nothing sent, posted or filed. No image opened, no cipher read. No frozen file edited; new files only.

## Bottom line

- Key v6.3 is built: **1,703 codes: S 392, P 477, T 710, N 124** (v6.2: 1,568 codes: S 382, P 403, T 692, N 91). S+P rises from 785 to 869 (+84).
- It is the v6.2 evidence, byte for byte, plus the aligned groups of Nos 108, 162, 185, 302 and 303. Same rules: two-context rule, `syll_init` audit, `--protect 4`.
- Leave-one-out gauge (training only, no claim): No 185 **593/733 = 80.9%** (v6.2: 588/733 = 80.2%); No 303 **312/381 = 81.9%** (v6.2: 302/381 = 79.3%).
- **Key v6.3 has no held-out test.** All five despatches are now training text. A claim for v6.3 needs a fresh held-out despatch.
- Ten values of S/P codes changed (listed below). The one to look at: 2082 moves from -ence/S to -ance/P.

## Build

Command (run once, exit 0):

```
python3 -I -B scripts/build_v6_3.py v6_3 --p 66,83,96,111,121,131,151,160,180,188,214,224,236 --mode syll_init --protect 4
```

Outputs: `key/key_v6_3.tsv` (the audited key: decode with this one), `key_v6_3_preaudit.tsv`, `key_v6_3_evidence.tsv` (every new group, one row each), `key_v6_3_changes.tsv` (every code that differs from v6.2), `key_v6_3_inputs.tsv` (33 input files with md5), `key_v6_3_report.tsv` (the full build report).

Checks run by the script:

- Every old input matches its md5 in `key/key_v6_2_inputs.txt`. Old token counts equal FREEZE_v6_2: 13,247 tokens, 12,710 used.
- The five ledgers match `RESULT_MANIFEST.txt`, the five clear inputs match `FREEZE_INPUTS.txt`, and `PROPOSED_VALUES.tsv` matches `FREEZE_READING.txt`.
- The clear stream rebuilt by the script equals the ledger's text at every one of the 2,343 hits.
- Regression: with all five despatches left out (`--leave 108,162,185,302,303`, output to /tmp) the script reproduces `key_v6_2.tsv` and `key_v6_2_preaudit.tsv` with 0 differing rows.

Check tool: the folder has no check tool for a key build. The regression above is the check: 0 rows differ from frozen v6.2.

## How the new evidence was read (rules D1 to D8 in the script head)

The alignment used is the ledger's S+P+T line. For Nos 108, 162, 185 the ledgers are those of the adjudicated transcription.

| kind | rule | conf |
|---|---|---|
| hit | the key v6.2 value was matched in the clear copy by scorer A | P (a look-up with v6.2 is not an independent S alignment; same reasoning as C1 for P96) |
| slot | a sure group that is not a hit and stands alone between two hits takes the clear text between them | T |
| hand | a hand proposal of `PROPOSED_VALUES.tsv`, one context per place named | T |
| none | any other sure group: seen, no value | N or X |
| unsure | group marked `?` in the transcription | left out: no evidence, no count |

No slot is given when the run has two or more groups, lies before the first or after the last hit, sits in the A11 closing cut, has no clear text, touches a bracketed (doubtful) clear word, or is over 25 letters. Stops and marks are skipped. Under-letter-rule values are never entered.

Choices made here that the task did not fix. Each is a judgement call for the main session to confirm or reverse:

1. Hits count as P, not S. A code can become S only if an old S alignment agrees.
2. Slots are taken for valued-but-unmatched groups too, not only for unvalued ones. This is what lets the new text contradict a v6.2 value (see 1222, 1466, 2082 below). It also brings in rough slots (`e_plus_d`, `VMté`); alone they only add to "other values".
3. Slot cap of 25 letters. One slot dropped by it (No 303).
4. Bracketed clear words give no slot. This drops 664 `[Oczakow?]` and the second context of 216 `[Kicinski?]`, so 216 Kiciński stays T.
5. Hand proposals: 7 of 9 entered as T contexts (643, 1023, 1377, 2073, 2082, 2213, 3372). Two left out as resting on a doubtful group or bracketed word: 651 (split with 645? unknown) and 1817 (`[Akerman?]`, 373b?).
6. `PROPOSED_VALUES.tsv` gives the third 2082 context as s100R18/9. The ledger and `CHECK_No108.tsv` have 2082 at pos 12. Pos 12 was used.
7. 2213 -blo- reaches P on two hand contexts. One of them is in the closing signature of No 162 (Za-blo-c-ki), which has no clear counterpart.
8. Released from the refused list: Nos 108, 162, 185 and scans 14 s99-100, s177-179, s221-222. Still refused: Nos 119, 176, 205, their neighbours 118, 120, 175, 177 and the older barred scans.

## Counts

New evidence, by despatch (scored groups = all groups less stops and marks):

| despatch | scored | hit | slot | hand | unsure | N | X | check |
|---|---|---|---|---|---|---|---|---|
| No 108 | 864 | 687 | 76 | 7 | 46 | 21 | 27 | 687 + 76 + 7 + 46 + 21 + 27 = 864 |
| No 162 | 572 | 461 | 49 | 3 | 21 | 17 | 21 | 461 + 49 + 3 + 21 + 17 + 21 = 572 |
| No 185 | 733 | 615 | 57 | 2 | 17 | 20 | 22 | 615 + 57 + 2 + 17 + 20 + 22 = 733 |
| No 302 | 313 | 255 | 15 | 0 | 13 | 12 | 18 | 255 + 15 + 0 + 13 + 12 + 18 = 313 |
| No 303 | 381 | 325 | 24 | 0 | 14 | 11 | 7 | 325 + 24 + 0 + 14 + 11 + 7 = 381 |
| total | 2,863 | 2,343 | 221 | 12 | 111 | 81 | 95 | 2,343 + 221 + 12 + 111 + 81 + 95 = 2,863 |

Slots: 108 on groups with no v6.2 value (39 + 19 + 33 + 9 + 8), 113 on valued-but-unmatched groups (37 + 30 + 24 + 6 + 16). 108 + 113 = 221.

Tokens: old 13,247 + new 2,752 (2,863 less 111 unsure) = 15,999 counted. Used with a value: 12,710 + 2,576 = 15,286.

Key against v6.2:

| | codes | S | P | T | N | S+P |
|---|---|---|---|---|---|---|
| v6.2 | 1,568 | 382 | 403 | 692 | 91 | 785 |
| v6.3 pre-audit | 1,703 | 403 | 513 | 663 | 124 | 916 |
| v6.3 (audited) | 1,703 | 392 | 477 | 710 | 124 | 869 |
| change | +135 | +10 | +74 | +18 | +33 | +84 |

- New codes 135: P 6, T 90, N 39, S 0. 44 carry a letter under the group. Lettered codes 315 (v6.2: 271). No code lost.
- New codes that are P at once: 251 langage, 1532 trésor, 2218 Brü, 2421 commerce, 3362 guerre (each on two or three agreeing slots), 2213 -blo- (hand, see point 7).
- Status changed on 91 old codes: raised 88 (T to P 70, T to S 10, N to T 6, P to S 2), lowered 3 (S to P 1, S to T 1, P to T 1).
- Raised to S or P from T or N: 80. 77 by a hit, 3 by slots or hand only. 13 of the 80 have a value of one or two letters, where a hit can be chance.
- T to S (10): 25 homme, 56 idée, 542 nouveau, 847 prétexte, 1286 Septembre, 1322 situ-, 2085 annonç-, 2187 Anglois, 2786 dépend-, 3355 gracieux.
- S/P in v6.2 now T (2, both by the audit): 544 nous S to T, 2417 commission P to T.
- N in v6.2 with a value now (6, all T): 20 He, 58 jeudi, 1346 souhaité, 1374c sta, 2851 dix, 3178 extreme.
- Audit: 828 bare S/P codes, longest run 720, 82 off the run, 35 kept by protect 4, 47 dropped to T (v6.2: 757, 665, 69, 31, 38).

## Every value change of an S/P code (10)

| code | v6.2 | v6.3 | agreeing contexts (old value, new value) | why |
|---|---|---|---|---|
| 277 | loix/T | loi/P | 1, 2 | two slots read loi |
| 828b | précédem-/T | précédé/P | 1, 2 | slot precede joins an old context |
| 1023 | que/P | quo/P | 2, 3 | two hand contexts (Status quò, No 185) join No 180 |
| 1118 | régiments/P | régiment/P | 3, 4 | two slots read Regiment; number only |
| 1222 | Russe/S | Russ-/S | 14, 14 | tie, settled by the rule's tie-break; two slots read Russ |
| 1424a | Suéd-/T | Sved/P | 1, 2 | two slots read Sved; spelling only |
| 1466 | temps/S | tems/S | 13, 15 | five slots read tems; spelling only |
| 1818 | -ale/P | -al-/S | 9, 9 | tie, settled by an old S alignment; two slots read Al |
| 2082 | -ence/S | -ance/P | 9, 14 | four hand contexts and one slot; 2082 never matched -ence in the five despatches |
| 3338 | générale-/P | Général/S | 3, 3 | tie, settled by an old S alignment; one slot reads General |

Three more values changed on codes that are T in both keys: 1248 -oissan- to san, 1377 -sive to subsides (hand; a tie broken by the rule), 3154 -euse- to eut.

## Leave-one-out gauge (training only; no claim)

Scorer A read-only (md5 f6159b86220f9c0ecd87148df6452108), `python3 -I -B`, `--no-controls`, no `--glimpse`. Inputs: the frozen scorer inputs of the two tests. Table in `key/key_v6_3_LOO_gauge.tsv`. R = S+P hits over scored groups, strict.

| despatch | key | R | precision | short values out |
|---|---|---|---|---|
| No 185 | v6.2 (reproduces the stamped adjudicated result) | 588/733 = 80.2% | 93.8% | 323/457 = 70.7% |
| No 185 | v6.3 without No 185 | 593/733 = 80.9% | 93.5% | 329/456 = 72.2% |
| No 185 | v6.3 without Nos 185 and 303 | 591/733 = 80.6% | 93.4% | 328/457 = 71.8% |
| No 303 | v6.2 (reproduces the stamped result) | 302/381 = 79.3% | 94.7% | 147/220 = 66.8% |
| No 303 | v6.3 without No 303 | 312/381 = 81.9% | 94.8% | 154/216 = 71.3% |
| No 303 | v6.3 without Nos 185 and 303 | 311/381 = 81.6% | 95.1% | 154/218 = 70.6% |

Leave-out keys: `key_v6_3_LOO_wo185.tsv` (1,675 codes, S 389, P 463), `key_v6_3_LOO_wo303.tsv` (1,693 codes, S 390, P 466), `key_v6_3_LOO_wo185_303.tsv` (1,665 codes, S 387, P 451).

Reading the gauge:

- The gain is small: +5 hits on No 185, +10 on No 303. Four more despatches of evidence move R by about one to three points.
- Unlike the v6.2 gauge, the cipher side here is a key-naive transcription, so this gauge is not inflated by key-led readings. It is still training-side: the hand proposals from No 108 and No 162 were written by a reader who had seen all three clear copies.
- The full key on its own training text gives 622/733 = 84.9% (No 185) and 329/381 = 86.4% (No 303). That is circular and is not a gauge.

## Limits

- No held-out test of v6.3. The five despatches are spent.
- The ledger hits were found with key v6.2, so they confirm v6.2 values. They cannot find a wrong v6.2 value; only the slots and hand contexts can.
- Slots are raw clear text between two hits. They carry word parts and the clear copy's own spelling (tems, Sved, Diette).
- The audit is not stable from build to build: 544 nous and 2417 commission fall to T only because the longest run moved. Six codes dropped in v6.2 are now protected (115, 838, 852, 1537, 2187, 2245).
- One AI reader per pair, no person, scans behind the pairs deleted: the v6.2 limits stand unchanged.
- RUN_LOG.md, STATE, DECISIONS and LESSONS were not updated (new files only; no access to project knowledge).

## Reading targets

`READING_TARGETS.tsv` v1.0 (md5 003b3dc0abb9bb9143b0a7e5e31cea47; not in the freeze command). Text files only: no image opened, no cipher read.

- 235 despatch rows = YES 37 + CHECK 7 + no 191. Six block rows at the foot for what has no despatch-by-despatch inventory.
- **YES (cipher despatch, no clear copy known): 37 rows.** No 248 (14 s315-319, 4 Feb 1792) and Nos 258 to 300 with gaps (14 s334 to s416, 5 May to 18 Dec 1792): 258-275 (18), 279, 280, 282, 284, 285, 286, 288-294 (7), 296, 297, 298 (two rows), 300. Count: 1 + 18 + 6 + 7 + 2 + 2 + 1 = 37.
- CHECK (only an annexe or a clear-style sheet known): Nos 74, 87, 159, 173, 204, 219, 252.
- no (191): clear copy exists and is unused 79; clear copy exists and used in a key or test 43; no cipher located 31; barred range 38. 79 + 43 + 31 + 38 = 191.
- 209 of the 235 rows rest on thumbnail or preview readings only. 26 have a header seen at full size or a transcription.
- Limit on YES: the clear inventory stops at ZbPop 373 s606 (No 257, Apr 1792). A later volume of clear copies for May to Dec 1792 was not looked for. Loose clear sheets inside ZbPop 14 were looked for only at the two ends of the unit (No 301 on s421-422).
- Two pairings were corrected by date: cipher 14 s122 (strip reads "122?") is No 123, and 14 s124 (strip reads "123?") is No 125. The two rows numbered 298 (8 and 11 Dec 1792) cannot both be right.
- Not inventoried: ZbPop 21 beyond Nos 302, 303, 307, 309, 312; ZbPop 13 s379-428 (Oct to Dec 1789, later code); ZbPop 372 s1-309.
