**H1 result: the single blind test of KEY_FR_v1 (Ogiński French "p.l.r.", AGAD Zbiór Popielów 317).** One held-out sheet passes the pre-registered gate: **s70R reads at 93.3% strict (112/120) with J rank 1 at both seeds.** The other three fail, and are reported as fails. Blocks are not pooled. The test was run once, after the freeze above (comment 7433932560).

| Block | Strict | J | Rank, seed 20261112 | Rank, seed 7 | Gate |
|---|---|---|---|---|---|
| s70R (No 32, Vienne 8 Août 1772) | 112/120 (93.3%) | 1.000 | 1 | 1 | **PASS** |
| s76L | 95/120 (79.2%) | 0.989 | 246 | 285 | fail (J) |
| s98R (No 40, Vienne 28 Sept 1772) | 71/120 (59.2%) | 0.987 | 189 | 228 | fail |
| s289L (1774) | 74/120 (61.7%) | 0.976 | 2335 | 2394 | fail |

- **Sample of the s70R decode:** "je connois trop la façon de penser généreuse de l'Impératrice-Reine et de Empereur pour vouloir s'approprier cet argent … la Russie savoit la conférence avant qu'elle fut faite".
- **How it was run:** frozen test_chunker cut the crops; the runner never opened them. Two fresh blind readers per block, A and B, worked with Read and Write only; all 8 audited clean. The frozen test_build took the A/B consensus, with any disagreement counted as N, and decoded once. One fresh blind judge saw only the 4 × 120 decoded values; audited clean. Frozen jstat ran 5,000 shuffles per seed.
- **Reading the result:** the losses are mostly in the reading, not the key. s98R had the most A/B disagreements, on a faint crop. The s289L crop is small and dense. J failed on s76L as D4 s 1 warned before the test: rank 1 needs almost every decoded letter to fall in a lexicon word. The bar was not moved.
- **Hashes:**
  - RESULT_H1_v1.0_5Dec2026.md `a12d9510f8ae0e8f2ef898fc5dd49fa281f7d6e7bff70cb45d9e406bea4b3f4c`
  - result folder MANIFEST.sha256 `5e7ec6e03af3c3ad11ce0ed00b924cb3282ff46de793d4ba0a0e18dd94a1881e`
  - Timestamps: RFC 3161 FreeTSA and Sectigo at 07:14:51 UTC; OpenTimestamps submitted.

Malcolm McBratney (with Claude)
