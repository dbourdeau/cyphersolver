# Notes — Field Marshal Jacob De la Gardie to King Gustav II Adolf, Riga, 29 January 1628 (`R0000625`)

Status: read in part (297 of 323 cipher words strictly whole = 92.0%; 26 non-whole cipher words itemized in `word_ledger.tsv`).

## Overview
Two-page dense Swedish military cipher dispatch (`R0000625`, images `00240R–00241L`, 65 cipher lines, 1,489 active numeric cipher tokens plus clear numerals `1000`, `3`, `8`) from Field Marshal **Jacob De la Gardie** in Riga to **King Gustav II Adolf**, dated 29 January 1628 (`SE/RA/1133/1133.07/~/5`). Distinct from `targets/delagardie1632` (a different 1632 system in `R0000783`).

Approximately two-thirds of the cipher tokens (`978` tokens) carry contemporary Stockholm chancery interlinear Swedish glosses, while **511 tokens (`34.3%`) are completely bare (unglossed)** across both leaves, including the opening lines of `240R`, passages on burgher loans and foreign-regiment desertion, troop sickness, fortress relief, enemy plans at Mühlgraben (*Möllegraven*), and winter firewood shortages in Riga.

## Exact Mathematical Cipher Architecture (139 Entries in `key.tsv`)
1. **Homophonic Letter Grid (`1..116`, 95 codes: 85 directly attested + 10 grid-predicted for rare `q, x, z`, zero contradictions):**
   - Exact 24-letter (`a..z` omitting `j, v`) 4-homophone-per-letter (`z = 3`) 5-column mathematical construction:
     - **Column B (`0 mod 5` top-down):** `a=1` (replacing `0`), `b=5, c=10, d=15, ..., y=110, z=115`.
     - **Column D (`1 mod 5` bottom-up, `116 - 5*idx`):** `a=116, b=111, c=106, ..., w=16, x=11, y=6`.
     - **Column A (`mod 5 in {2,3,4}`, upper block `3..42`):** `a=3, b=4, c=7, d=8, e=9, ..., y=39, z=42`.
     - **Column C (`mod 5 in {2,3,4}`, lower block `52..89`):** `a=52, b=53, c=54, d=57, e=58, ..., y=88, z=89`.
   - Diacritics (`ä, ö, å`) are marked directly above `a`/`o` homophones (`3̈=ä`, `3̊=å`, `1̊=å`, `52̈=ä`, `52̊=å`, `116̈=ä`, `24̈/51̈/65̈/73̈=ö`).
   - All 21 unused integers in `1..116` (`2, 43–44, 47–49, 92–94, 97–99, 102–104, 107–109, 112–114`) are absent from the letter (zero nulls used).
2. **Exact `+646` Dual-Homophone Alphabetical Nomenclator (`349..1520`, 27 attested + 17 dual-predicted + 1 unglossed `1282`):**
   - Every nomenclator entry has two homophones separated by an exact constant offset of **`+646`**, proved by five directly attested pairs: `539/1185 = fienden`, `691/1337 = May/Maium`, `771/1417 = Prössen`, `780/1426 = provianteret`, `788/1434 = Regementer`.
   - Overlined `1000̄` (`240R_L24`), overlined `3̄` (`241L_L25`, *för 3 dagar*), and clear `8` (`241L_L25`, *8 compani*) are plaintext numerals, not cipher tokens.

## Validation & PR #4317 Blind Ink Spot-Check (29 Dec 2026)
- **Dual blind transcription:** Two independent AI vision sessions (`transcription_passA.txt`, 1,493 tokens vs `transcription_passB.txt`, 1,495 tokens) transcribed all 65 lines strictly blind from 3200px crops (`1,477/1,495 = 98.80%` raw agreement).
- **Blind ink-only spot-check of all 24 queried review spots (29 Dec 2026):** A fresh AI vision session with no key or plaintext in view inspected zoomed crops of every discrepancy flagged in PR #4317 reviews:
  - **4 genuine image fixes applied:** `241L_L03` `31` → `81` (*forhindra*, crisp figure-8 `8`); `241L_L24` `26` → `20` (*werwer*) and `16` → `10` (*och*, where straight gloss descenders `f`/`ſ` touched clean ovals without a `6`-hook); `240R_L17` `73` → `33` (*contetterede*, curved `3` not diagonal `7`, still non-whole).
  - **Clear numerals on `241L_L25` settled:** `3̄` carries a deliberate horizontal overline identical to `1000̄` on `240R_L24`, and `8` is crisp `8` (not `2`, correcting the earlier reading *"4 dagar ... 2 kompanier"* to **"3 dagar ... 8 compani"**).
  - **Remaining 26 non-whole cipher words confirmed in the physical ink** (`word_ledger.tsv`): `297 of 323` cipher words decode strictly whole (`92.0%`), placing the target honestly in **`read in part`**. Reading discrepancies noted in review were also aligned to the mechanical decode (`redan` on `240R_L34`, `tillföringen` on `241L_L03–04`, `[?på]` on `240R_L20`, `[?kommen]` on `241L_L11–12`).
- **Deterministic replay & bare-span matched control (`verify_replay.py`):** **1,487/1,489 (99.87%)** total cipher tokens and **510/511 (99.80%)** bare tokens decode deterministically with `0` mismatches, `word_ledger.tsv` verifies `297/323 (91.95%)`, and the bare-span Swedish lexicon control against `lang/lexicons/sv.json.gz` passes (`0/200 >= real`, `z = +17.12`).

## Transcription doubts
All transcriptions, blind passes, and the 29 Dec 2026 blind ink spot-check were performed by AI vision sessions on Riksarkivet IIIF scans (`R0000625_00240–00241`); **no human palaeographer has independently eye-checked the scans**.
- `1282` (`240R_L27`, bare) - read: `1282` (followed by clear `ähr 2`); checked: image, decode, transcription; final `2` heavily retraced; base slot `636` sits between `633 = Junium` and `657 = Krigsfolket` (matching *Kokenhusen*); left unmapped as `[?1282]`.
- `160` (`241L_L05`, glossed *hålla*) - read: `160`; checked: image, decode, transcription; confirmed crisp 3-digit `160` in ink (scribal digit metathesis for `116 = a/å`); left unmapped as `[160]` and counted non-whole.
- `240R_L17` (`33`), `240R_L20` (`[23/33]` in *gat*), `241L_L11` (`[1/6/8]` in *kammen*) - read: `33`, `33`, `1`; checked: blind image, decode; `240R_L20` third token is overwritten `23`/`33` (gloss writes *på*); `241L_L11` second token has a narrow eyelet (`1`/`6`/`8`, none of which maps to `o`); all three words counted non-whole in `word_ledger.tsv`.
- `240R_L36` (`29̈` in *prfwe*) - read: `29` (with umlaut dots `¨` above `29`); checked: blind image, decode; clerk omitted the `ö` code and wrote umlaut dots over `29 = r`; counted non-whole.
- `241L_L25` (`{3}` and `{8}`) - read: clear numerals `3` and `8`; checked: blind image; `3̄` carries the same horizontal clear-numeral overline as `1000̄` (`240R_L24`); `8` sits directly under the continuous strikethrough cancelling gloss *häst* (*folk*), so no separate overline is distinguishable.
- `240R_L14` (`den 1 Aprilis`) and `240R_L29` (`til 1 May`) - read: `<G:1>` (`a`); checked: image, decode; kept as cipher token `1 = a` and counted non-whole (`[?1]`) in `word_ledger.tsv` since they were not checked for clear-numeral overlines.
- 19 ink-verified scribal letter slips/omissions (`weo`, `oolksens`, `endset`, `hondt`, `oest`, `kunnf`, `bekcmma`, `endsetmas`, `krist`, `kunpe`, `berettrt`, `forbtradt`, `fremads`, `setta`, `dagtligen`, `manm`, `sedal`, `frist`, plus `contetterede`) - read: literally as inked in `transcription.txt`; checked: blind image (29 Dec 2026), decode; all 19 verified in physical ink and counted non-whole in `word_ledger.tsv`.
- `428` (`241L_L05`, glossed *Bullerån*) - read: `428`; checked: image, decode, transcription; blind passes read `420`, zoomed crop `z10` and alphabetical slot between `372 = Bausk` and `471 = Curland` confirm `428`.

## Remaining gaps
- `1282` (`240R_L27`, bare fortress name before *ähr 2 provianteret til mit in Maium*) - blocker: needs-physical-access; base slot `636` between `633 = Junium` and `657 = Krigsfolket` (likely *Kokenhusen*); requires the 1628 key sheet or another witness.
- 25 non-whole cipher words in `word_ledger.tsv` (`h[160]lla`, 2 date `1` tokens, and 22 blind-ink-verified scribal slips/omissions by the 1628 clerk) - blocker: illegible; physically written with wrong/omitted cipher digits in the original manuscript ink, so mechanical replay cannot recover them without emendation.

## Escalation
- [x] siblings: scanned the Jacob De la Gardie 1627–1632 correspondence across Riksarkivet `R0000621–625` and `R0000781–783`; confirmed `R0000625_00240–00241` is the sole witness of this 1628 cipher (distinct from `targets/delagardie1632` in `R0000783`).
- [x] clear-pages: read clear Swedish framing and inline cleartext across `00240R–00241L`.
- [x] known-keys: checked `origin/main` `targets/` and `catalogue.json`; zero prior entries for `R0000625` or De la Gardie's 1628 system.
- [x] print: checked published Swedish diplomatic cipher studies; no published table for De la Gardie's 1628 system located.
- [x] key-rebuild: reconstructed all 85 attested letters + 10 grid-predicted letters + 27 attested nomenclator codes + 17 `+646` dual partners (`139` entries in `key.tsv`).
- [x] retry: blind ink-only spot-check of all 24 queried review spots (29 Dec 2026), deterministic replay (`1,487/1,489 = 99.87%` total; `510/511 = 99.80%` bare), reproducible `word_ledger.tsv` (`297/323 = 92.0%`), and bare-span Swedish lexicon matched control (`z = +17.12`, `0/200`).
