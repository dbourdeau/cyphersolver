# kassel1586: Greek-script alchemical cipher notes in Kassel, UB, 4° Ms. chem. 60[3,3 (Catalogue #11861)

Status: read in part, open avenues (30 of 32 cipher words read across all four folios, 93.8%; ff. *1r, 22r, and 43r read 100%, f. 39v 14/16 = 87.5%, 2 holes).

Catalogue #11861 (Class B, first break).

## Document & archive

- **Archive & shelfmark:** Universitätsbibliothek Kassel – Landesbibliothek und Murhardsche Bibliothek der Stadt Kassel, `4° Ms. chem. 60[3,3`, ff. `*1r`, `22r`, `39v`, and `43r` (alchemical notebook containing tracts of Severin Alantsee and recipes in clear German).
- **Date:** Late 16th century (dated 1586 in the library catalogue; Broszinski 2011).
- **Scans & metadata:**
  - ORKA Kassel digitisation (f. `*1r`, image 3): <https://orka.bibliothek.uni-kassel.de/viewer/image/1542707700419/3/>
  - ORKA Kassel digitisation (f. `22r`, image 49): <https://orka.bibliothek.uni-kassel.de/viewer/image/1542707700419/49/>
  - ORKA Kassel digitisation (f. `39v`, image 84): <https://orka.bibliothek.uni-kassel.de/viewer/image/1542707700419/84/>
  - ORKA Kassel digitisation (f. `43r`, image 91): <https://orka.bibliothek.uni-kassel.de/viewer/image/1542707700419/91/>
  - Handschriftenportal record (Hartmut Broszinski, *Manuscripta chemica in quarto*, 2011): <https://resolver.staatsbibliothek-berlin.de/HSP0003C05000000000>
  - **Conditions of use:** Publicly accessible online digitisation from UB Kassel (ORKA); no scan images are committed to this repository.

## Summary & historical context

All four short cipher annotations are written in the same cursive Greek-derived substitution script mixed with standard alchemical planet symbols (`☿` = mercury, `♃` = Jupiter/tin) and directly gloss the clear German recipes beside them:
1. **f. `*1r` (top left):** A two-line proportion note (*"Tintura 2 theil, Venus 3 theil"* — tincture 2 parts, copper 3 parts).
2. **f. `22r` (middle left margin):** A three-line subject tag (*"Saltz auf den metalen"*) directly beside the recipe concluding *"also hastu ein salz auf die Metalen"*.
3. **f. `39v` (bottom of page, 3 lines):** A short alloy/amalgam recipe (*"Drei theil kopfer, ein theil ☿ et ♃. Las Venus flissen, das ander [?zuah] [...] under ein ander"*) immediately below a clear *"Desatio zu silber"* recipe using *"1 lot kupfer, 1 lot zin, 1 lot ☿"*.
4. **f. `43r` (bottom left margin, 4 lines):** A subject tag for fixing mercury (*"☿ zu mach(en), das er das feur nimer fleucht"*) directly beside a clear *"aliud album"* recipe describing mercury boiled in sulfur so that it *"fleust nicht vor feur"*.

## Cipher system & key

A **Greek-derived substitution alphabet** with non-standard letter swaps and one positional polyphone (`138` cipher signs across 19 sign types, `IC = 0.0747`), written with word spacing, Arabic numerals (`2`, `3`), and alchemical symbols (`☿`, `♃`). The full key table is in [`key.tsv`](key.tsv).

Notable non-transliteration features discovered from the ciphertext:
- **Double-barred `pi_dbl` = `m`** (`metalen` on f. `22r`, `mach` and `nimer` on f. `43r`), visually distinct from single-bar **`pi` = `p`** (`kopfer` on f. `39v`).
- **Left-facing crescent `c_hook` = `c`** in the digraph `ch` (`mach`, `fleucht` on f. `43r`).
- **Polyphonic Greek `chi` = `h` / initial `f`:** used for `h` in `theil` (`*1r`, `39v`), `mach` (`43r`), and `fleucht` (`43r`), AND for word-initial `f` in `flissen` (`39v`), `feur` (`43r`), and `fleucht` (`43r`, where the first and sixth signs are visibly identical cursive `chi`), while Greek `phi` represents medial/final `f` (`auf` on `22r`, `kopfer` on `39v`).
- **Three-loop `xi` = `z`** (`saltz` on `22r`, `zu` on `43r`).
- **Greek `upsilon` = `u` / `v`** (`tintura`, `venus`, `auf`, `under`, `zu`, `feur`, `fleucht`).
- **Greek `psi`** appears once (hapax on f. `39v` L3: `[psi]as under ein ander`) and remains open.

## Cryptanalysis & statistical control

The key was recovered **ciphertext-only** from the four native-resolution ORKA IIIF crops (`3185×3820` to `3518×3769` px) with no external key or decipherment.

### Reproducible offline control (`control_test.py`)

Running `python targets/kassel1586/control_test.py` against `lang/lexicons/de.json.gz` (2,000 random permutations of the 18 mapped signs, seed `20261223`, evaluated on the 31 fully mapped word groups):
- **Strict 1:1 unedited key (`chi = h` everywhere):**
  - 4-gram LM: `-2.7703` vs. null `-5.6482 ± 0.2687` (**`z = +10.71`**, `0/2000` beats, `p < 0.0005`).
  - Exact lexicon hits: `23 / 31` vs. null `1.98 ± 1.81` (**`z = +11.61`**, `0/2000` beats, `p < 0.0005`).
- **With positional rule (word-initial `chi = f`):**
  - 4-gram LM: `-2.6455` (**`z = +11.18`**, `0/2000` beats, `p < 0.0005`).
  - Exact lexicon hits: `25 / 31` (**`z = +12.71`**, `0/2000` beats, `p < 0.0005`).

## Transcription, decryption, reading, and translation

- Transcription (neutral Greek/visual sign IDs): [`transcription.txt`](transcription.txt)
- Deterministic decoder: [`decode.py`](decode.py)
- Unedited raw key output: [`decryption.txt`](decryption.txt)
- Normalised German reading: [`reading_de.md`](reading_de.md)
- English translation: [`translation_en.md`](translation_en.md)
- Validation pairs: [`validation.tsv`](validation.tsv)

## Prior art check

1. **Catalogue vetting (21 Dec 2026):** DECODE harvest, Tomokiyo's Cryptiana unsolved pages, Lasry's `GL.htm`, Broszinski (2011) via Handschriftenportal, DDB (*"Kurzes Notat in Geheimschrift"*), and Lang/Zotov/Piorko's HistoCrypt survey contain no reading of these four notes.
2. **Additional check (23 Dec 2026):** Searched `dbourdeau/cyphersolver` open/closed issues, PRs, and `targets/` for `11861`, `60[3,3`, and `Alantsee`; zero prior solutions or claims found.

## Transcription doubts

- `alpha?` (f. `39v`, L2, last word `xi upsilon alpha? chi`) - read: `a` or `o` (`[?zuah]`); checked: native 2× micro-zoom (`39v_micro_zoom.png`), decode; the oval resembles `alpha` (`das`, `ander`) or `omicron`, and the resulting Early New High German form (`zuah` / `zuaf` / `zuoch`, likely *zuo* + *h/f* = "thereto / onto it") is marked as an uncertain hole in `reading_de.md`.
- `psi` (f. `39v`, L3, first word `psi alpha sigma`) - read: `[...]` (unresolved hapax); checked: native 2× micro-zoom, decode; unmistakably Greek `psi` followed by `alpha sigma` before `under ein ander`. Candidates in context include a verb/adverb meaning "cast/pour/mix/well together" (`guss`/`gass`, `bass`, `fass`), but with only one occurrence of `psi` in the four notes, the value is left open.
- `pi_dbl alpha c_hook chi` (f. `43r`, L1) - read: `mach(en)`; checked: native crop (`native_43r.jpg`), decode; literally four signs `mach` (imperative or apocopated infinitive *mach[en]*; no abbreviation mark in ink).
- `chi` (ff. `*1r`, `39v`, `43r`) - read: `h` medially/finally (`theil`, `mach`, `fleucht`) and `f` word-initially (`flissen`, `feur`, `fleucht`); checked: native crops, decode; in `fleucht` (f. `43r` L4), the first and sixth signs are visibly identical cursive `chi`.

## Remaining gaps

- `f. 39v` L2 last word (`xi upsilon alpha? chi`, raw `zua?h`): marked `[?zuah]` — blocker `no-key-material` (uncertain Early New High German/dialectal spelling and polyphonic final `chi`).
- `f. 39v` L3 first word (`psi alpha sigma`, raw `[psi]as`): marked `[...]` — blocker `too-short` (hapax `psi` occurs only once across all four folios).

## Open avenues

- Paging through the remaining 295 canvases of Kassel `4° Ms. chem. 60[3,3` (ORKA `1542707700419`) or related Kassel `4° Ms. chem. 60` booklets for additional marginalia in the same Greek-derived hand could supply a second occurrence of `psi` and resolve `[psi]as` and `[?zuah]`, pushing f. `39v` past 95%.

## Escalation

- Checked native-resolution ORKA IIIF crops and 2× micro-zooms of all four catalogued folios (`*1r`, `22r`, `39v`, `43r`) and read the adjacent clear German recipes on ff. `22r`, `39v`, and `43r` to confirm alchemical context (`salz auf die Metalen`, `kupfer / zin / ☿`, `fleust nicht vor feur`).
- Remaining 295 leaves of `4° Ms. chem. 60[3,3` were not paged leaf-by-leaf in this pass; left as an open avenue.

## Credits

- **Jakub Frąckiewicz (`kubafracek`)**: transcription from ORKA native IIIF scans, ciphertext-only key recovery, offline permutation control, reading, and English translation (23 Dec 2026), assisted by **Gemini** (Google DeepMind) for image inspection, script drafting, and verification.
- **Universitätsbibliothek Kassel (ORKA)** and **Hartmut Broszinski / Handschriftenportal**: digitisation and catalogue record.
