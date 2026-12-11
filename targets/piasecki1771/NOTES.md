# piasecki1771 — Antoni Piasecki to Teodor Wessel (`#4980` & `#4938`, 1771)

## Cipher System & Key Recovery
- **Mechanism:** Strict physical 20×20 **4-pass (`4 × 100 = 400` cells)** `R180`-seeded Polish syllable Cardan grille transposition (`key.tsv`, `v17_retained_P4`, chronological reading order `Pass 3 -> 0 -> 2 -> 1`, `0` adjacent same-pass violations, global pass counts `[100, 100, 99, 101]`, hand-drawn brown-ink registration corners `┌`, `┐` on every cipher page).
- **Pre-Registered Cross-Document Holdout (`#4980 -> #4938`, frozen `v1` `P = 3` proof kept untouched):**
  - Layer-1 DigiCert RFC 3161 pre-holdout freeze (`PRE_HOLDOUT_SHA256SUMS.txt.tsr`) was created and verified (`openssl ts -verify` -> `Verification: OK`) before `#4938` was downloaded.
  - Layer-2 `MANIFEST_v1.sha256` + `MANIFEST_v1.sha256.tsr` was frozen and measured via `verification/measure_grille_holdout.py` (`9,999` controls): **`o5 = -3.0316`** vs `best_ctrl = -3.1073` (`mean = -3.2476`, **`z = +5.76`**, **`p = 0.00010`**, `0/9,999` controls beat it; `lex_early = 0.3911`), and `tools/holdout/check.py` returned `result: valid`. All frozen `v1` files in `verification/` remain byte-for-byte untouched.
  - **Independent physical proof:** Both `#4980 p3 R09` (`[c01, c03, c08, c10, c12, c15]`) and `#4938 p2 R09` (`[c01, c03, c08, c10, c12]`) terminate mid-page on Row 9 in the exact same 5 physical cut-out holes of the 4th (final) pass (`Pass 1`).
- **Stage 21 Calibrated `4980_p2` Audit & 6 Continuous Chronological Full-Page Spans (`v18` Edition):**
  - Calibrated `4980_p2` (`y0 = 545, y1 = 2505`), confirmed 7 ink restorations (`służ, ciem, cha, ła,, kło,, Mąż, ła` -> `transcription_v16.txt`), and upgraded `reading.md`, `replay.py`, and `verify_4980.py` to **6 continuous chronological full-page `⟦...⟧` spans** (`Pass 3 -> 0 -> 2 -> 1`), eliminating pass-boundary word chopping (`m6_spaced = -2.5966`, `word_bigram = -10.1965`, `read_share = 0.7128`: `#4980 = 0.6872`, `#4938 = 0.7775`).
- **AP Łódź Archival Sweep:** Neither `39/592/0/1.4/163` (`#4980`) nor `39/592/0/1.4/154` (`#4938`) contains a surviving physical grille or contemporary clerk decipherment.

## Transcription doubts
- 18th-century Polish cursive lookalikes (`dz` ligatures, `Sa-pie-cha`, `Mar-sza-łek`, `Pro-iekt`, `chał`, `czy`, `inf-orm-owa`, `Fran-cuz-skie`, `znay-du-ie`, `ra-chu-ią`, `Wo-ie-wo-dy.`, `o Dre-znie,`, `przy-szłą`, `exp-edy-cye`, `Re-gi-men-tu`, `Wie-lun-skie-go.`, `de-kla-ro-wała.`, `Czer-wo-nych`, `4980_p4_R13 c15 łek`, `4980_p4_R20 c09 wi`, `4980_p4_R20 c18 skar`, `4938_p1_R01 c04 Liście`, `4938_p1_R11 c16 ia`, `4980_p1_R17 c16 cye`, `4938_p1_R06 c06 szłey`, `4938_p1_R07 c07 ry?`, `4938_p1_R12 c12 Ukła`, `4938_p1_R10 c04,c09 prę/dzey`, `4980_p4_R05 c05 Tur`, `4980_p4_R06 c15 Kup`, `4980_p4_R07 c10 kać`, `4980_p4_R12 c11 Ser`, `4980_p4_R12 c15 oko`, `4980_p4_R02 c12 Equi`, `4980_p4_R11 c20 wiele`, `4980_p2_R14 c19 bez`, `4980_p2_R15 c19 lit`, `4980_p3_R04 c20 skiey`, `4938_p1_R11 c03 mogł`, `4938_p2_R06 c07 służ`, `4938_p1_R03 c15 ciem`, `4980_p2_R03 c09,c13 cha/ła,`, `4980_p2_R02 c14 kło,`, `4980_p2_R08 c09 Mąż`, `4980_p3_R03 c08 ła`) across `#4980` and `#4938` - read: verified on calibrated 12×/120× audit crops and recorded in `transcription_v16.txt` - checked: image, decode, transcription
- 5 column-shifted/glued rows (`4980_p1_R01`, `4980_p2_R13`, `4980_p2_R18`, `4980_p2_R19`, `4980_p4_R14`) and 7 vertically staggered `(c <-> c+1)` pass pairs (`4938_p1 R13/R16`, `4938_p2 R04/R08`, `4980_p2 R04`, `4980_p3 R04`) - read: aligned to true 20-column grid coordinates on 2D scan crops - checked: image, decode, transcription

## Remaining gaps
- Remaining ambiguous middle-row grille cells and cursive syllable typos marked `[?word]` in `reading.md` (`#4980`: 330/1055 words; `#4938`: 93/418 words under purged clean lexicon) - blocker: workable; additional Piasecki grille letters in *Teki Wessla* or native Polish paleographic review can disambiguate remaining pass swaps.

## Escalation
- [x] siblings: checked AP Łódź *Teki Wessla* units `6537312` (`#4980`) and `6537302` (`#4938`) and paired both Piasecki letters under the same 20×20 Cardan grille (`p = 0.00010`, `z = +5.76`, plus identical physical Row-9 holes).
- [x] clear-pages: checked all adjacent clear pages and headers/closings (`#4980 p3` closing and address `scan_07_p6_addr.jpg`, `#4938 p1` header and `p2` closing); none is a decipherment of the cipher text.
- [x] known-keys: checked neighboring *Teki Wessla* keys (`wessel1771` pigpen `#4981`, `lasocki1771` numerical `#4690–4691`); `#4980`/`#4938` is a distinct 20×20 4-pass syllable Cardan grille transposition.
- [x] print: checked Cyphersolver catalogue and *Teki Wessla* metadata; no printed decipherment of `#4980` or `#4938` exists.
- [x] key-rebuild: deep focus-row & global multi-operator polish with strict non-regression (`m6_spaced = -2.5966`, `word_bigram = -10.1965`).
- [x] retry: upgraded `reading.md`, `replay.py`, and `verify_4980.py` to 6 continuous chronological full-page `⟦...⟧` spans (`#4980`: `0.6872`, `#4938`: `0.7775`, combined: `0.7128`).
- [x] human: prepared `reports/human_check_sheet/human_check_v18.md` (outside `bundle/`) with 6 continuous chronological full-page Polish texts for native Polish paleographic review (`outcome.human_check`).
