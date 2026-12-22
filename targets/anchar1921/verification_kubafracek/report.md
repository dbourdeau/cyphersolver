# Independent Blind Verification — `anchar1921` (`ARAP177`, CAW-WBH witness)

- **Verifier:** Jakub Frąckiewicz (`kubafracek`)
- **Date:** 22 December 2026
- **Scope:** Document `ARAP177` (5 May 1921 / Polish reception dated 6 May 1921), Polish telegraph-tape witness at Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (CAW-WBH), signature `I.301.8.660/1`, PDF pp. 44–45 (archive pencil folios 43–44).
- **Source archive & URL:** `https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf`
- **Downloaded PDF SHA-256:** `87ed29dbf29a091e645394badfb0035d36b8a59b0e70c9891cb725a9b66faa20` (138,434,621 bytes, 140 pages)
- **Native images inspected:** Embedded unwatermarked RGB scans extracted directly from the PDF (`p044` xref 88, 3341×2475 px; `p045` xref 90, 3349×2479 px), cropped into line strips and 2×/4× nearest-neighbor zoom sheets outside git (`tmp/verify_anchar1921/`). No scan images are committed.
- **Frozen blind file:** `verification_kubafracek/blind_transcription.txt` (1,784 bytes, strict Unix LF, protected by `.gitattributes` `-text`).
- **Frozen blind file LF SHA-256:** `6647c8de05132c7c765060f66ff7496ce793526c4ae64d39da185d3533bbff16`

## Disclosure and blind-order caveat

- **AI disclosure:** This verification is **AI-assisted** using `Gemini Helium High` (orchestrated by `Gemini Neon`). No human palaeographer checked the images, transcription, or adjudication.
- **Blind-order caveat:** The blind transcription was written and LF-hashed while `targets/anchar1921/` was excluded from git sparse checkout, before opening any repository file for this target (`NOTES.md`, `profile.json`, transcriptions, keys, readings, translations, or replay scripts). However, the blind order rests on our own record, because the LF SHA-256 digest is first published together with the verification result in this pull request.

## Comparison results (script-verified)

Run `python targets/anchar1921/verification_kubafracek/compare_blind_kubafracek.py` (stdlib-only). It verifies the exact LF SHA-256 of `blind_transcription.txt`, parses all 84 surviving groups (`g04`–`g87`) plus the three running counters (`00025`, `00050`, `00075`), compares against both `texts/ARAP177/witness.txt` (CAW-WBH) and `texts/ARAP177/collated.txt` (NARA M316-042-0952), and replays the transposition order (width 22, 205 pairs) and 96-value extended table (`key.tsv`).

### Transcription match rates (`g04`–`g87`, 84 surviving groups / 420 digit slots)

| Comparison | Metric | Result |
|---|---|---:|
| Blind vs `witness.txt` (CAW-WBH) | Group exact match (best-reading digits) | **76/84 (90.48%)** |
| Blind vs `witness.txt` (CAW-WBH) | Group exact match (doubts masked as `?`) | **73/84 (86.90%)** |
| Blind vs `witness.txt` (CAW-WBH) | Digit exact match (both known) | **379/382 (99.21%)** |
| Blind vs `witness.txt` (CAW-WBH) | Digits blind read where `witness.txt` masked `?` | **6** (`g05`, `g08`, `g13`, `g22`, `g27`, `g85`) |
| Blind vs `witness.txt` (CAW-WBH) | Digits `witness.txt` read where blind masked `?` | **0** |
| Blind vs `collated.txt` (NARA primary) | Group exact match (best-reading digits) | **54/84 (64.29%)** |
| Blind vs `collated.txt` (NARA primary) | Digit exact match (both known) | **359/387 (92.76%)** |

*(18 of the 84 surviving groups carry genuine known-digit differences between the CAW-WBH Polish reception and the NARA M316-042-0952 primary copy.)*

### Decode replay comparison (width 22, 205 pairs, `key.tsv` extended 96-entry table)

| Comparison | Result |
|---|---:|
| Repo `witness.txt` vs NARA primary exact numeric pairs | **140/205** |
| Blind best-reading vs NARA primary exact numeric pairs | **142/205** |
| Blind best-reading vs repo `witness.txt` exact numeric pairs | **198/205** |
| Blind best-reading vs repo `witness.txt` exact key values | **198/205** |

## Visual adjudication of every mismatch and doubt

All disputed positions were inspected on raw 4× nearest-neighbor crops from the native unwatermarked scans with no overlay. Cipher expectations are noted strictly as secondary checks after judging the ink.

| Group | Blind raw | `witness.txt` | NARA `collated.txt` | Pair(s) affected | Ink adjudication |
|---|---|---|---|---|---|
| `g05` | `17201` | `?7201` | `47201` | p134 (`5.1`, NARA `43=ме`, blind `13=ф`) | **Genuine ink reading `1`.** First digit is a clear serifed `1` (vertical stem, short base, faint colon/speck to its right); no diagonal stroke of `4`. Real reception error vs NARA `47201`. |
| `g08` | `97352` | `97?52` | `97453` | indicator (`8.3`) | **Genuine ink reading `3`.** Clear open-left `3`, identical to neighboring `3`s. Middle digit `8.3` is an indicator and does not enter the payload. |
| `g10` | `375236` | `3?236` | `35236` | (6-digit tape anomaly) | **Genuine 6-digit printing `375236`.** Extra `7` cleanly inserted between `3` and `5` on the Hughes tape; `witness.txt` masks the 5-slot misalignment as `3?236`. |
| `g13` | `398?69` | `?9669` | `29669` | p81 (`13.1`), p103 (`13.3`) | **d1:** faint `3` (curved left ends, no sharp base bar of `2`), leaving `witness.txt`'s `?` cautious. **d3:** **blind slip / smudge-ambiguity** — a brown stain covers the top-right loop; ink favors stained `6` (matching `witness.txt` and NARA `29669`) over `8`. |
| `g22` | `5347?8` | `534?8` | `51479` | p193 (`22.4`: `57=бо` in `больше`) | **Overstruck `7` supported.** Flat top bar and diagonal down-left stem of `7` with a faint extra down-right strike forming a `V`. Matches NARA `51479` and restores `57=бо` (`больше`). |
| `g26` | `53219?` | `53219` | `53219` | — | **Worn/double-struck `9`.** Matches both `witness.txt` and NARA. |
| `g27` | `50450` | `?0450` | `59450` | p23 (`27.1`: `95="` opening quote) | **Genuine ink reading `5`.** Faint but unmistakable `5` (top bar, open left, curved lower belly matching d4 `5`). Matches NARA `59450` and restores `95="` before `анчар`. |
| `g30` | `eegff` | `?????` (note `ee?II`) | `35766` | masked | **Five letter-shift glyphs `eegff`** (or `eeqff`); final two characters are Hughes `f` rather than `I`. Masked in full in `witness.txt`. |
| `g31` | `079?20` | `07920` | `07920` | — | **Worn/double-struck `9`.** Matches both `witness.txt` and NARA. |
| `g37` | `161302` | `?????` (note `161302`) | `11302` | masked | **Exact match** with `witness.txt` comment (`161302`, 6 digits on tape). |
| `g47` | `03313?` | **`03318`** | **`03313`** | p141 (`47.5`: NARA/blind `32=и` in `италии`, witness `82=ть`) | **Genuine discrepancy — error in `witness.txt`.** At 4× zoom d5 is unmistakably **`3`** with an open left side (identical to d2–d3 `33`; only a tiny ink speck sits near the gap, not a closed loop of `8`). Matches NARA `03313` and restores `32=и` in `италии`. |
| `g51` | `67319?` | `67319` | `67319` | — | **Worn/double-struck `9`.** Matches both `witness.txt` and NARA. |
| `g58` | `34?714` | `39714` | `39714` | p110 (`58.2`: `90=п` in `зпт`, blind `40=ш`) | **Blind slip due to tape crease.** A sharp diagonal paper fold cuts through d2–d3, making the U-cup `9` resemble `4` compared against the intact `4` at d5. Ink supports `witness.txt` and NARA `39714`. |
| `g67` | `1249:56` | `?????` (note `1249?56`) | `22456` | masked | **Exact match** with `witness.txt` comment (`1249?56`); separator is a literal colon `:`. |
| `g80` | `9419?3` | `94193` | `94193` | — | **Worn/double-struck `9`.** Matches both `witness.txt` and NARA. |
| `g82` | `-?-` | `?????` | `01994` | masked | Literally printed `-?-` on the Polish tape. |
| `g85` | `06271:` | `0627?` | `06278` | indicator (`g85`) | **Genuine ink reading `1:`.** Clear serifed `1` followed by a literal colon `:`, diverging from NARA `06278`. Late indicator group; does not enter the payload. |

### Key findings

1. **High overall agreement:** Blind transcription of the CAW-WBH witness agrees with `texts/ARAP177/witness.txt` at **379/382 (99.21%)** of mutually known digits and **198/205** decoded pairs.
2. **One genuine transcription error found in `witness.txt`:** `g47` reads **`03313`** (not `03318`), matching NARA `03313` and restoring `32 = и` in `италии` (pair 141).
3. **Additional ink readings for masked `?` slots:** `g22` d4 (`7` overstruck → `57 = бо` in `больше`), `g27` d1 (`5` faint → `95 = "` opening quote), `g05` d1 (`1`, reception error vs NARA `4`), `g08` d3 (`3`, indicator), and `g85` d5 (`1:`, indicator).
4. **Two blind slips adjudicated in favor of `witness.txt`:** `g58` d2 (`9`, distorted by a diagonal crease in the paper tape) and `g13` d3 (`6`, partly obscured by a brown ink stain).

## Transcription doubts

- **Recurring worn/double-struck `9` glyph (`g26`, `g31`, `g51`, `g80`):** Four occurrences show a `9` with an extra faint vertical left-side impression while normal `9` appears cleanly on the same strips (e.g., `g80` `94193` pos 1 vs pos 4). Likely a typewheel/shift artifact; all four read as `9` in both witnesses.
- **`g13` d1 (`39869` vs `?9669` vs NARA `29669`):** Faint ink favoring `3`, though `witness.txt`'s `?` remains conservative given the stain nearby.
- **`g13` d3 (`6` vs `8`):** Brown ink stain covers the upper-right loop; ink does not conclusively rule out `8` without context, though stained `6` agrees with both `witness.txt` and NARA.
- **`g22` d4 (`7` overstruck):** Faint diagonal stroke beside the stem gives a `V`-like outline; both NARA and `57 = бо` (`больше`) confirm `7`.
- **`g30` (`eegff`):** Non-numeric five-letter Hughes glitch; the `g` could also be read as `q`.
- **Service header/trailer spellings:** `osno do msx` (damaged Hughes `k` vs `x`), `ldz 5/9: "=` (slash vs `7`). Neither affects cipher decoding.
- **Note on `SHA256SUMS.txt`:** `targets/anchar1921/SHA256SUMS.txt` records the digest of `NOTES.md` alongside the edition files. Per verification protocol, `SHA256SUMS.txt` and all existing transcription, key, reading, translation, and replay files are left untouched in this PR; appending the verification note to `NOTES.md` will therefore show a changed digest for `NOTES.md` until a maintainer updates `SHA256SUMS.txt`.
