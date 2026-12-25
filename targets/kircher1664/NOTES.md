# Notes — Athanasius Kircher to Duke Augustus (APUG 563 ff. 179v & 181r, 25 July 1664, Cat. #478)

Status: no write-up (deciphered before by others: H.-J. Vollrath, University of Würzburg, page dated 14 Dec 2018; see Prior publication). The replay here gives all of it (144/144 syllable cells = 100.0%; Cat. `#478` catalogue correction and mechanical replay check; prior online publication by H.-J. Vollrath, University of Würzburg, identified during review).

## Prior publication & catalogue correction

- **Prior publication**: H.-J. Vollrath's Würzburg project page (`https://www.didaktik.mathematik.uni-wuerzburg.de/history/august_kircher/august_kircher_briefe_uebersetzung.html`) already published the deciphered verse *"Tot tibi sint, Princeps..."* with these 12×12 squares under Kircher's letter of 25 July 1664 (and also notes the related squares on APUG 563 ff. 88–89). This reading was reproduced independently here from the scans before Vollrath's translation page was pointed out during PR review (`prior_solution.exists = "online"`, `found = "after reading"`, `used = false`, `first_break = false`).
- **Catalogue `#478` correction**: Catalogue `#478` listed the correspondence direction as Duke Augustus → Kircher; the cryptogram is addressed *Serenissime Princeps ... Dux ... Augustus* and signed *Athanasius* (Kircher → Duke Augustus, 25 July 1664).

## Cipher system and verification

- **System**: 12×12 (144-cell) syllable transposition cipher. Folio 179v supplies the key grid containing every integer from `1` to `144` exactly once, headed with the Latin instruction: *"In quadrato hoc numerico continentur numeri ab unitate ... ordine serie naturali usque ad ultimum quae est clavis; et iuxta seriem naturalem numerorum in lectione procede, in correspondentibus casellis recollige syllabas et habebis arcanum."*
- **Plaintext**: Six lines of Latin elegiac verse (three elegiac distichs: *Tot tibi sint, Princeps, grates... / Dux sit Augustus, libris mea Musa docebit*) framed by a salutation (*Serenissime Princeps*) and subscription (*Vale, S. Romani Imperij decus. Serenita[ta]tis Vestrae humilis et devotus servus Athanasius*).
- **Statistical control (`control.py`)**: Cross-cell Latin 4-gram log-probability using strictly the repository's shared Latin lexicon `lang/lexicons/la.json.gz` (337 cross-cell 4-gram windows): real `-11.056847` vs 5,000 random 144-cell permutations (mean `-12.892213`, sd `0.220012`, max `-12.103081`, **`z = +8.34`**, **`0/5,000`** ties, `p = 0.0002`).

## Transcription doubts

- **Cell 23** (`r12 c08`, `pis`): Heavily corrected in ink over an earlier syllable, partially blotted; meter and sense (*quot pisces pelago*) confirm `pis`.
- **Cell 31** (`r08 c02`, `nae`): Ink correction over an earlier syllable; meter and sense (*quot arenae in littore ponti*) confirm `nae`.
- **Cell 72** (`r08 c08`, `ma`): Clearly written `ma` without `e` (giving `magnae anima` for grammatical `magnae animae`); left diplomatically as `ma` in `transcription.txt` and marked `anima[e]` in `reading.md`.
- **Cell 85** (`r09 c09`, `ge`) and **Cell 94** (`r11 c11`, `tis`): Earlier syllables (`quot` / `quos`) struck through in ink and replaced immediately below by `ge` (*Ingenio*) and `tis` (*virtutis*).
- **Cells 126–127** (`r10 c01` and `r10 c11`, `ta` and `ta`): Both cells read `ta` (producing `Serenitatatis`, a dittography in the manuscript grid).

## Remaining gaps

- All 144/144 cells of the 12×12 cryptogram on ff. 179v and 181r are verified by mechanical replay.
- None in catalogue 478. The other squares, on APUG 563 ff. 88v-89r (letter of 1 June 1664, Ferdinand Albrecht to Kircher), were not worked here: Vollrath's page prints their text too ("Reverendus pater Kircherus ...").

## Escalation

- [x] High-resolution scans of APUG 563 ff. 179v (`botschaft_1a.jpg`) and 181r (`botschaft_2.jpg`) acquired from the University of Würzburg archive page.
- [x] All 144 cells verified as a bijection 1..144, mechanically replayed with 0 silent diffs, and tested against 5,000 random 144-cell permutations (`control.py`, `lang/lexicons/la.json.gz`, `z = +8.34`).
- [x] Prior online publication by H.-J. Vollrath (Würzburg) documented in `PRIOR_ART.md`, `NOTES.md`, and `profile.json`.
