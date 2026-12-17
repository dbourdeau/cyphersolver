# v_e1: independent check of e1 (labels and drawings against the text)

Own implementation from `e1_PREREG.md` and `data/ZL3b-n.txt`, written before `e1_labels.py` was read.
Source SHA-256 `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`. 10000 permutations, 2000 bootstrap resamples, seed 1 (numpy generator, so the
random draws differ from the original run; S values are deterministic).

Pages 227, running-text tokens 37554, label tokens (any length) 1164.

## 1. T1

**Primary: labels of 2+ glyphs, exact hits** (eligible pages 53; pages in one-page strata, left out: f41v, f57v, f66r, fRos)

| section | pages | score | tokens | S | null mean | R | p | null "other page" mean | R other | p other |
|---|---|---|---|---|---|---|---|---|---|---|
| all | 49 | (a) labels vs full page | 899 | 103 | 90.33 | 1.14 | 0.0384 | 87.43 | 1.18 | 0.0185 |
| all | 49 | (b) labels vs half B | 899 | 59 | 53.21 | 1.11 | 0.2115 | 50.52 | 1.17 | 0.1087 |
| all | 49 | (c) pseudo-labels vs half B | 890 | 75 | 58.77 | 1.28 | 0.0032 | 56.11 | 1.34 | 0.0013 |
| pharmaceutical (P) | 15 | (a) labels vs full page | 239 | 18 | 16.83 | 1.07 | 0.4170 | 16.71 | 1.08 | 0.4078 |
| pharmaceutical (P) | 15 | (b) labels vs half B | 239 | 5 | 10.32 | 0.48 | 0.9824 | 10.64 | 0.47 | 0.9844 |
| pharmaceutical (P) | 15 | (c) pseudo-labels vs half B | 239 | 13 | 11.52 | 1.13 | 0.3476 | 11.43 | 1.14 | 0.3515 |
| biological (B) | 11 | (a) labels vs full page | 118 | 25 | 23.26 | 1.07 | 0.2948 | 23.10 | 1.08 | 0.2913 |
| biological (B) | 11 | (b) labels vs half B | 118 | 17 | 16.15 | 1.05 | 0.4481 | 16.10 | 1.06 | 0.4622 |
| biological (B) | 11 | (c) pseudo-labels vs half B | 118 | 26 | 19.61 | 1.33 | 0.0230 | 19.00 | 1.37 | 0.0198 |
| zodiac (Z) | 12 | (a) labels vs full page | 342 | 38 | 32.88 | 1.16 | 0.1433 | 32.36 | 1.17 | 0.1424 |
| zodiac (Z) | 12 | (b) labels vs half B | 342 | 22 | 16.80 | 1.31 | 0.1271 | 16.27 | 1.35 | 0.1056 |
| zodiac (Z) | 12 | (c) pseudo-labels vs half B | 342 | 22 | 17.60 | 1.25 | 0.1035 | 17.18 | 1.28 | 0.1078 |
| astro+cosmo (A,C) | 8 | (a) labels vs full page | 193 | 21 | 17.04 | 1.23 | 0.2185 | 15.25 | 1.38 | 0.0613 |
| astro+cosmo (A,C) | 8 | (b) labels vs half B | 193 | 14 | 9.60 | 1.46 | 0.1757 | 7.50 | 1.87 | 0.0000 |
| astro+cosmo (A,C) | 8 | (c) pseudo-labels vs half B | 184 | 14 | 10.03 | 1.40 | 0.1282 | 8.50 | 1.65 | 0.0028 |
| herbal+text (H,T) | 3 | (a) labels vs full page | 7 | 1 | 0.33 | 2.99 | 0.3344 | 0.00 | n/a | 0.0000 |
| herbal+text (H,T) | 3 | (b) labels vs half B | 7 | 1 | 0.33 | 2.99 | 0.3344 | 0.00 | n/a | 0.0000 |
| herbal+text (H,T) | 3 | (c) pseudo-labels vs half B | 7 | 0 | 0.00 | n/a | 1.0000 | 0.00 | n/a | 1.0000 |

| section | log R_label(B) - log R_pseudo | 95% bootstrap interval | undefined resamples | reading |
|---|---|---|---|---|
| all | -0.138 | -0.411 to 0.101 | 0 | none |
| pharmaceutical (P) | -0.839 | -1.951 to -0.197 | 28 | none |
| biological (B) | -0.231 | -0.499 to -0.036 | 0 | O1 |
| zodiac (Z) | 0.049 | -0.548 to 0.533 | 0 | none |
| astro+cosmo (A,C) | 0.047 | -0.343 to 0.388 | 208 | none |
| herbal+text (H,T) | n/a | n/a to n/a | 2000 | none (not computable) |

**Secondary: labels of 2+ glyphs, distance-1 hits** (eligible pages 53; pages in one-page strata, left out: f41v, f57v, f66r, fRos)

| section | pages | score | tokens | S | null mean | R | p | null "other page" mean | R other | p other |
|---|---|---|---|---|---|---|---|---|---|---|
| all | 49 | (a) labels vs full page | 899 | 338 | 316.48 | 1.07 | 0.0423 | 311.65 | 1.08 | 0.0290 |
| all | 49 | (b) labels vs half B | 899 | 237 | 216.34 | 1.10 | 0.0464 | 211.25 | 1.12 | 0.0234 |
| all | 49 | (c) pseudo-labels vs half B | 890 | 292 | 259.14 | 1.13 | 0.0020 | 253.86 | 1.15 | 0.0002 |
| pharmaceutical (P) | 15 | (a) labels vs full page | 239 | 72 | 65.71 | 1.10 | 0.1360 | 65.21 | 1.10 | 0.1471 |
| pharmaceutical (P) | 15 | (b) labels vs half B | 239 | 53 | 47.16 | 1.12 | 0.1660 | 46.79 | 1.13 | 0.1822 |
| pharmaceutical (P) | 15 | (c) pseudo-labels vs half B | 239 | 81 | 69.40 | 1.17 | 0.0246 | 68.57 | 1.18 | 0.0275 |
| biological (B) | 11 | (a) labels vs full page | 118 | 66 | 62.85 | 1.05 | 0.1640 | 62.50 | 1.06 | 0.1485 |
| biological (B) | 11 | (b) labels vs half B | 118 | 51 | 52.73 | 0.97 | 0.7596 | 52.90 | 0.96 | 0.7488 |
| biological (B) | 11 | (c) pseudo-labels vs half B | 118 | 71 | 68.18 | 1.04 | 0.2643 | 67.90 | 1.05 | 0.2296 |
| zodiac (Z) | 12 | (a) labels vs full page | 342 | 127 | 125.27 | 1.01 | 0.4406 | 125.18 | 1.01 | 0.4395 |
| zodiac (Z) | 12 | (b) labels vs half B | 342 | 80 | 74.30 | 1.08 | 0.2515 | 73.82 | 1.08 | 0.2455 |
| zodiac (Z) | 12 | (c) pseudo-labels vs half B | 342 | 85 | 77.36 | 1.10 | 0.1190 | 76.64 | 1.11 | 0.1420 |
| astro+cosmo (A,C) | 8 | (a) labels vs full page | 193 | 70 | 60.64 | 1.15 | 0.0779 | 57.25 | 1.22 | 0.0309 |
| astro+cosmo (A,C) | 8 | (b) labels vs half B | 193 | 50 | 40.81 | 1.23 | 0.1053 | 37.25 | 1.34 | 0.0117 |
| astro+cosmo (A,C) | 8 | (c) pseudo-labels vs half B | 184 | 53 | 42.87 | 1.24 | 0.1224 | 39.75 | 1.33 | 0.0000 |
| herbal+text (H,T) | 3 | (a) labels vs full page | 7 | 3 | 2.01 | 1.49 | 0.1693 | 1.50 | 2.00 | 0.0000 |
| herbal+text (H,T) | 3 | (b) labels vs half B | 7 | 3 | 1.34 | 2.23 | 0.1693 | 0.50 | 6.00 | 0.0000 |
| herbal+text (H,T) | 3 | (c) pseudo-labels vs half B | 7 | 2 | 1.33 | 1.50 | 0.3344 | 1.00 | 2.00 | 0.0000 |

| section | log R_label(B) - log R_pseudo | 95% bootstrap interval | undefined resamples | reading |
|---|---|---|---|---|
| all | -0.028 | -0.125 to 0.067 | 0 | O2 |
| pharmaceutical (P) | -0.039 | -0.190 to 0.138 | 0 | none |
| biological (B) | -0.074 | -0.299 to 0.060 | 0 | none |
| zodiac (Z) | -0.021 | -0.239 to 0.197 | 0 | none |
| astro+cosmo (A,C) | -0.007 | -0.392 to 0.241 | 0 | none |
| herbal+text (H,T) | 0.405 | 0.288 to 0.693 | 585 | O3 |

**Secondary: labels of 5+ glyphs, exact hits** (eligible pages 52; pages in one-page strata, left out: f41v, f57v, f66r, fRos)

| section | pages | score | tokens | S | null mean | R | p | null "other page" mean | R other | p other |
|---|---|---|---|---|---|---|---|---|---|---|
| all | 48 | (a) labels vs full page | 670 | 47 | 39.51 | 1.19 | 0.0737 | 38.75 | 1.21 | 0.0640 |
| all | 48 | (b) labels vs half B | 670 | 24 | 23.56 | 1.02 | 0.4972 | 23.69 | 1.01 | 0.5072 |
| all | 48 | (c) pseudo-labels vs half B | 665 | 36 | 26.97 | 1.33 | 0.0211 | 26.75 | 1.35 | 0.0215 |
| pharmaceutical (P) | 15 | (a) labels vs full page | 183 | 9 | 5.41 | 1.66 | 0.0580 | 5.14 | 1.75 | 0.0411 |
| pharmaceutical (P) | 15 | (b) labels vs half B | 183 | 3 | 3.49 | 0.86 | 0.7028 | 3.50 | 0.86 | 0.7015 |
| pharmaceutical (P) | 15 | (c) pseudo-labels vs half B | 183 | 8 | 4.27 | 1.87 | 0.0415 | 4.00 | 2.00 | 0.0261 |
| biological (B) | 11 | (a) labels vs full page | 90 | 17 | 14.90 | 1.14 | 0.2499 | 14.70 | 1.16 | 0.2449 |
| biological (B) | 11 | (b) labels vs half B | 90 | 10 | 10.25 | 0.98 | 0.6175 | 10.30 | 0.97 | 0.6144 |
| biological (B) | 11 | (c) pseudo-labels vs half B | 90 | 15 | 11.81 | 1.27 | 0.1067 | 11.50 | 1.30 | 0.0968 |
| zodiac (Z) | 12 | (a) labels vs full page | 265 | 17 | 15.12 | 1.12 | 0.3452 | 14.91 | 1.14 | 0.3296 |
| zodiac (Z) | 12 | (b) labels vs half B | 265 | 10 | 7.88 | 1.27 | 0.2667 | 7.64 | 1.31 | 0.2535 |
| zodiac (Z) | 12 | (c) pseudo-labels vs half B | 265 | 11 | 7.36 | 1.49 | 0.1069 | 7.00 | 1.57 | 0.0980 |
| astro+cosmo (A,C) | 8 | (a) labels vs full page | 130 | 4 | 4.08 | 0.98 | 0.6488 | 4.00 | 1.00 | 0.6519 |
| astro+cosmo (A,C) | 8 | (b) labels vs half B | 130 | 1 | 1.94 | 0.52 | 1.0000 | 2.25 | 0.44 | 1.0000 |
| astro+cosmo (A,C) | 8 | (c) pseudo-labels vs half B | 125 | 2 | 3.53 | 0.57 | 0.8819 | 4.25 | 0.47 | 0.9745 |
| herbal+text (H,T) | 2 | (a) labels vs full page | 2 | 0 | 0.00 | n/a | 1.0000 | 0.00 | n/a | 1.0000 |
| herbal+text (H,T) | 2 | (b) labels vs half B | 2 | 0 | 0.00 | n/a | 1.0000 | 0.00 | n/a | 1.0000 |
| herbal+text (H,T) | 2 | (c) pseudo-labels vs half B | 2 | 0 | 0.00 | n/a | 1.0000 | 0.00 | n/a | 1.0000 |

| section | log R_label(B) - log R_pseudo | 95% bootstrap interval | undefined resamples | reading |
|---|---|---|---|---|
| all | -0.269 | -0.608 to 0.056 | 0 | none |
| pharmaceutical (P) | -0.773 | -2.009 to 0.348 | 78 | none |
| biological (B) | -0.265 | -0.750 to 0.030 | 2 | none |
| zodiac (Z) | -0.161 | -0.672 to 0.549 | 0 | none |
| astro+cosmo (A,C) | -0.090 | -1.070 to 0.596 | 1162 | none |
| herbal+text (H,T) | n/a | n/a to n/a | 2000 | none (not computable) |

Strata of the eligible pages (I/L/H: pages): A/?/4: 5, B/B/2: 11, C/?/1: 1, C/?/4: 3, C/B/4: 1, H/A/1: 3, H/B/5: 1, P/A/1: 15, T/B/5: 1, Z/?/4: 12

Pre-registered reading from the primary line (all sections): **none**.

## 2. T2

| herbal page h | target q | pages used | certain | label tokens 3+ | A exact | A dist-1 | B Jaccard | null pool | hit words |
|---|---|---|---|---|---|---|---|---|---|
| f1v | f102r1[3,2] | f102r1 | yes | 4 | 0 | 0 | 0.0395 | 94 | - |
| f18v | f102r2[3,1] | f102r2 | no | 4 | 0 | 0 | 0.0382 | 94 | - |
| f19r | f102v1[2,2] | f102v1 | no | 9 | 0 | 0 | 0.0588 | 94 | - |
| f23r | f102r2[3,1] | f102r2 | yes | 4 | 0 | 0 | 0.0514 | 94 | - |
| f32v | f102r2[1,2] | f102r2 | no | 4 | 0 | 0 | 0.0915 | 94 | - |
| f37v | f102r1[3,1] | f102r1 | no | 4 | 0 | 0 | 0.0473 | 94 | - |
| f47v | f102r2[1,1] | f102r2 | yes | 4 | 0 | 0 | 0.0491 | 94 | - |
| f48r | f89v2[3,4] | f89v2 | no | 15 | 1 | 3 | 0.0564 | 5 | okam |
| f48v | f89v[1,4] | f89v1+f89v2 | no | 24 | 1 | 4 | 0.0746 | 5 | chody |
| f90v2 | f100r[1,3] | f100r | no | 19 | 0 | 4 | 0.0744 | 94 | - |
| f90v1 | f100r[1,3] | f100r | no | 19 | 1 | 5 | 0.0764 | 94 | oteol |
| f96v | f99r[4,1] | f99r | no | 33 | 0 | 7 | 0.0366 | 94 | - |

Dropped: f39r -> f95r2 (target has no labels (I=H))

| set | pairs | statistic | observed | null mean (draws) | null mean (exact) | p |
|---|---|---|---|---|---|---|
| all pairs | 12 | A_exact | 3.0000 | 3.9106 | 3.9213 | 0.7668 |
| all pairs | 12 | A_d1 | 23.0000 | 21.0109 | 20.9447 | 0.3405 |
| all pairs | 12 | B_jaccard | 0.6942 | 0.7657 | 0.7660 | 0.8722 |
| certain only | 3 | A_exact | 0.0000 | 0.0000 | 0.0000 | 1.0000 |
| certain only | 3 | A_d1 | 0.0000 | 0.0299 | 0.0319 | 1.0000 |
| certain only | 3 | B_jaccard | 0.1400 | 0.1929 | 0.1929 | 0.9545 |
| without f90v1, f90v2, f96v | 9 | A_exact | 2.0000 | 1.4169 | 1.4213 | 0.4442 |
| without f90v1, f90v2, f96v | 9 | A_d1 | 7.0000 | 7.4936 | 7.4766 | 0.6940 |
| without f90v1, f90v2, f96v | 9 | B_jaccard | 0.5068 | 0.5913 | 0.5912 | 0.9355 |

## 3. T3

Herbal pages 129; first words of 3+ glyphs (F) 126 tokens, 121 types; pharmaceutical label types 226 (221 of 3+ glyphs).

| set | words | exact in L | within distance 1 | exact matches |
|---|---|---|---|---|
| F | 126 | 0 | 25 | - |
| F' (only words that had an initial p/t/k/f) | 112 | 13 | 55 | char cheody cheor chody chody chor chor chor chy oror shol shol shol |
| F' (all of F, gallows stripped where present) | 126 | 13 | 62 | char cheody cheor chody chody chor chor chor chy oror shol shol shol |
| control (i): words 2-4 of the first lines | 351 | 33 | 139 | char char cheor cheor chol chol chol chol chor chor chor chor chy chy doly okar oky oky oldy opchy opchy oteol otol sar sheol shol shol shol shol shol shol shol shol |

Rate per word: F 0.0000, control (i) 0.0940. Rate per label type: F against P 0.00000 (distance 1: 0.11062).

| control (ii) section | label types | F exact | rate per label type | F dist-1 | rate | F' exact | F' dist-1 |
|---|---|---|---|---|---|---|---|
| B | 113 | 1 | 0.00885 | 13 | 0.11504 | 4 | 28 |
| Z | 280 | 3 | 0.01071 | 15 | 0.05357 | 5 | 54 |
| A | 140 | 2 | 0.01429 | 27 | 0.19286 | 9 | 44 |
| C | 188 | 2 | 0.01064 | 22 | 0.11702 | 6 | 44 |

First running-text locus of the herbal pages, by type: {'@P0': 126, '+P0': 1, '=P0': 1}.
Pages where it is not an `@P0`/`*P0` locus opening with `<%>` as the first locus of the page: f41v (f41v.2 +P0, 1 loci before), f49v (f49v.2 =P0, 1 loci before).
Pages whose raw first word holds `?` or `@nnn;` and is dropped, so that F takes the next word of the line (11 pages): f8v (raw `{c@216;h}od`, used `sol`), f30v (raw `{c@132;h}s{c@133;h}ain`, used `shosaiin`), f35r (raw `{c@132;h}oo`, used `r`), f36r (raw `pcha@151;dan`, used `qorain`), f42r (raw `{c@155;h}o`, used `ofaiin`), f42v (raw `@156;cho`, used `{cto}`), f47r (raw `@159;chair`, used `oly`), f56r (raw `o@167;chal`, used `oty`), f87v (raw `@180;cheey`, used `daiin`), f90v2 (raw `{c@181;h}da{i@133;h}y`, used `qocfhey`), f95v1 (raw `{c@132;h}olteedy`, used `oekshy`).

## 4. Checks on the design

### (i) Parsing choices

T1 primary line, all sections, 2000 permutations; T2 A exact (all pairs); T3 F exact.

| variant | pages | label tokens | S full | R full | S label B | R label B | p | S pseudo B | R pseudo | p | log diff (interval) | T2 A | T3 F |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pre-registration | 49 | 899 | 103 | 1.14 | 59 | 1.11 | 0.2055 | 75 | 1.28 | 0.0035 | -0.14 (-0.41 to 0.10) | 3 | 0 |
| keep words with ? / @nnn; | 50 | 924 | 103 | 1.14 | 59 | 1.11 | 0.2120 | 75 | 1.26 | 0.0040 | -0.12 (-0.40 to 0.12) | 3 | 0 |
| [a:b] second reading | 49 | 899 | 102 | 1.14 | 59 | 1.13 | 0.1610 | 71 | 1.20 | 0.0305 | -0.06 (-0.35 to 0.21) | 3 | 0 |
| comma joins (not a word break) | 49 | 868 | 74 | 1.16 | 42 | 1.15 | 0.1590 | 57 | 1.35 | 0.0025 | -0.16 (-0.43 to 0.11) | 3 | 0 |
| <-> joins (not a word break) | 49 | 895 | 101 | 1.14 | 59 | 1.13 | 0.1680 | 72 | 1.33 | 0.0025 | -0.16 (-0.43 to 0.06) | 3 | 1 |
| {..} braces stripped | 49 | 899 | 103 | 1.14 | 59 | 1.11 | 0.2055 | 75 | 1.28 | 0.0035 | -0.14 (-0.41 to 0.10) | 3 | 0 |
| {..} counted as one glyph | 49 | 899 | 103 | 1.14 | 59 | 1.11 | 0.2055 | 75 | 1.28 | 0.0035 | -0.14 (-0.41 to 0.10) | 3 | 0 |
| words with ' dropped too | 49 | 884 | 103 | 1.14 | 59 | 1.11 | 0.2055 | 74 | 1.26 | 0.0040 | -0.13 (-0.40 to 0.12) | 3 | 0 |
| eligible = any label, even 1 glyph | 50 | 899 | 103 | 1.14 | 59 | 1.11 | 0.2120 | 75 | 1.28 | 0.0020 | -0.14 (-0.41 to 0.10) | 3 | 0 |
| bootstrap with +0.5 added to every sum | 49 | 899 | 103 | 1.14 | 59 | 1.11 | 0.2055 | 75 | 1.28 | 0.0035 | -0.14 (-0.41 to 0.10) | 3 | 0 |
| all rules of e1_labels.py together | 50 | 895 | 103 | 1.14 | 59 | 1.11 | 0.2120 | 76 | 1.28 | 0.0025 | -0.14 (-0.41 to 0.10) | 3 | 0 |

Section intervals of the log difference under the same variants:

| variant | pharmaceutical: point (interval) | biological: point (interval) |
|---|---|---|
| pre-registration | -0.84 (-1.95 to -0.20) | -0.23 (-0.50 to -0.04) |
| keep words with ? / @nnn; | -0.81 (-2.04 to -0.14) | -0.23 (-0.49 to -0.04) |
| [a:b] second reading | -0.61 (-1.76 to 0.02) | -0.05 (-0.26 to 0.16) |
| comma joins (not a word break) | -0.91 (-1.93 to -0.26) | -0.29 (-0.51 to -0.13) |
| <-> joins (not a word break) | -0.90 (-1.89 to -0.23) | -0.24 (-0.69 to 0.00) |
| {..} braces stripped | -0.84 (-1.95 to -0.20) | -0.23 (-0.50 to -0.04) |
| {..} counted as one glyph | -0.84 (-1.95 to -0.20) | -0.23 (-0.50 to -0.04) |
| words with ' dropped too | -0.76 (-1.82 to -0.08) | -0.24 (-0.51 to -0.06) |
| eligible = any label, even 1 glyph | -0.84 (-2.05 to -0.19) | -0.23 (-0.49 to -0.04) |
| bootstrap with +0.5 added to every sum | -0.79 (-1.87 to -0.19) | -0.23 (-0.48 to -0.04) |
| all rules of e1_labels.py together | -0.78 (-1.86 to -0.17) | -0.24 (-0.49 to -0.06) |

Tokens (running text and labels) kept under the pre-registered rules: 38718; dropped for `?` or `@nnn;`: 308; kept tokens that contain `'`: 95; kept tokens that contain `{..}`: 374.

### (ii) Is the pseudo-label a fair match?

Corpus frequency = count in all running text. "pm20" = pseudo-label must be within +-20% of the
label's frequency; labels with no such half-A word are dropped from both sides.

| section | construction | real labels | mean freq | median | share freq 0 | pseudo | mean freq | median | share freq 1 | S label B | R label B | p | S pseudo | R pseudo | p | log diff (interval) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| all | nearest (pre-reg) | 899 | 35.2 | 2.0 | 0.412 | 890 | 35.7 | 3.0 | 0.396 | 59 | 1.11 | 0.2115 | 75 | 1.28 | 0.0032 | -0.14 (-0.41 to 0.10) |
| all | pm20 | 467 | 57.4 | 13.0 | 0.000 | 467 | 56.7 | 13.0 | 0.161 | 48 | 1.05 | 0.3646 | 67 | 1.27 | 0.0095 | -0.18 (-0.43 to 0.03) |
| pharmaceutical (P) | nearest (pre-reg) | 239 | 22.1 | 0.0 | 0.506 | 239 | 22.5 | 1.0 | 0.515 | 5 | 0.48 | 0.9824 | 13 | 1.13 | 0.3476 | -0.84 (-1.95 to -0.20) |
| pharmaceutical (P) | pm20 | 111 | 46.5 | 8.0 | 0.000 | 111 | 46.3 | 8.0 | 0.189 | 5 | 0.51 | 0.9708 | 11 | 0.99 | 0.5696 | -0.65 (-1.72 to 0.06) |
| biological (B) | nearest (pre-reg) | 118 | 42.7 | 5.5 | 0.271 | 118 | 43.0 | 5.5 | 0.356 | 17 | 1.05 | 0.4481 | 26 | 1.33 | 0.0230 | -0.23 (-0.50 to -0.04) |
| biological (B) | pm20 | 86 | 58.6 | 15.5 | 0.000 | 86 | 58.6 | 15.0 | 0.116 | 17 | 1.05 | 0.4481 | 26 | 1.34 | 0.0164 | -0.25 (-0.52 to -0.07) |
| zodiac (Z) | nearest (pre-reg) | 342 | 35.9 | 2.0 | 0.392 | 342 | 34.5 | 3.0 | 0.363 | 22 | 1.31 | 0.1271 | 22 | 1.25 | 0.1035 | 0.05 (-0.55 to 0.53) |
| zodiac (Z) | pm20 | 175 | 57.3 | 13.0 | 0.000 | 175 | 56.0 | 13.0 | 0.183 | 16 | 1.23 | 0.2207 | 17 | 1.17 | 0.2301 | 0.06 (-0.45 to 0.50) |
| astro+cosmo (A,C) | nearest (pre-reg) | 193 | 46.9 | 2.0 | 0.399 | 184 | 51.7 | 6.5 | 0.310 | 14 | 1.46 | 0.1757 | 14 | 1.40 | 0.1282 | 0.05 (-0.34 to 0.39) |
| astro+cosmo (A,C) | pm20 | 95 | 69.4 | 17.0 | 0.000 | 95 | 68.5 | 16.0 | 0.126 | 10 | 1.50 | 0.2070 | 13 | 1.64 | 0.0858 | -0.09 (-0.56 to 0.26) |
| herbal+text (H,T) | nearest (pre-reg) | 7 | 0.6 | 0.0 | 0.857 | 7 | 1.3 | 1.0 | 0.857 | 1 | 2.99 | 0.3344 | 0 | n/a | 1.0000 | n/a (n/a to n/a) |
| herbal+text (H,T) | pm20 | 0 | n/a | n/a | n/a | 0 | n/a | n/a | n/a | 0 | n/a | 1.0000 | 0 | n/a | 1.0000 | n/a (n/a to n/a) |

Halves swapped (not in the pre-registration, post hoc): pseudo-labels drawn from the even lines, labels and
pseudo-labels scored against the odd lines (1st, 3rd, ...). Nothing else changed.

| section | S label vs odd lines | null mean | R | p | S pseudo | null mean | R | p | log diff (interval) | reading |
|---|---|---|---|---|---|---|---|---|---|---|
| all | 73 | 60.34 | 1.21 | 0.0292 | 99 | 80.80 | 1.23 | 0.0065 | -0.01 (-0.18 to 0.17) | O2 |
| pharmaceutical (P) | 14 | 9.26 | 1.51 | 0.0449 | 14 | 13.74 | 1.02 | 0.5200 | 0.39 (-0.07 to 0.89) | none |
| biological (B) | 21 | 16.56 | 1.27 | 0.0710 | 25 | 17.79 | 1.41 | 0.0141 | -0.10 (-0.36 to 0.19) | none |
| zodiac (Z) | 22 | 22.30 | 0.99 | 0.5750 | 43 | 37.71 | 1.14 | 0.1050 | -0.14 (-0.48 to 0.13) | none |
| astro+cosmo (A,C) | 16 | 12.22 | 1.31 | 0.2162 | 17 | 11.56 | 1.47 | 0.1317 | -0.12 (-0.43 to 0.79) | none |
| herbal+text (H,T) | 0 | 0.00 | n/a | 1.0000 | 0 | 0.00 | n/a | 1.0000 | n/a (n/a to n/a) | none (not computable) |

Nearest-frequency matching, label by label (eligible pages): 890 label/pseudo pairs, 249 with the same corpus frequency, 423 within +-20%; 9 labels got no pseudo-label because half A ran out of types. 367 labels have corpus frequency 0 (never in running text); 285 of them were paired with a hapax (frequency 1), the nearest possible.

### (iii) The permutation null in small strata

A random permutation within a stratum of n pages leaves a page on its own text with probability 1/n, so
mean(S_perm) contains S/n and R is pulled towards 1; in a stratum of two pages half of all permutations
are the identity. The columns "other page" in the T1 tables use the exact expectation over every OTHER
page of the stratum, and a p from independent draws of another page.

| stratum (I/L/H) | pages | labels | S full | perm. mean (exact) | other-page mean | S label B | perm. | other | S pseudo B | perm. | other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A/?/4 | 5 | 141 | 7 | 6.40 | 6.25 | 4 | 3.60 | 3.50 | 6 | 4.40 | 4.00 |
| B/B/2 | 11 | 118 | 25 | 23.27 | 23.10 | 17 | 16.18 | 16.10 | 26 | 19.64 | 19.00 |
| C/?/4 | 3 | 52 | 14 | 10.67 | 9.00 | 10 | 6.00 | 4.00 | 8 | 5.67 | 4.50 |
| H/A/1 | 3 | 7 | 1 | 0.33 | 0.00 | 1 | 0.33 | 0.00 | 0 | 0.00 | 0.00 |
| P/A/1 | 15 | 239 | 18 | 16.80 | 16.71 | 5 | 10.27 | 10.64 | 13 | 11.53 | 11.43 |
| Z/?/4 | 12 | 342 | 38 | 32.83 | 32.36 | 22 | 16.75 | 16.27 | 22 | 17.58 | 17.18 |

## 5. Post hoc (not in the pre-registration): where do label words occur at all?

Label tokens of 2+ glyphs, all pages (no eligibility filter). "Other page" = in the running text of some
page other than its own.

| section (I) | label tokens | in running text anywhere | share | on own page | share | on another page | share |
|---|---|---|---|---|---|---|---|
| A | 141 | 79 | 0.560 | 7 | 0.050 | 79 | 0.560 |
| B | 118 | 86 | 0.729 | 25 | 0.212 | 86 | 0.729 |
| C | 204 | 126 | 0.618 | 43 | 0.211 | 125 | 0.613 |
| H | 11 | 4 | 0.364 | 1 | 0.091 | 4 | 0.364 |
| P | 239 | 118 | 0.494 | 18 | 0.075 | 116 | 0.485 |
| T | 25 | 18 | 0.720 | 3 | 0.120 | 18 | 0.720 |
| Z | 342 | 208 | 0.608 | 38 | 0.111 | 208 | 0.608 |
| all | 1080 | 639 | 0.592 | 135 | 0.125 | 636 | 0.589 |

## 6. Comparison with the original run (results/e1.json, e1_labels.py)

**What reproduces.** Every observed count of the original run reproduces, or differs by a named parsing rule.
T1 primary, all sections: labels against the full page S = 103 (original 103), labels against half B 59 (59),
pseudo-labels against half B 75 (74; random tie-breaks). Sections: pharmaceutical 18 / 5 / 13 (original 18 / 5 / 12),
biological 25 / 17 / 26 (25 / 17 / 26), zodiac 38 / 22 / 22 (38 / 22 / 21). T2: the same 12 pairs, the same drop
(f39r -> f95r2, a herbal page with no labels), A exact 3, A distance-1 23 in both runs, B 0.694 here against 0.698
(the original strips braces, so a few more types coincide); p 0.77 / 0.34 / 0.87 in both. T3: 126 first words,
226 pharmaceutical label types, F in L = 0, F' in L = 13, F' within distance 1 = 62 in both; F within distance 1 is
25 here and 26 in the original. Run with the original's own rules ("all rules of e1_labels.py together" in 4 (i))
this script gives the original's 50 pages and 895 label tokens.

**Which reading.** On the primary line (2+ glyphs, exact, all sections) neither run meets O1, O2 or O3 exactly:
R_label(B) is not above 1 (p 0.21 here, 0.20 original), R_pseudo is (p 0.003 here, 0.006 original), but the interval
of the log difference includes 0 (-0.41 to 0.10 here, -0.41 to 0.11 original). O1 fails on its third clause, O2 on
its first. The honest label is "none; nearest to O1". The biological section alone meets O1 in both runs. The
pharmaceutical section does not: its interval is below 0, but its pseudo-labels are not above 1 (p 0.35 here, 0.40
original), which O1 requires. The secondary distance-1 line gives O2.

**Where the original departs from the pre-registration text.**

1. Words holding an apostrophe are dropped (`OK = ^[A-Za-z]+$`). The pre-registration drops only words with `?`
   or `@nnn;`. 95 tokens. Effect: label tokens 1,159 instead of 1,164, running tokens 37,458 instead of 37,554; no
   S changes.
2. `{..}` braces are stripped, so `{ck}eo` is matched as `ckeo`. The text says "kept as glyphs", which can be read
   either way. 374 tokens; no T1 number changes, T2 Jaccard moves in the third decimal.
3. `<~>` is deleted, not treated as a break, so six lines of f34r have two words fused each. A bug; no effect on
   any reported number.
4. Eligibility is "any label token" and not "any label of the length under test", so f49v and f76r, whose labels
   are all single glyphs, count as eligible (55 pages, not 53). f76r is alone in its stratum and drops out. f49v
   joins the herbal stratum with no labels and only serves as a permutation target: the herbal+text null mean is
   0.25 on 4 pages there and 0.33 on 3 pages here. The 5+ glyph variant has the same fault.
5. The 5+ glyph pseudo-labels are not rebuilt for the 5+ glyph labels: the original keeps the pseudo-labels of
   the 2+ run that happen to be 5+ glyphs long (680 pseudo-labels for 667 labels). Matched properly (665 for 670)
   R_pseudo is 1.33, p 0.021, where the original has 1.246, p 0.049. Secondary line only.
6. The bootstrap adds 0.5 to every sum before taking logs. This is not in the pre-registration, and the "point"
   values are therefore not the log ratio of the R values printed beside them: pharmaceutical -0.767 printed,
   log(0.488 / 1.102) = -0.815. With S_pseudo = 0 the herbal+text line "0.693, CI 0.0 to 1.03" is produced by the
   0.5 alone and means nothing. On the sections with real counts the effect is small (table in 4 (i)).
7. p is (count + 1) / (N + 1), the text says the plain share. Immaterial.
8. T3: F' strips the gallows only from words of 4+ glyphs and leaves the 14 non-gallows words in F'. Neither is in
   the text; both give 13 matches. `Fstripped_in_L_words` lists 8 types for a count of 13 tokens.
9. T3: on 11 herbal pages the true first word holds an `@nnn;` code and is dropped, so "the first word" is the
   second word of the line (list in section 3), and the control positions shift with it. It cannot change F in L,
   which is 0 of 126 either way.
10. Empty loci are skipped before the odd/even split. No effect found.

None of these moves a headline number. The original is not wrong on any count it prints.

**Where the design, not the code, is weak.**

- (i) Parsing. Dropping or keeping `?` words, commas as joins, braces, apostrophes: R_label(B) stays 1.11 to 1.15,
  R_pseudo 1.26 to 1.35, the interval always includes 0. Reading commas as joins removes 29 of 103 full-page hits
  but leaves R at 1.16. The one choice that matters is the reading of `[a:b]`: with the second reading R_pseudo
  falls to 1.20 (p 0.03) and the biological interval becomes -0.26 to 0.16, so the one section that met O1 no
  longer does.
- (ii) Pseudo-labels. The frequency match is good on average: real labels mean 35.2, median 2, 41% never in
  running text; pseudo-labels mean 35.7, median 3, 40% hapax. But only 249 of 890 pairs have the same frequency
  and 423 are within +-20%. Restricted to those (467 labels, none of frequency 0): R_pseudo 1.27 (p 0.010),
  R_label(B) 1.05 (p 0.36), log difference -0.18 (-0.43 to 0.03). Same picture, still not O1.
  The real weakness is the split itself. With the halves swapped (pseudo-labels from the even lines, scoring
  against the odd lines) the primary line reads R_label 1.21 (p 0.029), R_pseudo 1.23 (p 0.007), log difference
  -0.01 (-0.18 to 0.17): O2, not "nearest to O1". The pharmaceutical section turns round completely: labels
  against the even lines S = 5 for 10.3 expected (R 0.48, p 0.98), against the odd lines S = 14 for 9.3 expected
  (R 1.51, p 0.045). The biological section no longer meets O1 (label p 0.07, interval -0.36 to 0.19). So the
  "labels are detached on the pharmaceutical pages" figure, and the biological O1, are properties of which lines
  were called half B. The only split-free number is labels against the full page: S 103 for 90.3 expected,
  R 1.14, p 0.038 (0.035 original), a weak same-page link, with no section significant on its own.
- (iii) The null. A permutation leaves a page on its own text with probability 1/n, so R is biased towards 1.
  Against "every other page of the stratum" the primary line is R 1.18 (full page), 1.17 (labels, half B), 1.34
  (pseudo), from 1.14, 1.11, 1.28: all three move together and no reading changes. The big strata (P 15, B 11,
  Z 12 pages) carry the result; strata of 3 (C/?/4, H/A/1) and 5 (A/?/4) pages add 22 of the 103 hits. In the
  cosmological stratum of 3 pages the labels score 14 against 9.0 from the other two pages; the p values of the
  "other page" null in the A,C and H,T rows (0.0000) are artefacts of a null with a handful of possible values
  and should not be quoted. The zodiac, astronomical and cosmological pages carry no language, so their strata
  are (I, none, hand) only.
- (iv) T3 first locus. On all 129 herbal pages the first running-text locus is the first paragraph line (it opens
  with `<%>`). On f41v and f49v it is coded `+P0` / `=P0` and follows a label locus, but it is still the first
  line of the paragraph. The fault is in the first word, not the first line (point 9 above). Also: 112 of the 126
  first words begin with p, t, k or f, so F in L = 0 says only that pharmaceutical labels do not start with a
  gallows; with it stripped, F' matches at 13 of 126 (10.3%), the same as words 2 to 4 of the line (33 of 351,
  9.4%). The pre-registered criterion (twice every control, 5+ matches) is not met; that conclusion stands.
- T2. The three "certain" pairs all point at f102r1 or f102r2, which have 4 label tokens of 3+ glyphs each, and
  none of those occurs on any Language A, hand 1 herbal page: the null for A is identically 0 and the test cannot
  detect anything there. f48r and f48v have a null pool of 5 pages. The cell reference is ignored, so A counts
  every label on the target page, not the label of the matched plant. T2 is a null with almost no power, as the
  pre-registration says it would be.

**Post hoc (section 5).** 59% of label tokens of 2+ glyphs (639 of 1,080) occur somewhere in the running text and
12.5% (135) on their own page; pharmaceutical labels are the lowest on both counts (49% and 7.5%), biological the
highest (73% and 21%).

