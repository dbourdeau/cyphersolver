# Prince Adolf Johan to Count Magnus Gabriel De la Gardie (1657–1658)

Status: read in part (136 of 144 cipher words, 0.944; Elbing 101/101 read, Marienburg 35/43 read in part with 8 torn-margin holes; read with known key)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Target and Archival Scope

- **Archive:** Riksarkivet (Stockholm), *Magnus Gabriel De la Gardies samling*, `SE/RA/720222/01/C/I/E 1329` (1647–1658), digitized volume `R7000017` (`https://lbiiif.riksarkivet.se/arkis!R7000017/manifest`, Public Domain Mark).
- **Documents solved here (both completely bare — zero contemporary `Translat` or interlinear glosses):**
  1. **Dispatch A — Elbing, 6/16 November 1657** (`R7000017_00177–00182`, cipher on `00178–00181`, endorsed *Psent. Reval d. 3. Feb. 1658*): 62 bare German cipher spans, **787 cipher tokens** (`696` active + `91` inter-band gap nulls = `11.6%`; inline `20: 30:` in `00178` are plain Arabic numerals with colons); **101 of 101 cipher words read (`100.0%`, 0 holes)**.
  2. **Dispatch B — Marienburg, 15/25 April 1658** (`R7000017_00293–00295`, cipher on `00293–00294`, endorsed *Psent. d. 7 May 1658*): 29 intact bare German cipher spans, **327 cipher tokens** (`300` active + `27` inter-band gap nulls = `8.3%`); lower-right margin of image `00294` suffers physical paper loss (`[torn]`); **35 of 43 cipher words read (`81.4%`, 8 torn-margin holes)**.
- **Combined:** **1,114 / 1,114 (`100.00%`)** intact cipher tokens and **136 / 144 (`94.4%`)** cipher words deterministically verified span-by-span by `verify_replay.py` against `word_ledger.tsv`.
- **Companion Zenodo reports:**
  - `E 1329` (`R7000017`, 1657–1658): `10.5281/zenodo.25377845`
  - `E 1330` (`R7000027`, Jan 1659 sister volume, Swedish & German + 3-code guard-null brackets): `10.5281/zenodo.25376650`

## Cryptographic System, Key Provenance, and Differences from `kock1655`

Both dispatches use the Royal Swedish Chancery **`+37/+28` homophonic alphabet** (`80` active letter codes across bands `4–20`, `31–50`, `63–87`, `91–108`) with inter-band gap nulls (`1–3`, `21–29`, `51–59`, `109–112`, `119`). This is a **sibling variant** of the known Royal Swedish Chancery table previously documented in `targets/kock1655/key.tsv` and `targets/cantersten1648/` (`method: read with known key`), with its exact null structure and 9 previously unattested matrix cells independently confirmed across `E 1329` and `E 1330`.

### Why `adolfjohan1657` is a sibling variant of `kock1655` (2 directly conflicting cells + distinct gap-null mechanism)

Comparing `targets/adolfjohan1657/key.tsv` with `targets/kock1655/key.tsv` across all 79 shared numeric codes shows agreement on 77 active letter cells and **2 directly attested conflicting cells**, plus a systematic difference in the null band:

1. **`27`: `i` in `kock1655` vs. `NULL` in `adolfjohan1657` (10 word-boundary occurrences in Elbing 1657; recounted from the transcription at the round-18 claims review, 20 Dec 2026):**
   - `A12` `schwirigkeit [27] halben`, `A30` `wedter [27] nicht`, `A33` `konig [27] casimirus`, `A37` `[109 24] bromberg [27]`, `A42` `custrin [27]`, `A43` `pommern [27]`, `A45` `wirdt [27]`, `A56` `die [27] moscowiter`, `A57` `[27] dergleichen`, `A58` `also [27]`. Reading `27=i` produces garbled non-words at every single occurrence.
2. **`109`: `ö` in `kock1655` vs. `NULL` in `adolfjohan1657` (9 word-boundary occurrences across both dispatches: 5 in Elbing, 4 in Marienburg; recounted 20 Dec 2026):**
   - `A32` `[109] pleitner`, `A34` `der [109] zu`, `A37` `[109 24] bromberg`, `A39` `oder [109]`, `A61` `schweden [109]`, `B12` `tractaten [109] einzulassen [109]`, `B24b` `nister [119 109] isola`, `B24c` `des seinen [109] durch`. Actual `ö` in `adolfjohan1657` is encoded by `40` (`könig`, `göritz`, `österreich`) and `77` (`österreichis`), never `109`.
3. **Inter-band gap nulls (`21–29` and `51–59`):** `adolfjohan1657` deploys all 18 codes inside `21–29` and `51–59` actively as single/double word-separating nulls, whereas `kock1655` restricts nulls to `1–3` and `110+` (`110–2092`).

Earlier letters in `E 1329` itself show the operational evolution of Adolf Johan's key: May 1657 (`00109–00112`, with contemporary `Translat`) uses leading-zero vowel codes (`01–010`) and century markers (`200/300/800`); August 1657 (`00130–00133`, with `Translat`) transitions to the pure `1–108` `+37/+28` alphabet; November 1657 & April 1658 (bare, solved here) add single/double gap nulls; January 1659 (`E 1330`) adds 3-code guard-null brackets.

All **9 of 9 (`100.00%`) previously unattested `matrix_rule` predictions** (`44=z`, `68=h`, `77=ö`, `81=z`, `91=c`, `95=b`, `97=o`, `98=u`, `108=i`) are directly attested in bare 1657–1658 German plaintext here (*beziehen*, *teutschland*, *österreichis*, *czarnecki*, *glucklichen*, *bromberg*, *pohlen*, *russland*).

## Reproducible Statistical Validation (`docs/_validate.py`)

Validated directly in-repository via `python3 docs/_validate.py adolfjohan1657` against `validation.tsv` (`1,114` read tokens, `0` unread, `94` types, `993` decoded letters, period model `de-1640s`):

- **Reading (key K):** `-2.143` (claimed per occurrence `-2.143`, polyphony `0.0`)
- **Random keys (`n = 200`):** `-6.233 ± 0.467`, max `-5.184` → **`z = 8.8`**, `p = 0.005`
- **Shuffled refit (`n = 6`):** `-3.461 ± 0.038`, max `-3.434` → **`z = 34.7`**
- **Annealer power:** `-2.760` (real text, random start)
- **Verdict:** **`pass`**

## Transcription doubts

All transcriptions were read from full-resolution Riksarkivet IIIF scans (`R7000017`) by AI sessions directed by Viktor Kvant (no independent human eye-check yet).

- 99 (fol. 00293, span B09) - read: 99; checked: image, decode; `18 99 31 9 8 73` decodes literally as `pahlen` (variant/scribal spelling for *Pohlen*, contrasting with `65 97 96 46 107 36` = `pohlen` four lines below in B13); kept literally as `pahlen` in `decryption_marienburg_1658.txt`, `word_ledger.tsv`, and `reading_marienburg_1658.md`.
- 92 10 8 37 45 101 (fol. 00294, span B19b) - read: 92 10 8 37 45 101; checked: image, decode; decodes literally as `ireten` immediately after a right-margin paper tear following `sehr zum fr[torn]` (B19a); left unrestored across the physical tear.
- 20: 30: (fol. 00178, between spans A09a and A09b) - read: 20: 30:; checked: image, decode; written with trailing colons as plain Arabic numerals (*des tages zu 20: 30: knechte*), not cipher codes `20=b, 30=NULL`; excluded from cipher token count and kept as clear text in `reading_elbing_1657.md`.

## Remaining gaps

- 8 partially truncated cipher words along the physically torn right margin of `R7000017_00294` (detailed in `word_ledger.tsv`: `B19a/b fr[torn]ireten`, `B20 [torn]tiones`, `B21a/b uor[torn]en`, `B22a tract[aten]`, `B23 befu[rchtet]`, `B24a österreichis[che]`, `B24b [mi]nister`, `B24c durch[torn]`) - blocker: illegible; the manuscript paper itself is physically missing along the outer edge of image `00294`, while all 327 intact ink tokens on `00293–00294` decode 100%.

## Escalation

- [x] siblings: inspected the full chronological sequence of `E 1329` (`R7000017`, 1647–1658) including the earlier glossed witnesses (`00109–00112`, `00130–00133`) and the 1659 sister volume `E 1330` (`R7000027`, Zenodo `10.5281/zenodo.25376650`), confirming key evolution and all 9/9 matrix predictions.
- [x] clear-pages: read all surrounding clear German prose, dates, signatures (*Adolph Johan*), and Reval receipt endorsements (`00177–00182`, `00293–00295`).
- [x] known-keys: compared directly against `targets/kock1655/key.tsv` (77/79 shared codes agree; 2 directly attested conflicting cells `27=NULL`, `109=NULL` plus inter-band gap nulls `21–29, 51–59`), `targets/cantersten1648/`, `targets/lilliecrona1657/`, `targets/ralamb1657/`, DECODE, and Cyphersolver (`E 1329`, `R7000017`: 0 prior entries).
- [x] print: checked published correspondence of Magnus Gabriel De la Gardie and Prince Adolf Johan; no published decipherment of these two bare 1657–1658 cipher dispatches was found.
- [n/a] key-rebuild: the kock1655 table is applied; 27 and 109 are nulls here, nothing unread remains in the intact text (added at the round-18 review, 20 Dec 2026).
- [x] retry: every torn-margin word of image 00294 retried against the clerk's spacing; the paper is missing (added at the round-18 review, 20 Dec 2026).
- [ ] archives: physical inspection of `SE/RA/720222/01/C/I/E 1329` at Riksarkivet Stockholm (or recipient copies in Reval) was not performed in person; all readings rely on the full-resolution IIIF scans.
