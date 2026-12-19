# Carlotti 1917 (`10803`–`10813`) Structural Verification & 9-Dispatch Skeleton Audit

Supplement for `research/carlotti1917_ddi/README.md`, checking the two structural claims left unchecked on 18 Dec 2026 (`10813` three-book split and `10807` tail gap), plus the 9-dispatch `CB1` skeleton table. Every count and p-value below is generated programmatically by `make_structural_proof.py` directly from `wave7_ciphertexts.json` and `wave7_131_codebook_entries.tsv` (`CB1 = 61`, `CB2 = 33`, `CB3 = 37`).

## 1. Primary Proof (Gate 5 Out-of-Sample): Cat. `10813` Seg 1 (`pos 0..53`) Is NOT `CB1`

- **`32,000–40,200` band enrichment:** **`12/54` (`22.2%`)** of `10813` Seg 1 codes lie in `32,000–40,200` vs. **`3/772` (`0.4%`)** numeric tokens across all 10 `CB1` dispatches (`10803–10812`: `33528, 38543, 40118`; exact one-sided hypergeometric `log10(p) = -12.2`).
- **Zero cross-document vocabulary overlap:** **`0` shared codes** (numeric or raw token) between `10813` Seg 1 (`52` unique codes) and all `773` body tokens (`772` numeric tokens) of `10803–10812` combined.
- **Zero codebook hits:** `10813` Seg 1 has `0` `CB1`, `0` `CB2`, and `0` `CB3` hits.
- **Correction to our earlier `10804` ceiling note:** `10804` does **not** top out at `31,995`. Its top numeric tokens are `31338, 31910, 31914, 38543, 289355`, including 5-digit `38543` (`pos 205`) and a 6-digit splice `289355` (`pos 143`). Across `10803–10812`, `8` numeric tokens exceed `32,000`: `33528, 38543, 40118, 47398, 56256, 96731, 289355, 820100`. The proof that Seg 1 is a separate covering-note codebook therefore rests on the cross-document band enrichment and **`0` shared codes**, NOT on a `31,995` ceiling.
- *Tokenization note:* Stripping `10810`'s trailing clear word `italia` alongside `carlotti ambassadeur` yields `773` body tokens across `10803–10812` (`772` strictly numeric, excluding `maggio` in `10806`), vs. `776` body tokens if `italia` is left attached; either way, `0` codes overlap Seg 1 and `3` lie in `32,000–40,200`.

## 2. Cat. `10813` Three-Book Split (`n = 1,055` body tokens; `1,053` with digits)

Reconciling with `research/carlotti1917_ddi/README.md`, `10813` has `1055` whitespace body tokens (containing zero transcript line numbers), of which two carry no digits: `d` (pos `78`), `§§` (pos `680`) (`1053` tokens contain digits; `1043` are strictly `isdigit()`, as Seg 3 also contains `10` dotted/partial numeric tokens: `205..`, `2.232`, `26..9`, `...60`, `236.9`, `21.20`, `1.289`, `2.282`, `22.91`, `2.609`, plus `§§` which is already counted in the two no-digit tokens — `1055 - 2 = 1053`, `1053 - 10 = 1043 = 54 + 243 + 746`).

| Segment | 0-based pos | Tokens (strictly numeric) | Min–Max (Median) | `< 14,000` (numeric) | `< 10,000` (numeric) | Hits (`CB1` / `CB2` / `CB3`) |
|---|---|---:|---:|---:|---:|---:|
| **Seg 1 (covering note)** | `0..53` | `54` (`54`) | `11–40192` (`25404`) | `11/54` (`20.4%`) | `4/54` (`7.4%`) | `0 / 0 / 0` |
| **Seg 2 (`CB2`)** | `54..297` | `244` (`243`) | `55–20512` (`6940`) | **`242/243` (`99.6%`)** | `164/243` (`67.5%`) | `1 / 78 / 1` |
| **Seg 3 (`CB3`)** | `298..1054` | `757` (`746`) | `1509–94779` (`20602`) | `142/746` (`19.0%`) | **`8/746` (`1.1%`)** | `0 / 0 / 160` |

- **Seg 2 vs. Seg 3 range & vocabulary disjointness:** `242/243` (`99.6%`) numeric codes `< 14,000` in Seg 2 vs. `142/746` (`19.0%`) in Seg 3 (`log10(p) = -126.7`); at `< 10,000`, `164/243` (`67.5%`) vs. `8/746` (`1.1%`, `log10(p) = -113.3`); Mann-Whitney `p = 1.02e-103`. *(Self-correction vs. our earlier draft: the earlier draft mislabeled `< 10,000` as `< 14,000` on Seg 3 and wrote `8/755` instead of `8/746` `< 10,000` / `142/746` `< 14,000`.)*
- **Shared-code audit across segments:** Seg 1 ∩ Seg 2 = `0`, Seg 1 ∩ Seg 3 = `0`, Seg 2 (`175` unique numeric codes) ∩ Seg 3 (`475` unique numeric codes) = **`1` code (`13551`)**. Codebook-table hits inside Seg 2 are `1` `CB1` (`8493` at pos `68` (`all'`)), `78` `CB2`, and `1` `CB3` (`13551` at pos `203` (`Il`)); earlier draft text hardcoded `0 / 78 / 0`.
- **Seg 1 vs. Seg 2:** `>= 10,000` is `50/54` (`92.6%`) in Seg 1 vs. `79/243` (`32.5%`) in Seg 2 (`log10(p) = -16.2`, Mann-Whitney `p = 3.21e-21`).

## 3. Cat. `10807` (Serial `431`, `n = 199` body tokens): Tail Gap Is Suggestive, NOT Proven

**WITHDRAWAL:** We explicitly **withdraw** our earlier draft claim that post-hoc binomial `p = 0.00147` confirms a mid-message codebook switch in `10807`.

- **`pos 0..140` (`n = 141`):** `15` `CB1` hits (`10.6%`), at positions `[3, 6, 17, 23, 28, 37, 40, 44, 45, 71, 90, 112, 123, 131, 140]`.
- **`pos 141..198` (`n = 58`):** `0` `CB1`, `0` `CB2`, `0` `CB3` hits.
- **Exact probabilities (`N = 199`, `K = 15`, gap `L = 58`):**
  - One-sided fixed-tail hypergeometric `p(0 hits in last 58 slots) = 0.00452` *(note: post-hoc, because the cut at `pos 141` was chosen after seeing the last hit at `pos 140`)*.
  - **Exact inclusion-exclusion scan statistic** `p(at least one gap >= 58 anywhere among 15 hits in 199 slots) = 0.07224` (`977586020276451809056` / `13532210127282281622264`). *(Excluding the leading serial token `431`, `N = 198`: fixed-tail `p = 0.00437`, scan statistic `p = 0.06983`.)*
- **Numeric range check:** Head median `16009` (max `47398`) vs. tail median `15382` (max `40118`, one `> 32k` token `40118`), Mann-Whitney `p = 0.5360` — the numeric range does **not** shift toward `CB2` or `CB3`.
- **Conclusion:** **Suggestive, NOT statistically proven** (`p = 0.07224 > 0.05` after correcting for scanning all `16` gaps).

## 4. 9 Unpublished Dispatches (`10803, 10805–10812`): Skeleton Coverage Table

- **Coverage range:** **`0.0%–15.9%`** `CB1` hits across the 9 unpublished dispatches (0 `CB2` hits, 0 `CB3` hits). This is consistent with the low coverage noted in `research/carlotti1917_ddi/README.md` (`13–17%` for the core dispatches, down to `0.0%` for `10810`).
- **Recommendation:** **Keep strictly inside `research/carlotti1917_ddi/`**; do **NOT** open a premature `targets/carlotti1917/` folder until more of the 9 dispatches can be read beyond sparse skeletons.

| Cat. ID | Serial | Body tokens | `CB1` hits | `CB1 %` | `CB2` | `CB3` |
|---|---|---:|---:|---:|---:|---:|
| `10803` | `412` | `63` | `8` | `12.7%` | `0` | `0` |
| `10805` | `421` | `47` | `7` | `14.9%` | `0` | `0` |
| `10806` | `426` | `107` | `17` | `15.9%` | `0` | `0` |
| `10807` | `431` | `199` | `15` | `7.5%` | `0` | `0` |
| `10808` | `432` | `21` | `3` | `14.3%` | `0` | `0` |
| `10809` | `433` | `28` | `4` | `14.3%` | `0` | `0` |
| `10810` | `462` | `34` | `0` | `0.0%` | `0` | `0` |
| `10811` | `471` | `26` | `2` | `7.7%` | `0` | `0` |
| `10812` | `472` | `19` | `2` | `10.5%` | `0` | `0` |
