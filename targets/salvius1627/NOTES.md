# Johan Adler Salvius to Ludwig Camerarius, February–March 1627 (Riksregistraturet SE/RA/1112.1/B/156, A0038651)

Status: read in part (96 of 99 bare cipher words read, 97.0% combined — Letter 1 66/67 = 98.5% read, Letter 2 30/32 = 93.8% read in part; 720 of 720 bare tokens decoded; all 3 holes are confirmed scribal slips; `docs/_validate.py` `verdict: pass`, `la-letters`, `z = 11.3` vs random keys, `z = 24.6` vs shuffled refit).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Viktor Kvant (GitHub `Precatio`, with AI agents; Zenodo `10.5281/zenodo.25375076`, CC BY 4.0). Not in the catalogue or leads; no DECODE record.

## Documents

Stockholm, Riksarkivet, *Riksregistraturet*, `SE/RA/1112.1/B/156` (1626–1627), digitized volume `A0038651` (Public Domain Mark 1.0, Riksarkivet IIIF `https://lbiiif.riksarkivet.se/arkis!A0038651_<NNNNN>/full/max/0/default.jpg`):

1. **Letter 1 (`A0038651_00181`–`00183`, fols. 320–324), Stockholm, 12 February 1627:** *Nomine eiusdem [D. Salvij] ad Ludovicum Camerarium etc.* — Latin, **completely bare** (zero contemporary glosses), 459 cipher tokens (444 active letter codes + 15 nulls), 67 cipher words (66 read, 1 scribal-slip hole `amfectihus` for *affectibus* = 98.5%). Directly answers Camerarius's letter of 6/16 January 1627 (*quod e tuis de VI. Januarij intelligeret*; see `targets/camerarius1630/NOTES.md`, R0003234 images 60–70).
2. **Letter 2 (`A0038651_00187`, fols. 332–333), Stockholm, 2 March 1627:** *Nomine D. Salvij ad Lud. Camerarium etc.* — Latin, **completely bare** (zero contemporary glosses), 261 cipher tokens (229 active letter codes + 32 nulls), 32 cipher words (30 read, 2 scribal-slip holes `sribuntur` for *scribuntur* and `antevernat` for *antevertat* = 93.8%). Used as an independent holdout test: key built from Letter 1 and Witness 0 applied unchanged to Letter 2, blindly confirming `71 = y` in `cyfras`.
3. **Witness 0 (`A0038651_00135`, fol. 230), Stockholm, 24 November 1626:** Earlier dispatch from Salvius to Camerarius containing a single 11-token cipher proper name (`10 26 94 62 25 30 65 63 20 41 42`, contemporarily glossed *Bethlenij*), written right after Salvius asked Camerarius for a Latin cipher book (*Quaesò mittas mihi libellum arcanae scripturae. Habeo quidem Germanicum, sed Latinum cupio*). Not counted in the bare word totals or `validation.tsv`.

## System (`key.tsv`) and distinction from `targets/casimir1629`

The active alphabet occupies the exact 72-code block **`14–85`**, arranged as a **6 × 4 column-major × 3-homophone Latin table** (`base(r, c) = 14 + 12(r-1) + 3(c-1)`), with 27 observed nulls strictly outside `14–85` (`8, 10, 86–92, 94–97, 99–101, 107, 112, 130, 456`, capital letters `D, M, N, O, S`, Mars symbol `♂`, and an oblong looped-box null `▭`).

**One key, one entry — why this is a distinct sibling table from `targets/casimir1629`:**
This table shares the same `14–85` grid and 60 of 66 attested letter assignments with `targets/casimir1629` (Pfalzgraf Johann Casimir to Ludwig Camerarius, 1629, BSB Clm 10382), and is the Latin variant of the same chancery template. However, **six letter codes in two entire 3-homophone blocks directly conflict** between the two targets, with every conflicting value directly attested in multiple unambiguous words:

| Code block | `salvius1627` (bare Latin, 1627) | `casimir1629` (glossed German, 1629) | Direct evidence in `salvius1627` | Direct evidence in `casimir1629` |
|---|---|---|---|---|
| `47, 48, 49` | **`x`** (all 3 codes attested) | **`w`** (`47` × 4, `49` × 1, `48` × 1 on 477) | `59 41 47 37 24` = *vix ut*; `62 48 45 63 51 41 68 42` = *expediri*; `62 49 14 17 18 63 69 15 20 50 33` = *exaggerando* | `47 14 29 70 62 22` = *wahren*; `47 62 69 40 53` = *werck*; `47 63 69 51 62 21` = *werden*; `80 47 62 52 64 21` = *Schweden*; `64 70 48 33 69 26 62 21 63` = *erworben* |
| `59, 60, 61` | **`v` (`v/w`)** (all 3 codes attested) | **`x`** (`61` × 1 on 470) | `59 41 47` = *vix*; `44 14 59` = *Paw*; `62 60 63 21 23 36 82` = *eventus*; `40 41 60 42 23 14 24 43 80` = *civitatis*; `20 14 60 41 26 35 80` = *navibus*; `61 63 66` = *vel*; `75 15 61 62 16 22 25` = *faveant* | `69 62 61` = *Rex* (scan 470.29, status `ok`) |
| `56, 57, 58` | **`q`** (`56, 57` attested) | `?` (not seen) | `56 35 32 36 81 57 37 64` = *quousque*; `57 37 16 51 41 34` = *Quadio* | not seen in `casimir1629` |

In addition, `salvius1627` attests `71 = y` (blindly in `cyfras` in Letter 2) and non-numeric word-internal nulls (`D, M, N, O, S, ♂, ▭`, e.g. `39 32 77 M 78 36 20 41 81` = *communis*, `♂ 42 112 52 62 92 79` = *idem*, `22 34 ▭ 88 79 37` between *omnino* and *mutet*). Because `47–49` and `59–61` are transposed between the Latin (`x` / `v`) and German (`w` / `x`) tables, a single `key.tsv` cannot decode both `salvius1627` and `casimir1629` without corrupting every `v`, `w`, and `x`.

Note also that in Letter 2 (`2 Mar 1627`, fol. 332), Salvius warns Camerarius that an intercepted letter of 15/25 September 1626 has reached Stockholm from Germany with a full decryption (*cum explicatione totali*), ordering in cipher `ut omnino mutet cyfras illas` (*that he completely change those ciphers*). By May 1628 (`SE/RA/1112.1/B/161`, added in this PR to `targets/camerarius1630`), Salvius and Camerarius had indeed switched to the inverted `15–83` matrix of `camerarius1630`.

## Validation & Reproducibility

- **`docs/_validate.py salvius1627`** (`validation.tsv`, combined bare Letters 1 and 2, 720 read tokens, 0 unread, 86 types, 8.37 tokens/type, `la-letters` order 4 nospace):
  - Reading (key K): **`-2.359`** (polyphony `0.0`)
  - Null 1 (random keys, `n = 200`): `-6.334 ± 0.350`, max `-5.238`, **`z = 11.3`**, `p = 0.005`
  - Null 2 (shuffled refit, `n = 6`): `-3.472 ± 0.045`, max `-3.416`, **`z = 24.6`**, `p = 0.1429`
  - Annealer power: `-2.817`
  - **Verdict: `pass`**.
- **`python3 targets/salvius1627/verify_replay.py --perm`**: verifies the `14–85` stride `+12` matrix, deterministic replay of all 731 tokens (Witness 0 + L1 + L2 = 100.0%), exact reconciliation of `word_ledger.tsv` (`L1 = 66/67 = 98.5%`, `L2 = 30/32 = 93.8%`, combined `96/99 = 97.0%`), and seeded block-preserving permutations on `lang/lm.py` (`la-letters` order 4 nospace, `n = 500`, `seed = 1627`):
  - Letter 1 (444 active chars): `real = -2.335`, `null = -6.737 ± 0.631`, **`z = +6.98`** (`500/500` beaten).
  - Letter 2 (holdout, 229 active chars): `real = -2.407`, `null = -6.717 ± 0.675`, **`z = +6.39`** (`500/500` beaten).
- All transcriptions and key recovery were performed by AI agents directed by Viktor Kvant; no human palaeographer has checked the scans yet.

## Prior art

- Checked `origin/main` (`targets/`, `catalogue.json`) for `SE/RA/1112.1/B/156`, `A0038651`, `salvius1627`: no entry.
- Checked DECODE, Cryptiana (Tomokiyo), and Lasry references via web search (`SE/RA/1112.1/B/156`, `A0038651`, `"Stirbt der Fuchs gilt der Balch" Salvius`, `"Magnifice, Nobilissime et Consultissime Vir" Anthonio Camerarius 1627`): no prior edition, transcription, or decipherment of these two bare dispatches found.
- Related sibling key in this repository: `targets/casimir1629` (glossed 1629 German letters in BSB Clm 10382, with `47–49 = w` and `59–61 = x`; also noted by Brice Dudout on 2 Dec 2026 in `targets/camerarius1630/NOTES.md` as matching Camerarius's glossed 6/16 Jan 1627 letter on R0003234 images 60–70 at 0.900). Not opened: F. H. Schubert, *Ludwig Camerarius* (1955; 2nd ed. 2013), and Stålhane (1934).

## Transcription doubts

Readers were AI sessions (Gemini agents directed by Viktor Kvant); Viktor Kvant checked the `fol. 332` (`A0038651_00187.jpg`) null sign by eye on the full 6032×4696 IIIF scan (other tokens remain AI-transcribed).

- `▭` (Letter 2, fol. 332, between `34` and `88` in *omnino [▭ 88] mutet*, `A0038651_00187.jpg`) - read: `▭` (oblong rectangle with two elliptical loops at the ends); checked: image, decode; previously misread as Mercury `☿` in PR `#2895`; re-inspection of the full 6032×4696 IIIF scan by Viktor Kvant by eye following Daniel Bourdeau's review confirms an oblong rectangle with elliptical ends, not `☿` (decoding unchanged, as it is a null).
- `15 77 76 63 39 25 41 29 37 81` (Letter 1, fol. 321, *pro malis illius civitatis [amfectihus] moderandis*) - read: `amfectihus` (for intended *affectibus*); checked: image, decode; `77` (m) is written where `74/75` (f) is expected and `29` (h) where `26/27/28` (b) is expected; preserved verbatim as a scribal slip and counted as a hole in `word_ledger.tsv`.
- `81 70 41 27 37 22 25 35 70` (Letter 2, fol. 333, *Tryphon et Turni undique mortui [sribuntur]*) - read: `sribuntur` (for intended *scribuntur*); checked: image, decode; the clerk omitted the code for `c` between `81` (s) and `70` (r), with a small caret mark in the register; preserved verbatim and counted as a hole in `word_ledger.tsv`.
- `15 20 23 63 61 62 68 20 16 25` (Letter 2, fol. 333, *ut is potissimum id [antevernat] et impediat*) - read: `antevernat` (for intended *antevertat*); checked: image, decode; `20` (n) is written where `23/24/25` (t) is expected; preserved verbatim and counted as a hole in `word_ledger.tsv`.

## Remaining gaps

- `<amfectihus>` (Letter 1, fol. 321) - blocker: illegible; clerkly copying slip (`77` for `74/75`, `29` for `26-28`) for intended *affectibus*; kept verbatim and counted as 1 of 3 holes.
- `<sribuntur>` (Letter 2, fol. 333) - blocker: illegible; clerkly omission of `c` for intended *scribuntur*; kept verbatim and counted as 1 of 3 holes.
- `<antevernat>` (Letter 2, fol. 333) - blocker: illegible; clerkly slip (`20=n` for `23-25=t`) for intended *antevertat*; kept verbatim and counted as 1 of 3 holes.

## Escalation

- [x] siblings: checked neighboring leaves of `SE/RA/1112.1/B/156` (`A0038651`), finding the 24 Nov 1626 glossed witness (*Bethlenij*, fol. 230) and Salvius's request for a Latin cipher book; no contemporary gloss or clear copy of Letter 1 or Letter 2 exists in `A0038651`.
- [x] clear-pages: full Latin clear text of both dispatches transcribed and read as context.
- [x] known-keys: compared against every `key.tsv` in `targets/`; identified `targets/casimir1629` as the 60/66-matching German sibling table and proved 6 directly attested conflicting cells (`47-49` and `59-61`).
- [x] print: web searches performed for `SE/RA/1112.1/B/156`, `A0038651`, DECODE, Tomokiyo, Lasry, and distinctive phrases; no printed edition or prior decipherment found (Schubert 1955 and Stålhane 1934 not opened).
- [x] key-rebuild: all 72 active cells of `14-85` reconstructed (61 directly attested, 11 filled by the exact `+12/+3` matrix formula) plus all 27 observed nulls; 731/731 tokens decoded.
- [x] retry: all 3 scribal-slip tokens re-checked on the Riksarkivet IIIF scans and kept verbatim as holes rather than silently emended.
