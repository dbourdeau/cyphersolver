# Skip-on-double rule: key tests (issue #3028)

`skip_rule_tests.py` re-tests key families on the open block (LP2 pp. 0-55, scans
17-72, 12,956 runes) **under the skip-on-double rule**, with a positive and a negative
control for every family. Stdlib only. The rune transcription is not included: the
script fetches the rtkd master pinned in `verify_lp.py` (same commit, size and SHA-256)
and checks the open block against `LP2_IDX_SHA256`.

```
python3 skip_rule_tests.py --fetch doublets t7 simulate              # seconds
python3 skip_rule_tests.py --fetch primes totient grid --randoms 20   # minutes
python3 skip_rule_tests.py --fetch all --jobs 6                       # hours (layers, crib)
```

`--fetch` also downloads the two public-domain texts used for the English model
(Gutenberg #2944 Emerson, *Essays First Series*; #45315 Blake, *The Marriage of Heaven
and Hell*) into the temp dir. `--corpus EMERSON BLAKE` uses local copies instead.
Gutenberg headers change over time, so the corpus is not hash-pinned; numbers below
may move in the second decimal.

## The rule and how it is decrypted

Encryption: `c = p + s*k[j]` (mod 29). If the result equals the previous ciphertext
rune, the encryptor takes `k[j+1]` instead, with probability 0.84. Literal-F (as on
LP2 56) optionally passes F unencrypted without advancing the key.

Decryption: a skip at position i is possible only when
`c[i] - s*k[j+1] == c[i-1] - s*k[j]`. Every such branch, and every `c = F` under
literal-F, is kept in a beam (width 8) scored with an English rune-trigram model. The
score is the mean log-probability per rune (English about -7.8, random about -11;
short segments searched with many variants reach about -10.4, hence the controls).

Each family is searched with sign +/-, atbash on/off, literal-F on/off; the key is
restarted on every page (first 120 runes) and run continuously over the block, and for
cyclic keys every start offset is tried on the first page (80 runes).

Positive control: 120 runes of held-out English (Emerson runes 260000+, not in the
model) encrypted with one member of the family, skips at 84 %, literal-F.
Negative control: random plaintext + random key + the same rule (same doublet deficit),
searched with the same family; for the digest, random 512-bit digests on the real block.

## Results (run of 22 Dec 2026, local copies of the same Gutenberg texts)

`--jobs 6`. Score = mean log-prob per rune of the best variant (higher = more English).

| family | keys | positive control | real block | negative controls | real beats |
|---|---|---|---|---|---|
| primes p, p-1, p+1 | 3 | -7.99, 120/120 | -10.967 | 20 random texts: -11.09 to -10.76 | 8/20 |
| totient phi(n), phi(n) from 2, phi(phi(n)), Phi(n) | 4 | -7.99, 120/120 | -10.896 | 20 random texts: -11.20 to -10.77 | 15/20 |
| base-60 grid (4 orders x 3 conversions + differences) and 3 magic squares, cyclic, all starts | 19 | -7.80, 80/80 | -10.455 | 20 random texts: -10.77 to -10.37 | 18/20 |
| 73.jpg digest, 111 conversions incl. divisions by 1033, 3301, 29, 1033x3301, 3299 | 111 | -7.80, 80/80 | -10.682 | 20 random digests on the real block: -10.74 to -10.43 | 3/20 |
| 4 layers: 34 book words x (p, p-1, p+1, phi(n)) x signs, both reading directions | 544 | -7.99, 120/120 | -10.597 | 3 random texts: -10.59, -10.41, -10.36 | 0/3 |

All families are at chance. The best real decryptions are gibberish (for example
"CMTHESIWFDRSTHAUCEAAFNGB..." for the grid).

Crib-drag running key (150 cribs of 4-8 runes, hits over the 99.9th percentile of
random key fragments):

| text | C-P | P-C | C+P | atb(C-P) | atb(P-C) | atb(C+P) |
|---|---|---|---|---|---|---|
| open block (real) | 2034 | 1879 | 1997 | 2025 | 2129 | 2089 |
| random, same doublet deficit #1 | 2020 | 1961 | 1925 | 2056 | 2145 | 2102 |
| random, same doublet deficit #2 | 2023 | 2048 | 1962 | 2070 | 1965 | 2029 |
| positive: English running key, no skip | **3247** | 1753 | 1763 | 2060 | 2131 | 1862 |
| positive: English running key, skip 84 % | **3122** | 1739 | 1873 | 2155 | 2129 | 1953 |
| positive: English running key, skip 100 % | **3151** | 1692 | 1902 | 2125 | 2131 | 1924 |

The crib-drag is local (4-8 rune windows), so the skips barely weaken it; the open block
is at chance in all six directions. A running key from English text is excluded with or
without the skip rule.

Quick checks (`doublets`, `t7`, `simulate`) reproduce the figures in #3028 and the
maintainers' recount: 86 doublets, +1 / -1 = 459 / 431, T7 r = +0.380.

## Notes

- `doublets`: inside-word / across-word / across-sentence rates use the rtkd delimiters
  after joining words split over a line end (`x/y` with no delimiter before `/`).
- `simulate`: the doublet fingerprint of concrete procedures on 40,000 runes of
  held-out English. Only "doublet -> next key value" gives a low doublet rate with no
  excess at +1 or -1. As noted in #3028, this shows the rule is consistent with the
  deficit; any flat key with the same rule looks the same.
- `t7`: the three largest gaps are 712, 662 and 553 and are not consecutive (r = 0.087
  after replacing them); the largest consecutive run 400, 712, 537 (runes 2739-4388)
  gives r = 0.222 when replaced. The dry stretch explains part of T7, not all of it.
- Not included: the prime sentence-sum observation, which used a sentence-length
  cut-off chosen after looking at the data.

Analysis done with Claude (Anthropic) in Claude Code. Contributor: Genex22.
