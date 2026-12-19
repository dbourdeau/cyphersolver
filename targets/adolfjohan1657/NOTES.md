# Prince Adolf Johan to Count Magnus Gabriel De la Gardie (1657–1658)

## Target and Archival Scope

- **Archive:** Riksarkivet (Stockholm), *Magnus Gabriel De la Gardies samling*, `SE/RA/720222/01/C/I/E 1329` (1647–1658), digitized volume `R7000017` (`https://lbiiif.riksarkivet.se/arkis!R7000017/manifest`, Public Domain Mark).
- **Documents solved here (both completely bare — zero contemporary `Translat` or interlinear glosses):**
  1. **Dispatch A — Elbing, 6/16 November 1657** (`R7000017_00177–00182`, cipher on `00178–00181`, endorsed *Psent. Reval d. 3. Feb. 1658*): 62 bare German cipher spans, **787 cipher tokens** (`696` active + `91` inter-band gap nulls = `11.6%`; inline `20: 30:` in `00178` are plain Arabic numerals with colons).
  2. **Dispatch B — Marienburg, 15/25 April 1658** (`R7000017_00293–00295`, cipher on `00293–00294`, endorsed *Psent. d. 7 May 1658*): 29 intact bare German cipher spans, **327 cipher tokens** (`300` active + `27` inter-band gap nulls = `8.3%`); lower-right margin of image `00294` suffers physical paper loss (`[torn]`).
- **Combined:** **1,114 / 1,114 (`100.00%`)** intact cipher tokens deterministically verified by `verify_replay.py`, covering `68` observed active letter codes and `26` observed gap nulls.
- **Companion Zenodo reports:**
  - `E 1329` (`R7000017`, 1657–1658): `10.5281/zenodo.25377845`
  - `E 1330` (`R7000027`, Jan 1659 sister volume, Swedish & German + 3-code guard-null brackets): `10.5281/zenodo.25376650`

## Cryptographic System and Sibling Key Lineage

Both dispatches use the Royal Swedish Chancery **`+37/+28` homophonic alphabet** (`80` active letter codes across bands `4–20`, `31–50`, `63–87`, `91–108`) with inter-band gap nulls (`1–3`, `21–29`, `51–59`, `109–112`, `119`). This belongs to the same Swedish royal chancery matrix family previously documented in `targets/cantersten1648/`, `targets/kock1655/`, `targets/lilliecrona1657/`, and `targets/ralamb1657/`.

Earlier letters in `E 1329` itself show the operational evolution of Adolf Johan's key: May 1657 (`00109–00112`, with contemporary `Translat`) uses leading-zero vowel codes (`01–010`) and century markers (`200/300/800`); August 1657 (`00130–00133`, with `Translat`) transitions to the pure `1–108` `+37/+28` alphabet; November 1657 & April 1658 (bare, solved here) add single/double gap nulls; January 1659 (`E 1330`) adds 3-code guard-null brackets.

Crucially, **all 9 of 9 (`100.00%`) previously unattested `matrix_rule` predictions** inferred from the `+37/+28` mathematical stride in `E 1330` (`44=z`, `68=h`, `77=ö`, `81=z`, `91=c`, `95=b`, `97=o`, `98=u`, `108=i`) are directly attested in bare 1657–1658 German plaintext here (*beziehen*, *teutschland*, *österreichis*, *czarnecki*, *glucklichen*, *bromberg*, *pohlen*, *russland*).

## Statistical Validation (1,000-Permutation `de17` 5-Gram Monte Carlo)

Holding all gap-null positions fixed and randomly permuting the observed active letter assignments across 1,000 Monte Carlo draws under Tydwerk's 17th-century German 5-gram language model (`de17`, `n=5`, seeds `1657`, `1658`, `16571658`):

- **Dispatch A (Elbing, 6/16 Nov 1657, 787 tokens / 696 active):** `2.7986 bpt` vs. null `6.9347 ± 0.1291` → **`z = +32.03`**, `1,000/1,000` beaten (`p < 0.0010`).
- **Dispatch B (Marienburg, 15/25 Apr 1658, independent 5-month holdout, 327 tokens / 300 active):** `2.9279 bpt` vs. null `6.7340 ± 0.1815` → **`z = +20.97`**, `1,000/1,000` beaten (`p < 0.0010`).
- **Combined A + B (1,114 tokens / 996 active):** `2.8284 bpt` vs. null `6.9183 ± 0.1318` → **`z = +31.02`**, `1,000/1,000` beaten (`p < 0.0010`).

Note: These permutation tests validate the exact `+37/+28` key assignment against the transcribed bare German cipher streams; all transcriptions and readings were produced by AI sessions directed by Viktor Kvant without an independent human eye-check.

## Transcription doubts

All transcriptions were read from full-resolution Riksarkivet IIIF scans (`R7000017`) by AI sessions directed by Viktor Kvant (no independent human eye-check yet).

- 99 (fol. 00293, span B09) - read: 99; checked: image, decode; `18 99 31 9 8 73` decodes literally as `pahlen` (variant/scribal spelling for *Pohlen*, contrasting with `65 97 96 46 107 36` = `pohlen` four lines below in B13); kept literally as `pahlen` in `decryption_marienburg_1658.txt` and `reading_marienburg_1658.md`.
- 92 10 8 37 45 101 (fol. 00294, span B19b) - read: 92 10 8 37 45 101; checked: image, decode; decodes literally as `ireten` immediately after a right-margin paper tear following `sehr zum fr[torn]` (B19a); left unrestored across the physical tear.
- 20: 30: (fol. 00178, between spans A09a and A09b) - read: 20: 30:; checked: image, decode; written with trailing colons as plain Arabic numerals (*des tages zu 20: 30: knechte*), not cipher codes `20=b, 30=NULL`; excluded from cipher token count and bracketed as clear text in `reading_elbing_1657.md`.

## Remaining gaps

- 5 partially truncated cipher words along the physically torn right margin of `R7000017_00294` (spans B19a/b, B20, B21a/b, B22a/b, B23–B24c: `fr[torn]ireten`, `[torn]tiones`, `uor[torn]en`, `[s]ecreten tract[aten mit]`, `sich befu[rchtet]`, `österreichis[che mi]nister isola`, `durch[dringen]`) — blocker: illegible (the manuscript paper itself is physically missing along the outer edge of image `00294`; only intact ink tokens are transcribed and decoded).
- 12 unattested `matrix_rule` entries in `key.tsv` (`15=x, 38=å, 48=y, 75=å, 76=ä, 78=f, 85=y, 87=k, 93=p, 103=å, 104=ä, 105=ö`) — blocker: no-key-material (German orthography in `E 1329` does not require Swedish `å`, and the remaining rare high-band homophones simply did not occur in these 1,114 tokens; `15=x, 38=å, 75=å, 76=ä, 78=f, 85=y, 103=å` are attested in the Swedish sister volume `E 1330`).

## Escalation

- [x] siblings: inspected the full chronological sequence of `E 1329` (`R7000017`, 1647–1658) including the earlier glossed witnesses (`00109–00112`, `00130–00133`) and the 1659 sister volume `E 1330` (`R7000027`, Zenodo `10.5281/zenodo.25376650`), confirming key evolution and all 9/9 matrix predictions.
- [x] clear-pages: read all surrounding clear German prose, dates, signatures (*Adolph Johan*), and Reval receipt endorsements (`00177–00182`, `00293–00295`).
- [x] known-keys: checked `targets/cantersten1648/`, `targets/kock1655/`, `targets/lilliecrona1657/`, `targets/ralamb1657/`, DECODE, and Cyphersolver (`E 1329`, `R7000017`: 0 prior entries).
- [x] print: checked published correspondence of Magnus Gabriel De la Gardie and Prince Adolf Johan; no published decipherment of these two bare 1657–1658 cipher dispatches was found.
- [ ] archives: physical inspection of `SE/RA/720222/01/C/I/E 1329` at Riksarkivet Stockholm (or recipient copies in Reval) was not performed in person; all readings rely on the full-resolution IIIF scans.
