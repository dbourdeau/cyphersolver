# Notes — Field Marshal Jacob De la Gardie to King Gustav II Adolf, Riga, 29 January 1628 (`R0000625`)

## Overview
Two-page dense Swedish military cipher dispatch (`R0000625`, images `00240R–00241L`, 65 cipher lines, 1,491 active numeric tokens) from Field Marshal **Jacob De la Gardie** in Riga to **King Gustav II Adolf**, dated 29 January 1628 (`SE/RA/1133/1133.07/~/5`). Distinct from `targets/delagardie1632` (a different 1632 system in `R0000783`).

Approximately two-thirds of the tokens (`980` tokens) carry contemporary Stockholm chancery interlinear Swedish glosses, while **511 tokens (`34.3%`) are completely bare (unglossed)** across both leaves, including the opening lines of `240R`, passages on burgher loans and foreign-regiment desertion, troop sickness, fortress relief, enemy plans at Mühlgraben (*Möllegraven*), and winter firewood shortages in Riga.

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
   - Underlined `1000` on `240R_L24` (`öfwer 1000 af rytter och knectar siuka`) is a plaintext numeral, not a nomenclator code.

## Validation
- **Dual blind transcription (`1,491` tokens):** Two independent AI vision sessions (`transcription_passA.txt`, 1,493 tokens vs `transcription_passB.txt`, 1,495 tokens) transcribed all 65 lines strictly blind from 3200px crops, achieving **1,477 / 1,495 = 98.80% exact raw aligned agreement** (only 16 diff spans across 65 lines, all resolved on zoomed verification crops).
- **Deterministic replay (`verify_replay.py`):** **1,489 / 1,491 (99.87%)** total tokens and **510 / 511 (99.80%)** completely bare tokens decode deterministically via `key.tsv`.
- **Bare-span matched control (`lang/lexicons/sv.json.gz`):** Verified strictly on the 83 bare (unglossed) letter-spelled words (`477` letter tokens) against 200 shuffled-key controls (`real=0.3012` vs shuffled mean `0.0169`, `sd=0.0166`, `max=0.0964`, `0/200 >= real`, **`z=+17.12`**) via `verify_replay.py`.

## Transcription doubts
All transcriptions and key harvests were performed by AI vision sessions on Riksarkivet IIIF scans (`R0000625_00240–00241`); **no human palaeographer has independently eye-checked the scans**.
- `1282` (`240R_L27`, bare) - read: `1282`; checked: image, decode, transcription; both blind passes read `1282` (heavily inked final `2`, alt `1287`); occurs once unglossed before `ähr provianteret til mit in Maium`; by the exact `-646` dual law its base slot is `636`, placing it alphabetically between `633 = Junium` and `657 = Krigsfolket` (matching the Livonian fortress *Kokenhusen*); left unmapped in `key.tsv` and `[?1282]` in `reading.md`.
- `160` (`241L_L05`, glossed *hålla*) - read: `160`; checked: image, decode, transcription; both blind passes and zoomed crop `z10` confirm `160` is physically written in ink (obvious scribal digit metathesis for `116 = a/å`); left honestly unmapped as `[160]` in `decryption.txt`.
- `428` (`241L_L05`, glossed *Bullerån*) - read: `428`; checked: image, decode, transcription; blind passes read `420`, while zoomed crop `z10` and the alphabetical slot between `372 = Bausk` and `471 = Curland` confirm `428`.
- `241L_L15` (line end after `71 56`) - read: omitted spurious `47`; checked: image, decode, transcription; zoomed crop `z11` shows the gloss descender of *knap* touching the right margin after `71 56` (`k n`), with line `241L_L16` beginning `52 46` (`a p`), cleanly spelling *knap*.
- `90` (`240R_L04`, bare), `65` (`240R_L38`), `40` (`241L_L03`), `78` (`241L_L09`), `45` (`241L_L25`) - read: Pass B values; checked: image, decode, transcription; resolved Pass A ink/gloss-overlap slips (`99`, `64`, `46`, `73`, `49`) directly against Pass B and the 5-column grid.

## Remaining gaps
- `1282` (`240R_L27`, bare fortress name before *ähr provianteret til mit in Maium*) - blocker: needs-physical-access; occurs once unglossed in `R0000625_00240–00241` (base slot `1282 - 646 = 636`, directly between `633 = Junium` and `657 = Krigsfolket`, strongly suggesting *Kokenhusen*); confirming the exact nomenclator entry requires the original 1628 key sheet or another letter in the same cipher.

## Escalation
- [x] siblings: scanned the entire Jacob De la Gardie 1627–1632 correspondence across Riksarkivet `R0000621–625` and `R0000781–783`; confirmed `R0000625_00240–00241` is the sole witness of this 1628 cipher (distinct from `targets/delagardie1632` in `R0000783`).
- [x] clear-pages: read clear Swedish framing and inline cleartext across `00240R–00241L` (`Staden är wäl provianteret...`, `datum ut in litteris`, `Eders Kongl Maij:tt:`).
- [x] known-keys: checked `origin/main` `targets/` and `catalogue.json`; zero prior entries for `R0000625` or De la Gardie's 1628 five-column / `+646` system.
- [x] print: checked published Swedish diplomatic cipher studies; no published table for De la Gardie's 1628 system located.
- [x] key-rebuild: reconstructed all 85 attested letters + 10 grid-predicted letters + 27 attested nomenclator codes + 17 `+646` dual partners (`139` entries in `key.tsv`).
- [x] retry: verified deterministic replay (`1,489/1,491 = 99.87%` total; `510/511 = 99.80%` bare) and bare-span Swedish lexicon matched control via `verify_replay.py`.
