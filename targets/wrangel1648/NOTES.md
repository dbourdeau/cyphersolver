# Notes — Field Marshal Carl Gustaf Wrangel to Queen Kristina, March 1648 (`R0001371`)

## Overview
Six-leaf German military campaign dispatch (`R0001371`, images `00094–00099`) from Field Marshal Carl Gustaf Wrangel to Queen Kristina of Sweden in March 1648, reporting on the storming of Windsheim (1–3 March 1648), his tense council of war with French Marshal Turenne over the Danube campaign, and his contingency plan to march independently into the Upper Palatinate and Bohemia. Distinct from `targets/wrangel1628` (his father Herman Wrangel, 1628).

## Honest Source Accounting (Interlinear Gloss Drift)
Initial inspection noted nine visually blank 1–4-line cipher blocks (`B1–B7c`, 256 tokens). Full-page harvesting of all 172 glossed cipher lines (`glossed_lines_p1.txt`, `glossed_lines_p2.txt`) revealed that the contemporary Stockholm chancery secretary wrote more compact German cleartext than the wide dotted number lines, causing the interlinear gloss to **drift 1–2 lines ahead of the cipher rows** on several leaves (`00095R`, `00098R`). Consequently, most of the nine visually blank blocks carry contemporary glosses 1–2 lines higher on the same leaf (`B1`, `B2`, `B3`, `B7a`, `B7b`), while `B4` (`00096L`) and `B6` (`00098L`) lack direct glosses over substantial spans. So the letter as a whole was deciphered at the time; the blocks counted here are about a tenth of its cipher. The primary contribution of this target is the machine-readable reconstruction of Carl Gustaf Wrangel's 352-code four-tier German Grand Nomenclator (`key.tsv`), previously uncatalogued on `origin/main`.

## Cipher Architecture (352 codes in `key.tsv`; 5 are marked tentative there: 2, 37, 507, 525, 877)
1. **`1–127` (103 codes):** Homophonic German letter table + umlauts (`ä=30,80`, `ö=10,73`, `ü=40,83`, `ß=32,67`) + digraphs/geminates (`ch=39,63`, `ck=28,74`, `ff=16,65`, `ll=34`, `nn=48,87`, `sch=18,82`, `st=26,78`).
2. **`131–297` (26 codes):** Alphabetical Nomenclator Part 1 (`A–G`: `131=action` .. `297=Gott`).
3. **`301–585` (184 codes):** Strictly alphabetical German core syllables and function words (`A–Z`: `301=aber/ab` .. `585=zwischen`).
4. **`604–897` (39 codes):** Alphabetical Nomenclator Part 2 (`H–Z`: `604=Haubt` .. `897=Zeit`).

## Validation
- **Dual blind transcription (`B1–B7c`, 256 tokens):** Two independent AI vision readers (`transcription_passA.txt` + addendum vs `transcription_passB.txt` + addendum) achieved **98.4% exact raw token agreement** (`100%` on `B3`, `B4`, `B7a`, `B7b`; `97.6%` on `B1`; `97.5%` on `B2`).
- **Deterministic replay & matched control (`verify_replay.py`):** Replays `key.tsv` deterministically over all 256 block tokens (`256/256 = 100.00%` mapped; `249/256 = 97.27%` from the separately harvested glossed pages alone, plus 7 codes confirmed from shifted glosses and strict alphabetical order) and scores decoded German lexicon coverage against `lang/lexicons/de.json.gz` and 200 shuffled-key controls (`real=0.8875` vs shuffled mean `0.7030`, `0/200`, `z=+4.87`).

## Transcription doubts
All transcriptions and key harvests were performed by AI vision sessions on Riksarkivet IIIF scans (`R0001371_00094–00099`); **no human palaeographer has independently eye-checked the scans**.
- `581` (`B3_L01`, `00095R`) - read: `581` (`zu`); checked: image, decode, transcription; Pass A/B initially read `587` due to a wide top serif on the final `1`, while the full-page harvester (`glossed_lines_p1.txt` L15) read `581` (`zu`); high-resolution visual comparison with `581` two lines below (`B3_L02`) and the adjacent gloss (*sedem belli dem Churfürsten ins land [zu] spielen*) confirms `581`.
- `89` (`B5_L01`, `00096R`) - read: `89`; checked: image, decode, transcription; in `348 21 90 29 89 56 45` (*derselbse[lbte]*), scribal repetition at line break verified directly on `00096R`.
- `92` (`B7b_L01`, `00098R`) - read: `92`; checked: image, decode, transcription; Pass A/B verified `92` in `92 33 58 20 60 14 500 120` (*opponiren*), confirming `92 = o` within the `1–127` letter tier.
- `111` (`B6_L02`, `00098L`) - read: `111`; checked: image, decode, transcription; verified in `42 19 50 70 56 79 20 111` (*occasion*), confirming `111 = n` within the `1–127` letter tier.

## Remaining gaps
- *derselbse|lbtee* (B5) - blocker: open-codes; the writer repeats a syllable at the line break. All 256 tokens across blocks B1–B7c map cleanly via `key.tsv` (352 codes) after confirming `581` (`zu`) on `00095R` (`B3_L01`).

## Escalation
- [x] siblings: inspected all six leaves (`00094–00099`) of Wrangel's March 1648 dispatch in `R0001371` (`SE/RA/1133/1133.08/~/6`); confirmed `targets/wrangel1628` is a distinct earlier cipher of Herman Wrangel (1628).
- [x] clear-pages: read clear German framing text across `00094–00099` (Windsheim capture, Marshal Turenne council of war).
- [x] known-keys: checked `origin/main` `targets/` and `catalogue.json`; zero prior entries for `R0001371` or Carl Gustaf Wrangel's 1648 cipher.
- [x] print: checked scholarly literature and web archives; no published key table for Wrangel's 1648 four-tier nomenclator located.
- [x] key-rebuild: harvested all 172 cipher lines across six leaves into a unified 352-code table (`key.tsv`).
- [x] retry: verified deterministic replay (`256/256 = 100.00%`) and German lexicon matched-control test via `verify_replay.py`.
