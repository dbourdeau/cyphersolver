# "Luppius tuus" (Florentine chancery) -> Niccolo Machiavelli at the French court, letter wholly in cipher, [14 August] 1510 (catalogue 1549)

Status: in progress (strict blind full-letter transcription frozen and deterministically decoded with BNCF `VI/82 c. 2r / c. 3v`, SHA-256 `014f9a5ccca8d0533478e50e999568f8a3548823f348e61d5cd0f09273f219cb`; awaiting maintainer `reading_review` and higher-resolution image check before promoting beyond `not read` / `decoded, not read`)

## What the document is
BNCF, Carte Machiavelli I/3, 2 ff. ("La lettera e interamente in cifra"): a letter to Machiavelli, then on his
third mission to France, from a Florentine chancery correspondent who signs "Luppius tuus". The date line in clear
gives the day and the year only (`valete Ex florentie die xiiij 1510`). [*Lettere*, II, p. 815, on the mission](https://machiavelli.sputnikdns.it/wp-content/uploads/2024/10/Lettere_Tomo-2.pdf#page=255)

**Corrected line count (21 Dec 2026):** The actual manuscript contains **32 cipher lines on c. 1r** (`1r.01`–`1r.32`) and **8 cipher lines on c. 1v** (`1v.01`–`1v.08`), followed by the clear date line (`1v.date`) and an **8-sign cipher signature** (`1v.sig`) — not "about 26 and 6 lines of cipher" as estimated during the initial 2 Nov 2026 vetting.

**BNCF credit line:** *Su concessione del Ministero della Cultura / Biblioteca Nazionale Centrale di Firenze — vietata l'ulteriore riproduzione a scopo di lucro.* No BNCF images are committed to this repository.

## What is known (20 Nov 2026)
- **Printed deciphered.** Denis Fachard, ed., *Legazioni. Commissarie. Scritti di governo*, VI (Rome, 2011),
  document 269, pp. 490-492, prints the Italian and cites I/3, c. 1r and its attached copy. The note on p. 571 explains
  the asterisks around passages the editors deciphered. The edition supplies the month: "[14 agosto 1510]" (p. 492
  n. 28), so **the month is editorial**: the manuscript has day 14 and the year. Tommasini (1911) had guessed July.
  Paragraph 19 keeps two possible readings in the edition's note.
- **Sender.** Tommasini called the writer a chancery clerk. In the 2011 commentary, Emanuele Cutinelli-Rèndina
  linked the signature to the writer of 17 August, who signed “Vester amicus”, and asked whether he also wrote
  the letter of 29 August signed “Compater vester”. He gave no name. [Doc. 269, pp. 492–493, n. 29](https://portalemachiavelli.it/wp-content/uploads/2024/10/Legazioni-Scritti-di-governo_Tomo-6.pdf#page=501)
- **Published attribution.** Marcello Simonetta identifies the hand of the 17 August letter (no. 203) as that of
  **ser Giovanni di Salvatore da Poppi** by comparison with his signed letter no. 178. In no. 203 Giovanni says he
  wrote three days earlier. His report about the pope's claim to have an agreement at his disposal echoes I/3.
  Simonetta therefore identifies I/3 as the likely earlier letter and suggests that its “Luppius” was a cipher error
  for “Puppius”. Plates 6–8 show the comparison manuscripts for nos. 178, 203 and 208. [Simonetta in Bausi, ed., *Lettere* (2022), II, pp. 834–836, no. 203, nn. 1, 5](https://machiavelli.sputnikdns.it/wp-content/uploads/2024/10/Lettere_Tomo-2.pdf#page=274) · [Plates identified in III, p. 2010](https://machiavelli.sputnikdns.it/wp-content/uploads/2024/10/Lettere_Tomo-3.pdf#page=718) · [Editorial credits, I, p. cxxix](https://machiavelli.sputnikdns.it/wp-content/uploads/2024/10/Lettere_Tomo-1.pdf#page=131)
- **Where to read I/3.** Its writer says the Dieci lacked time to write before the courier left. Simonetta calls
  it an official letter and refers readers to Fachard's 2011 text. The 2022 index lists no separate letter for
  14 August. [Fachard, p. 490, §4 and n. 3](https://portalemachiavelli.it/wp-content/uploads/2024/10/Legazioni-Scritti-di-governo_Tomo-6.pdf#page=499) · [*Lettere*, II, p. 848](https://machiavelli.sputnikdns.it/wp-content/uploads/2024/10/Lettere_Tomo-2.pdf#page=288) · [III, p. 2001](https://machiavelli.sputnikdns.it/wp-content/uploads/2024/10/Lettere_Tomo-3.pdf#page=709)
- **Earlier notes.** Tommasini, *La vita e gli scritti di Niccolo Machiavelli*, II (1911), Appendice, pp. 1352-1353:
  "tutta in cifra, senza decifrato", with quoted passages (Andrew Aymeloglu found and posted these, issue #590, 14 Nov
  2026). The Fachard edition was identified by Andrew Beling (PR #804, 19 Nov 2026); his own account says AI agents did
  the work and no person has checked it. On 20 November, AI agents compared the two printed editions for Andrew Beling.
- **Partial check on the images (16 Dec 2026, issue #2520, Jakub Frąckiewicz with OpenAI Codex; AI-assisted, done with
  the print known, not blind, no person has checked it).** 131 groups (the last two cipher lines of 1r, the opening of 1v,
  the signature): the eight signature signs give *Luppius tuus*, with the L-sign distinct from the P-sign. Fachard's
  par. 19 alternatives (*poterlo* / *poter più*) are not separated by the ink (two image methods disagree). The raw 1v
  ending reads *-bbono*, the print *-bbeno* (provisional). No key value changed. [Report](https://github.com/KubaFracek/historical-cipher-decipherment-lab/blob/79231a43942d2bfdbc1b8f7813860d3d3073821c/docs/machiavelli_i3.md)

## Blind Full-Letter Transcription and Decode (21 Dec 2026, PR #2 following issue #2520)
- **Anti-contamination protocol:** Neither `fachard.pdf`, `i3.txt`, nor `machiavelli_i3.md` was opened or read during transcription. Transcription used only the BNCF Internet Culturale scans (`4400.jpg` 937×1232 px for c. 1r, `4401.jpg` 895×1221 px for c. 1v) sliced into 2×–4× grayscale line strips, and the archival key sheets `BNCF VI/82 c. 2r` (`8592`), `c. 3r` (`8594`), and `c. 3v` (`8595`) plus `targets/machiavelli1510v134/key/KEY.tsv` for canonical sign naming.
- **Honest disclosure of `#2520` overlap:** The 131 groups previously checked with the print known in `#2520` (`1r.31`–`1r.32`, `1v.01`, and the 8-sign signature; `147` tokens under the segmentation in `transcription_blind.txt`) are flagged in `transcription_blind.txt`, `reading.md`, and `translation_en.md`. All remaining lines (`1r.01`–`1r.30` and `1v.02`–`1v.08`, **`1,622` cipher tokens**) were freshly blind-transcribed without consulting Fachard.
- **Frozen transcription hash (computed before any decode, never edited after):**
  - File: `transcription_blind.txt` (`transcription_blind.sha256`)
  - SHA-256: `014f9a5ccca8d0533478e50e999568f8a3548823f348e61d5cd0f09273f219cb`
  - Count: **1,769 cipher tokens** (body `1,761` + signature `8`), plus clear opening `Car.me` (`1r.01`) and clear date line `valete Ex florentie die xiiij 1510` (`1v.date`).
- **Deterministic decode (`key.tsv` + `decode.py` → `decryption_blind.txt`):**
  - Mapped: **1,757 / 1,769** (`99.3%`), including `14` nulls and `36` occurrences of dictions added from `VI/82 c. 2r / c. 3v` beyond abbreviated `KEY.tsv` (`VI/82-extra`).
  - Ambiguous `{a/b}` tokens: **3**; unmapped rare/damaged tokens: **9**.
  - Signature (`1v.sig`, 8 signs): decodes mechanically to **`luppius tuus`** (using `phi` = `pi` from `VI/82 c. 3v` row P).
- **Independent fresh-vs-prior coherence check (no back-editing):**
  - Primary-only `key.tsv` (generic Italian DP word coverage): **fresh blind lines `60.7%`** (1,657/2,729 chars) vs **prior `#2520` lines `55.6%`** (140/252 chars); total `60.3%`. Fresh > prior confirms zero overfitting.
  - Allowing `KEY.tsv`-documented 2-way homophone pairs: fresh `75.4%`, prior `72.2%`, total `75.1%`.
  - Official repo scorer (`docs/_check_reading.py --file decryption_blind.txt`): auto-detected `it`, coverage `0.726`, shape `unspaced`, **`84/95` clean sentences (`0.884`)**, hole rate `0.065`. *(Note: Viterbi segmentation on unspaced text is generous on short fragments; see `reading.md` for a conservative phrase-by-phrase reading.)*

## Transcription doubts
All doubtful glyphs remain untouched in `transcription_blind.txt` (SHA-256 `014f9a5ccca8d0533478e50e999568f8a3548823f348e61d5cd0f09273f219cb`):
- **Explicitly marked ambiguous `{a/b}` tokens (3):**
  - `1r.10` token 1 (`{q/g}`): inked-over/blotted initial glyph on `4400.jpg`; unverified on higher-res scan.
  - `1r.30` token 1 (`{w/ma}`): curved stroke over stem resembling both `w` (`da`/`a`) and `ma`; left open.
  - `1r.30` token 10 (`{bb/te}`): scribal overwrite visible on `1r_30_L.png`; left open.
- **Unmapped rare/damaged tokens (9):**
  - `1r.01`: `4/` (1 occurrence) — unclear digit/slash sign.
  - `1r.03`: `8_b` (1 occurrence) — `8` with stroke/hook; possibly `ogni` (`8-`) or `bene` variant.
  - `1r.04`: `+` (1 occurrence), `o_z` (1 occurrence) — minor/overwritten strokes.
  - `1r.07`: `q_o3` (1 occurrence) — compound loop/dot sign.
  - `1r.15`: `r_om` (1 occurrence) — `r`/omega ligature candidate.
  - `1r.29`: `2/` (3 occurrences) — slanted `2` with stroke; possibly `20` (`co`) or `parere` (`2p0`).
- **Systematic `VI/82` shape ambiguities noted after decoding (NOT modified in `transcription_blind.txt`):**
  - `‡` (`scripto` on `VI/82 c. 3v` row S, 16 occurrences): decoded mechanically as `scripto`, but frequently sits where Italian reads `po` (`1r.14` *ui pare [po]ssia*, `1v.02` *della morte [po]i*, `1v.06` *a sua [po]sta*). Visual distinction between `ŧ` (`po`, `c. 2r` row p) and `‡` (`scripto`, `c. 3v` row S) is blurred at ~937 px.
  - `¢` (`effetto` on `VI/82 c. 3v` row c `effto`, 10 occurrences): appears in diplomatic *effetto* / *in effetto* contexts (`1r.13`, `1r.18`, `1r.20`, `1r.22`, `1r.29`, `1v.03`).
  - Standard `VI/82` 2-way shape collisions already listed in `KEY.tsv`: `r` (`a|g`), `C_dot` (`s|to`), `bb` (`su|ta`), `theta` (`ri|la`), `phi` (`pi|ne`), `r0` (`gi|ua`), `na` (`i|na`), `8` (`r|bene`), `sa` (`sa|ce`), `w` (`a|da`), `f` (`pa|ga`).
  - `#` (`d_pp`) vs `⫽` (`con`): slanted double-stem glyphs can merge visually at 937 px.
  - `1r.01` first line: descenders and margin edge reduce reliability compared to `1r.09`–`1r.30` and `1v.02`–`1v.08`.
  - `1v.date`: clear numeral reads `xiiij` (4 minims, matching editorial 14 Aug 1510); month omitted in manuscript.

## Remaining gaps
- **Full clean sentence-level reading of the blind first-pass transcription (`reading.md`):** blocker `illegible` (at ~937 px JPEG resolution, single-sign visual slips such as `‡`/`ŧ`, `#`/`⫽`, `c`/`e`, and `VI/82` 2-way homophone collisions leave stretches marked `[...]` in the conservative reading even though `99.3%` of signs map in `key.tsv`).
- **Independent human verification and `reading_review`:** blocker `not-attempted` (no human maintainer has yet reviewed `transcription_blind.txt` or `decryption_blind.txt` against the images; `reading_review` is deliberately omitted from `profile.json`).
- **Comparison against higher-resolution BNCF scans and the attached copy cited by Fachard:** blocker `needs-physical-access` (only ~900 px Internet Culturale JPEGs were used).
- **Attribution of I/3:** blocker none (a published conjecture, not a gap in the reading): Giovanni da Poppi remains the published candidate for the writer, and the proposed error in the signature (`Luppius` for `Puppius`) remains conjectural.

## Escalation
- [x] Archival key sheets checked (`BNCF VI/82 c. 2r`, `c. 3r`, `c. 3v`) and aligned with `targets/machiavelli1510v134/key/KEY.tsv`.
- [x] Full blind transcription of all 40 cipher lines (`1r.01`–`1r.32`, `1v.01`–`1v.08`), clear date, and 8-sign signature frozen with SHA-256 hash prior to decoding.
- [x] Deterministic sign-by-sign decoder (`decode.py`) executed without back-editing `transcription_blind.txt`.
- [x] Fresh-vs-prior readability check and official repo validators (`_check_profile.py`, `_check_reading.py`, `_validate.py`, `_reading_verdict.py`) run.
- [ ] Higher-resolution BNCF imaging to disambiguate `‡`/`ŧ`, `#`/`⫽`, the 3 `{a/b}` signs, and the 9 unmapped rare glyphs: **not available online** (only ~900 px Internet Culturale scans accessible).
- [ ] Independent human `reading_review` against scans and (separately, after freeze) comparison against Fachard's printed edition: **left to maintainer review** to preserve the strict blind protocol of this PR.

The additions of 20 November 2026 (the sender paragraph and "Where to read I/3", Andrew Beling, PR #842) were made by AI agents; no person has checked them. The maintainers' review of PR #842 (21 Nov 2026, an AI agent) read Fachard VI pp. 490-493 and Lettere (2022) II pp. 815, 834-836, 848 and found them as cited.
