AI work (Claude Opus 5.5, for Malcolm McBratney), not checked by a person.

# RESULT_H1 v1.0 5Dec2026: the single blind test of the Ogiński "p.l.r." key (AGAD Zbiór Popielów 317)

**One held-out sheet passes the pre-registered gate: s70R, at 93.3% strict (112 of 120) with J rank 1 at both seeds.**

- s76L reads at 79.2% strict but fails J.
- s98R (59.2%) and s289L (61.7%) fail both measures.
- Per PREREG_H1 s 4, s70R is filed as read at 93.3% and the other three sheets are filed as fails. Blocks are never pooled.

## The gate per block

| Held-out block | S | P | N | Strict | J | J rank, seed 20261112 | J rank, seed 7 | Gate |
|---|---|---|---|---|---|---|---|---|
| s70R (No 32, Vienne 8 Août 1772) | 112 | 5 | 3 | 93.3% | 1.000 | 1 | 1 | **PASS** |
| s76L | 95 | 14 | 11 | 79.2% | 0.989 | 246 | 285 | fail (J) |
| s98R (No 40, Vienne 28 Septembre 1772) | 71 | 30 | 19 | 59.2% | 0.987 | 189 | 228 | fail |
| s289L (1774) | 74 | 33 | 13 | 61.7% | 0.976 | 2335 | 2394 | fail |

The gate needs strict ≥ 78/120 and J rank 1 at both seeds. Ties count against.

## What was run, once, in order

1. **Freeze.** KEY_FR_v1 and the decoder were frozen and stamped at 07:09:14 UTC (MANIFEST d188451f…ecaf28; FreeTSA and Sectigo granted) and posted on #1023 as comment 7433932560 at 07:10:17 UTC, checked once via the API. This was before any held-out crop was cut.
2. **Crops.** test_chunker.py (frozen) cut the crops. The scan md5s match HELDOUT_H1.tsv. The runner never opened a crop.
3. **Readers.** Eight fresh Fable readers ran, A and B for each block, with Read and Write only in their own folders. All 8 audited clean.
4. **Consensus and decode.** test_build.py (frozen) built the consensus and decoded once.

| Block | Groups agreed | Groups disagreed (judged N) |
|---|---|---|
| s70R | 605 | 61 |
| s76L | 481 | 9 |
| s98R | 546 | 47 |
| s289L | 179 | 9 |

5. **Judge.** One fresh Fable judge saw only the 4 × 120 decoded values. Audited clean.
6. **J.** jstat.py (frozen) ran 5,000 shuffles at seed 20261112 and 5,000 at seed 7, per block.

## Reading the result

- **The key reads.** The two blocks with clean readings, s70R and s76L, decode at 93% and 79% strict on sheets no solver or runner had seen. The training-control figures (75-95%) predicted this.
- **The losses are mostly reading, not key.**
  - s98R had 16 of its 120 window entries unagreed between the readers, the most of the four blocks. Its readers report a faint, low-resolution crop.
  - s289L's crop cuts the line ends and is small and dense, and its judge marks many P syllable runs.
- **J behaved as warned before the test** (D4 s 1). It reached rank 1 only on the block with no uncovered letter (s70R, J = 1.000). Blocks at J 0.976-0.989 fall behind 4-47% of word-key shuffles. The bar was not moved.

## Files

All files are in test/ (C:\cb\h\oginski\test) and listed in SHA256SUMS:

- BUILD_LOG.txt
- J_RESULTS.txt
- out/: CONSENSUS_, WIN_ and JUDGE_ files
- JUDGE/MARKS_*.txt
- the readers' TX files
- AUDIT_TEST_READERS.txt and AUDIT_TEST_JUDGE.txt
- this file

The checks were done with AI tools and no person checked each record by hand.
