# Independent blind verification of `xviarmy1921` (22 Dec 2026)

Independent blind re-transcription, raw-ink visual adjudication, and replay check of four complete Sixteenth Army liaison dispatches (`6196`, `6197`, `6204`, `6198`; 222 groups total) in `targets/xviarmy1921`, contributed by **Jakub Frąckiewicz** (`kubafracek`).

## Archive credit and source PDF

- Archive: **Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (CAW-WBH)**, Warsaw, NDWP Division II, **I.301.8.657** (Part 3).
- PDF copy used (HTTP 200 via Wayback Machine, 131,462,097 bytes, 140 pages):
  - `https://web.archive.org/web/20200703134804id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_657_3.pdf`
- Complete dispatches checked (native embedded JPEG scans extracted from Part 3, cropped line-by-line):
  - **doc 6196** (`236/b`, 1921-01-11): PDF Part 3, p. 131 (`2362×3883`) — 49 groups
  - **doc 6197** (`75/sz`, 1921-01-13): PDF Part 3, p. 130 (`2512×1998`) — 32 groups
  - **doc 6204** (`109/sz Estrin`, 1921-01-19): PDF Part 3, p. 105 (`2368×3930`) — 53 groups
  - **doc 6198** (`243/b`, 1921-01-15): PDF Part 3, pp. 103–104 (`2384×3922` and `2362×3923`) — 88 groups
- Scan PNGs and PDF remain outside git.

## AI disclosure and blind-order caveat

- **AI disclosure:** AI-assisted verification performed with **`Gemini Helium High`** (orchestrated by **`Gemini Neon`**); no human palaeographer checked the scans.
- **Blind protocol and caveat:** `targets/xviarmy1921` was kept out of sparse checkout until after `blind_transcription.txt` was written line-by-line from the raw PDF scan crops with strict Unix LF line endings, protected by `.gitattributes` (`blind_transcription.txt -text`), and frozen with SHA-256. The blind order rests on our own record, since the LF SHA-256 digest is first published together with the result in this PR.
- Frozen file: [`blind_transcription.txt`](blind_transcription.txt) (3,701 bytes, LF line endings)
- Exact LF SHA-256: `aa9050f53b2db1eab43919bd8974c896046e64799e76d58f363b923e7fb25a1b`
- Verifier script (stdlib-only): [`compare_blind_kubafracek.py`](compare_blind_kubafracek.py)
- No existing files under `texts/`, `key.json`, `cipher.py`, `replay.*`, `SHA256SUMS.txt`, or scores were modified.

## Match rates (script-verified)

Run `python targets/xviarmy1921/verification_kubafracek/compare_blind_kubafracek.py` from the repository root (with `PYTHONUTF8=1`). Primary witness is `@train` for `6196`/`6204` and `@reserve` for `6197`/`6198`.

| Doc | Primary witness | Groups | Exact groups (strip `?`) | Exact groups (strict) | Digit match (strip `?`) | Groups marked `?` |
|---|---|---:|---:|---:|---:|---:|
| `6196` | `@train` | 49 | 47/49 (95.92%) | 47/49 (95.92%) | 290/292 (99.32%) | 1 |
| `6197` | `@reserve` | 32 | 30/32 (93.75%) | 21/32 (65.62%) | 191/193 (98.96%) | 11 |
| `6204` | `@train` | 53 | 51/53 (96.23%) | 49/53 (92.45%) | 313/315 (99.37%) | 2 |
| `6198` | `@reserve` | 88 | 88/88 (100.00%) | 87/88 (98.86%) | 527/527 (100.00%) | 1 |
| **Combined** | — | **222** | **216/222 (97.30%)** | **204/222 (91.89%)** | **1321/1327 (99.55%)** | **15** |

Of the 15 groups marked `?`, 12 match the primary witness once `?` is stripped and 3 are among the 6 mismatches (`204 + 12 = 216`, `216 + 6 = 222`).

## Replay decode comparison (`key.json` curated table, primary witness)

- **`6196` (`@train`):** 2 pair diffs, both inside the repeated passage (fields 22–31, which `edition()` skips):
  - slot `072`: blind `45='к'` vs repo `46='д'` (from `#29`; ink supports repo `46`)
  - slot `074`: blind `33='г'` vs repo `53='м'` (from `#30`; ink supports blind `33`)
- **`6197` (`@reserve`):** 2 pair diffs:
  - slot `038`: blind `52='т'` vs repo `53='м'` (from `#16`; matches repo `@second=324252`, giving `помделегата`)
  - slot `052`: blind `65='ю'` vs repo `66='н'` (from `#21`; ink supports repo `66`, giving `назначения`)
- **`6204` (`@train`):** 1 pair diff (**substantive plaintext correction**):
  - slot `054`: blind `59='к'` vs repo `69='в'` (from `#22`; ink supports blind `495967`, turning `!своба=)` into the exact Russian word **`скоба`**, matching `!скоба=(` before `горького`)
- **`6198` (`@reserve`, 220 pairs):** **IDENTICAL** (0 pair diffs).

## Mismatches and visual adjudication (raw 4×–6× scan zooms, no overlay)

Every mismatch against the primary witness was re-examined on raw zoomed crops beside reference digits from the same page:

| Doc | Group # (1-based) | PDF p. | Blind | Repo primary | Alt witness | Adjudication |
|---|---|---:|---|---|---|---|
| `6196` | `#29` | 3.131 | `27545?7` | `@train=275467` | — | **Supports repo (`275467`).** Blind doubt/slip: the left loop of `6` is worn/faint, but its curved upper bowl and rounded lower belly match `6` (and the clear repeat `#39` `275467.` on L6). |
| `6196` | `#30` | 3.131 | `083341` | `@train=085341` | — | **Genuine discrepancy (non-edition).** Raw zoom shows two identical `3`s (`-083341.`), matching `3` in `318245`/`193058` directly below (open left bowls, central cusp), not `5` (flat top bar, straight vertical left drop). Lies inside the skipped repeat run (fields 22–31); no effect on `edition()` or scores. |
| `6197` | `#16` | 3.130 | `32?4252` | `@reserve=334252` | `@second=324252` | **Already resolved in `@second` (`324252`).** Side-by-side pixel-width check against `#15` (`833425`) confirms 6 digits with a Hughes double-strike on position 2 (the blind transcription mistakenly placed `?` as a separate width position). Gives `помделегата`; already documented in `NOTES.md`. |
| `6197` | `#21` | 3.130 | `53265?9` | `@reserve=532669` | `@second=532669` | **Supports repo (`532669`).** The 5th digit has a faint upper-right stroke from light ribbon ink, making it visually close to `5` without context, but the curved bowl favors `6`, and `66='н'` yields `назначения` (vs `назюааения`). |
| `6204` | `#20` | 3.105 | `545987` | `@train=345987` | — | **Genuine discrepancy (null digit).** First digit is unmistakably `5` (flat horizontal top bar, vertical left stroke, open left-middle), identical to `5` in `505367` and `429357` on the same page, not `3`. Because position 1 is discarded, there is no decode or reading change. |
| `6204` | `#22` | 3.105 | `495967` | `@train=496967` | — | **Genuine discrepancy (payload digit — affects reading).** Third digit is unmistakably `5`, directly contrasting with the crisp `6` at position 5 of the same group (`495967`). A pencil circle around `49` touches the top-left corner of `5`, which likely caused `6` to be misread. Changing `496967` → `495967` changes slot 54 from `69='в'` to `59='к'`, turning `!своба=)` in `texts/6204/division.txt` into exact **`скоба`** ("parenthesis"), matching `!скоба=(` before `горького`. |

### Additional cross-checks on previously flagged items

- **`6197` `#08` (PDF 3.130):** Blind `0212?163`, `@reserve=0212163`, `@second=0218163` — genuine overstrike (`2` and `8`/`3`) in position 4 of a 7-digit field; masked by `cipher.py` either way.
- **`6198` `#27` (PDF 3.103):** Blind `684291` matches `@reserve=684291` (`@second=584291`). Raw zoom confirms `6` unambiguously (closed lower loop, curved left back); discarded first digit either way.
- **`6198` `#05` (PDF 3.103):** Blind `86679` matches the corrected `86679` noted in `NOTES.md` (previous PR review of #2286). Side-by-side 6× zoom against `993822` confirms closed left bowls matching `8`.

## Transcription doubts

- **`6196` `#29` (`27545?7`, PDF 3.131 L5):** Faint left loop of `6`; resolved to `275467` on zoom and by repeat `#39`.
- **`6197` overstrikes and light impressions (PDF 3.130):** `#02` (`363161`), `#07` (`062946`), `#08` (`0212163`/`0218163`), `#16` (`324252`/`334252`), `#21` (`532669`), `#22` (`237398`), `#23` (`115245`), `#25` (`345676`), `#27` (`061942`), `#31` (`847744`), `#32` (`071561`). Nine of the eleven (`#02`, `#07`, `#08`, `#22`, `#23`, `#25`, `#27`, `#31`, `#32`) match `@reserve` after stripping `?`; the Hughes double-strikes make several secondary impressions visible under the primary digit.
- **`6204` light `1` impressions (PDF 3.105):** `#39` (`210525`, very faint `1` confirmed at 4×) and `#45` (`397147`, lightly broken `1` confirmed at 4×). Both match `@train`.
- **`6198` broken `0` (PDF 3.104):** `#69` (`492062`, faint/broken top and bottom bars of `0`). Matches `@reserve` and `@second`.
- **`6198` blank gap (PDF 3.103 L2):** Between `037088` and `181729` there are two tiny stray ink marks; not a digit.
- **`6196` `#30` (`083341` vs `085341`), `6204` `#20` (`545987` vs `345987`), `6204` `#22` (`495967` vs `496967`):** (Maintainers' note, 22 December 2026: all three confirmed on the scan by an AI review and corrected in `texts/`; the script now prints 219/222 groups, 207/222 strict and 1324/1327 digits.) Left unmodified in `texts/` by this pull request, per the blind verification protocol; flagged here for maintainers to review and patch in a follow-up commit (regenerating `SHA256SUMS.txt` and `texts/6204/division.txt` / `decode.tsv` / `words.tsv` if adopted). Note that `6204` is classified `decoded, not read`, so adopting `495967` corrects `!своба=)` → `!скоба=)` without changing the ten-message headline fraction `235/352`.
