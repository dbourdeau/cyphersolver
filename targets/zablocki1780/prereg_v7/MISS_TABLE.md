# Zabłocki miss table v1.0 4Dec2026 (Phase 0a, no new data)

Made by an AI agent, 4 Dec 2026. No person has checked it. PRIVATE.

## Bottom line

- 8 first-pass held-out ledgers, 5,071 scored groups, 4,009 hits, 1,062 misses (20.94% of scored).
- About 59% of the misses (629 of 1,062) are the kind more aligned pairs can fix: codes never seen, codes with only a T value, wrong P values.
- About 41% (433) are not fixed by more pairs alone: wrong S values (which include places where the clear copy says something else), transcription doubts, and null/mark groups.
- Ceiling if more pairs fixed every fixable miss and nothing else: (4,009 + 629) / 5,071 = 4,638 / 5,071 = 91.46% pooled. In practice they will not fix all of them. Pooled figures here are descriptive only: the pass line is per despatch, never pooled.

## Source

First-pass ledgers of scorer A (md5 f6159b86220f9c0ecd87148df6452108), headline line S+P strict, short values in, whole clear copy (no A12 netting). These are the figures of record. Blind second-reader ledgers are used only for the "blind reader disagrees" column.

| No | key | ledger | md5 |
|---|---|---|---|
| 108 | v6.2 | zablocki_test_v6_2/out/No108_ledger.tsv | 4ba010534a72c96218e34b62cbde33ba |
| 162 | v6.2 | zablocki_test_v6_2/out/No162_ledger.tsv | 657ba7a043d5bcfbdb5f078ab1755253 |
| 185 | v6.2 | zablocki_test_v6_2/out/No185_ledger.tsv | 3b1ee4e83a3be9082f69e1c0cf298e17 |
| 302 | v6.2 | zablocki_test_1793/out/No302_ledger.tsv | 978c590095b64fdb17be1bbca8461143 |
| 303 | v6.2 | zablocki_test_1793/out/No303_ledger.tsv | 4ce84b210ef109fd83e66a6cf1b0d4be |
| 301 | v6.3 | zablocki_test_301/out/No301_ledger.tsv | e6d203db0a120efafeba9645650e6419 |
| 309 | v6.4 | zablocki_test_v6_4/out/No309_ledger.tsv | 4cc00ee86983449585aba8665166b73d |
| 70 | v6.4 | zablocki_test_v6_4/out/No70_ledger.tsv | 024f618c1af8bef03b91fc5ae0be2324 |

Keys: key_v6_2.tsv 286228c2eb565b1d1876f1ee9bca1b56; key_v6_3.tsv 6a3f58f392b2b6c63acf9ce8f2aa0b04; key_v6_4.tsv 2083dd4c017856537be5a9e5fa3a2d1c.
Script: scripts/miss_table.py (md5 179c3a0b569be4e049afa02afdc5e3ce), output miss_table.json; table by scripts/miss_md.py. Run with python3 -I.
Not included: the three v6.1 tests (Nos 119, 176, 205; 66.0, 64.3, 64.4%) and the v1 to v4 page tests, which used other scorers or keys.

## Rules of classification (one class per scored group, by script)

Order of tests: hit first; then '?' doubt; then status.
- Hit: outcome_SP = S.
- Transcription doubt: the group carries '?' (rule A13: no value). These are scored N whatever the key holds.
- Code unseen in training: status "missing" (code not in the key used). Split into bare numbers and lettered forms (e.g. 63c); lettered forms split by whether the base number is in the key.
- T value only: status T; "right" if the T value would have hit (outcome_SPT = S), else "wrong".
- Wrong P / wrong S: status P or S, valued, not matched (E). This class also holds places where the chancery clear copy words the passage differently (marked X in the pair notes); the ledger cannot tell the two apart.
- Null/mark: status N (code seen, no value), or an S/P value that is punctuation and so scored N.

## Miss table

| Class | No 108 (v6.2) | No 162 (v6.2) | No 185 (v6.2) | No 302 (v6.2) | No 303 (v6.2) | No 301 (v6.3) | No 309 (v6.4) | No 70 (v6.4) | Total |
|---|---|---|---|---|---|---|---|---|---|
| Hit (S/P value matched) | 675 | 443 | 586 | 235 | 302 | 347 | 547 | 874 | 675+443+586+235+302+347+547+874 = 4009 |
| Code unseen in training (bare number) | 47 | 15 | 30 | 14 | 9 | 9 | 8 | 15 | 47+15+30+14+9+9+8+15 = 147 |
| Unseen lettered form, base number in key | 6 | 11 | 8 | 3 | 3 | 2 | 9 | 19 | 6+11+8+3+3+2+9+19 = 61 |
| Unseen lettered form, base number unseen | 4 | 5 | 5 | 1 | 2 | 2 | 1 | 2 | 4+5+5+1+2+2+1+2 = 22 |
| T value only, T value right | 30 | 22 | 31 | 23 | 23 | 10 | 34 | 44 | 30+22+31+23+23+10+34+44 = 217 |
| T value only, T value wrong | 17 | 11 | 9 | 4 | 6 | 6 | 17 | 27 | 17+11+9+4+6+6+17+27 = 97 |
| Wrong P | 12 | 14 | 11 | 2 | 6 | 5 | 14 | 21 | 12+14+11+2+6+5+14+21 = 85 |
| Wrong S (incl. clear copy differs) | 39 | 25 | 29 | 15 | 11 | 8 | 28 | 57 | 39+25+29+15+11+8+28+57 = 212 |
| Transcription doubt (?, A13 no value) | 25 | 19 | 8 | 13 | 14 | 7 | 36 | 39 | 25+19+8+13+14+7+36+39 = 161 |
| Null/mark (status N, or value is punctuation) | 10 | 7 | 16 | 3 | 5 | 7 | 5 | 7 | 10+7+16+3+5+7+5+7 = 60 |
| Scored groups | 865 | 572 | 733 | 313 | 381 | 403 | 699 | 1105 | 865+572+733+313+381+403+699+1105 = 5071 |

Column checks (script asserts each column sums to its scored groups). Hits match the recorded R numerators: 675/865, 443/572, 586/733, 235/313, 302/381, 347/403, 547/699, 874/1105.
Misses: 147 + 61 + 22 + 217 + 97 + 85 + 212 + 161 + 60 = 1,062 = 5,071 - 4,009.

## Shares (full arithmetic)

| Class group | Count | Share of misses | Share of scored |
|---|---|---|---|
| Unseen (147 + 61 + 22) | 230 | 230 / 1,062 = 21.66% | 230 / 5,071 = 4.54% |
| T value only (217 + 97) | 314 | 314 / 1,062 = 29.57% | 314 / 5,071 = 6.19% |
| of which T right | 217 | 217 / 1,062 = 20.43% | 217 / 5,071 = 4.28% |
| Wrong P | 85 | 85 / 1,062 = 8.00% | 85 / 5,071 = 1.68% |
| Wrong S | 212 | 212 / 1,062 = 19.96% | 212 / 5,071 = 4.18% |
| Transcription doubt | 161 | 161 / 1,062 = 15.16% | 161 / 5,071 = 3.17% |
| Null/mark | 60 | 60 / 1,062 = 5.65% | 60 / 5,071 = 1.18% |
| Fixable by more pairs (230 + 314 + 85) | 629 | 629 / 1,062 = 59.23% | 629 / 5,071 = 12.40% |
| Not fixed by pairs alone (212 + 161 + 60) | 433 | 433 / 1,062 = 40.77% | 433 / 5,071 = 8.54% |

## Blind second reader at the missed groups

Count of misses where the blind reader's ledger has a different group (or none) at the aligned place (difflib per manuscript line):

| Class | 108 | 162 | 185 | 302 | 303 | 301 | 309 | 70 | Total |
|---|---|---|---|---|---|---|---|---|---|
| Unseen bare | 4 | 0 | 2 | 0 | 2 | 0 | 1 | 1 | 10 |
| Unseen lettered, base in key | 0 | 0 | 1 | 0 | 0 | 1 | 2 | 3 | 7 |
| Unseen lettered, base unseen | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 1 | 4 |
| T right | 3 | 0 | 2 | 0 | 0 | 0 | 1 | 0 | 6 |
| T wrong | 3 | 1 | 3 | 0 | 0 | 0 | 5 | 4 | 16 |
| Wrong P | 0 | 0 | 0 | 1 | 0 | 1 | 2 | 3 | 7 |
| Wrong S | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 8 | 12 |
| Doubt | 11 | 12 | 3 | 3 | 4 | 0 | 13 | 10 | 56 |
| Null/mark | 1 | 1 | 1 | 0 | 0 | 0 | 2 | 0 | 5 |

Total 10 + 7 + 4 + 6 + 16 + 7 + 12 + 56 + 5 = 123 of 1,062 misses (11.58%) sit on a group the two readers read differently. So most wrong S and T-wrong misses are not reading errors: 12 of 212 wrong S and 16 of 97 T wrong. Of 161 doubts, the blind reader read 56 differently and 105 the same (a settled reading on the image could turn many of those 105 into scored groups).

## What more pairs can fix

1. T values are the largest slice: 314 misses, 6.19% of scored groups. 217 of them already carry the right value and need only a second agreeing context. This is the cheapest gain.
2. Unseen codes: 230 misses (4.54%). 61 are lettered forms of a number already in the key: a rule for letter suffixes (cut-short values) may recover part of them without new pairs.
3. Wrong P: 85 (1.68%). More contexts should demote or correct these.
4. Not fixed by pairs: transcription doubts 161 (3.17%; settle on the image by a third reader), null/mark 60 (1.18%), and wrong S 212 (4.18%), which is mostly the clerk's wording against the cipher, not the key (only 12 sit on a reading disagreement).
5. Key versions differ across the eight (v6.2 to v6.4). Nos 108 to 303 were tested with v6.2; their shares of unseen codes (47, 15, 30, 14, 9 bare) are higher than at v6.4 (8, 15). Read the totals as a mix of key states, not one key.

No check tool exists for a miss table; the script's column assertions passed and the hit counts match the recorded R numerators.
