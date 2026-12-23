# Independent blind verification of `fersen1677` (22 Dec 2026)

- **Verifier:** Jakub Frąckiewicz (`kubafracek`, GitHub `KubaFracek`)
- **AI disclosure:** AI-assisted verification using **`Gemini Helium High`** (orchestrated by **`Gemini Neon`**). **No human palaeographer has checked the scans or this adjudication.**
- **Scope:**
  - **100% of catalogue 5787** (Malmö, 9 June 1677, Fabian von Fersen to Karl XI): images `R0003389_00367R` and `R0003389_00368L` (all 23 cipher lines, 383 cipher tokens).
  - **Closing folio of catalogue 5786** (Malmö, 4 June 1677): image `R0003389_00371L` (lines `371 L01`–`L09`, 183 cipher tokens; 183 of 1,333 tokens of 5786).
- **Archive credit & source URLs:** Stockholm, Riksarkivet, *Kollegiers m.fl., landshövdingars, hovrätters och konsistoriers skrivelser till Kungl. Maj:t, Skåne, Halland och Blekinge*, SE/RA/1134/12/1/7, image series R0003389 (Public Domain Mark / CC0):
  - `https://lbiiif.riksarkivet.se/arkis!R0003389_00367/full/max/0/default.jpg`
  - `https://lbiiif.riksarkivet.se/arkis!R0003389_00368/full/max/0/default.jpg`
  - `https://lbiiif.riksarkivet.se/arkis!R0003389_00371/full/max/0/default.jpg`
  - (Also downloaded for context check: `_00369` and `_00370` — not transcribed in this pass.)
  - Manifest: `https://lbiiif.riksarkivet.se/arkis!R0003389/manifest`
  - No scan images are committed to the repository.

## Blind protocol & provenance caveat

1. **Phase 1 (blind transcription):** Before reading any file in `targets/fersen1677/` (which was also excluded from the worktree's sparse checkout until Phase 2), the full-resolution IIIF JPEGs were downloaded to a temporary directory outside git, cropped into native-resolution line strips and 2× zooms, and transcribed strictly from ink into:
   - `blind_transcription_5787.txt` — SHA-256: `2639d3ec916b4ebfee9210404e0853044a905c9432d462937c29223b77ba04c7`
   - `blind_transcription_5786_00371L.txt` — SHA-256: `3e945afa4eb5154bffb87e926d5525c39d38962a6221842a81ea6e40fdb3e63e`
2. **Phase 2 (comparison & adjudication):** Only after freezing both files and recording their SHA-256 digests was `targets/fersen1677/**` added to the sparse checkout and opened. Both frozen files remain completely unmodified.
3. **Blind-order caveat:** Because the SHA-256 hashes are first published together with the verification result in this PR, the chronological blind order rests on our own record (matching the repository's standing convention).

## Script-verified agreement (`compare_blind_kubafracek.py`)

Run with stdlib-only Python (`python targets/fersen1677/verification_kubafracek/compare_blind_kubafracek.py`), which verifies both SHA-256 hashes, aligns tokens line by line, and replays `key.tsv` on both transcriptions:

| Document / Scope | Blind tokens | Repo tokens | Exact aligned match | `SequenceMatcher` | Mismatches | Blind `?` marks |
|---|---|---|---|---|---|---|
| Catalogue `5787` (full: `367R L01`–`368L L14`) | 383 | 383 | **379 / 383 (98.96%)** | 0.98956 | 4 | 5 |
| Catalogue `5786` (`371 L01`–`L09` only) | 183 | 183 | **182 / 183 (99.45%)** | 0.99454 | 1 | 2 |
| **Combined total** | **566** | **566** | **561 / 566 (99.12%)** | — | **5** | **7** |

- All 23 lines of `5787` and all 8 cipher lines of `371L` have identical token counts between the blind transcription and the repository transcription.
- The bottom-right catchword `28.` on `00367R` repeats the first token of `00368L` (`28.84.87...`) and is rightly omitted from the repository's body count (383 tokens).
- Minor scribal punctuation quirks noted on the scans (not separate tokens): colon-like double dot after `59` on `367R L02` (`59:`) and after `16` on `371 L09` (`16:7`); missing dot between `11` and `49` on `371 L02`.

## Decode replay comparison (`key.tsv`)

Replaying `key.tsv` on both the blind transcription and the repository transcription yields identical output on **27 of 31 lines** checked (`19/23` in `5787`, `7/8` in `371L`). The only 4+1 differences in decoded text correspond 1-to-1 to the 5 token mismatches adjudicated below:

- `367R L03`: repo `[Infanterie]·[undt]uermuthe·[ich][daß]s` vs blind `[Infanterie]·[undt]ubrmuthe·[ich][daß]s`
- `367R L06`: repo `gotterhalte·peine·kle` vs blind `gotterhalte·meine·kle`
- `367R L09`: repo `·[was][ich]kan·solang·ich··` vs blind `·[was][ich]kan·solang·icn··`
- `368L L13`: repo `sturtze[des][Feind]es·hoc` vs blind `sturqze[des][Feind]es·hoc`
- `371 L05`: repo `ytt·auffbruch[der][Feind]noch·uiel` vs blind `ytt·auffbruch[der][Feind]soch·uiel`

## Visual adjudication of all 5 mismatches (raw 4×/8× crops, no overlay)

Every mismatch was inspected on raw cropped ink from the full-resolution Riksarkivet scans alongside unambiguous exemplar digits written by the same scribe on the same page:

| Line & token | Blind | Repo | Decoded (`key.tsv`) | Raw-ink adjudication | Verdict |
|---|---|---|---|---|---|
| `367R L03` tok 5 | `54` | **`84`** | `b` vs `e` (*uermuthe*) | Both closed loops of `8` are present and faintly joined, identical to `84` directly beneath in `L04` and unlike the open-left `5` in `115` just left on the same line. | **Blind slip — supports repo `84`** |
| `367R L06` tok 13 | `38` | **`35`** | `m` vs `p` (*peine* / *[m]eine*) | At 8× nearest-neighbor zoom, the second digit is unmistakably `5` (sharp angled down-left stem into a left-curving open belly with a separate flat upper-right stroke — matching `5` in `368L L07` and `L13`), not the tilted double oval of `8` in `367R L03` (`38`). | **Blind slip — confirms repo `35` (scribe's slip for *meine*)** |
| `367R L09` tok 17 | `73?` | **`23`** | `n` vs `h` (*ich*) | Faint verso showthrough darkened the upper left of the first digit; the ink stroke itself is the scribe's clear `2` (matching catchword `28` directly below and `27` above). | **Blind slip — supports repo `23`** |
| `368L L13` tok 5 | `45?` | **`75`** | `q` vs `t` (*sturtze*) | At 8× zoom, the first digit matches the scribe's `7` pixel-for-pixel (compare `75` in `368L L07` and `L04`): steep down-right wave descending diagonally left with no right-extending crossbar, unlike the sharp crossing bar of `4` in `368L L09` (`44`) and `L07` (`42`). | **Blind slip — independently confirms repo `75`** |
| `371 L05` tok 16 | `98?` | **`48`** | `s` vs `n` (*noch*) | Clear open-topped `4` with horizontal crossbar cutting the vertical stem cleanly, unlike the closed round loop of `9` in `39` three tokens to the right. | **Blind slip — supports repo `48`** |

## Visual adjudication of blind `?` marks that agreed with repo

| Line & token | Blind | Repo | Raw-ink note |
|---|---|---|---|
| `367R L07` tok 7 | `87?` | `87` | Slightly cramped upper loop on `8`, clearly `87` (`b` in *bey*). |
| `367R L08` tok 4 | `84?` | `84` | Heavy ink blot/overwrite on the `8` of `84`, reads unambiguously as `84` (`e` in *ndheit*). |
| `368L L05` tok 1 | `87?` | `87` | Thickly inked `87` with stray speck above; clearly `87` (`b` in *ben*). |
| `371 L06` tok 23 | `73?` | `73` | Same diagonal `7` stroke as `7.27` directly above; clearly `73` (`n` in *munster*). |

## Transcription doubts

- **No errors found** in `transcription_5787.txt` (100% verified, 383/383 tokens) or in `transcription_5786.txt` folio `00371L` (183/183 tokens).
- `367R L06` tok 13 (`35`, *peine* for *meine*): independently confirmed on raw 8× ink as genuinely written `35` (writer's slip, properly counted as a hole in `reading_5787.txt`).
- `368L L13` tok 5 (`75`, *t* in *sturtze*): previously noted in `NOTES.md` as "his record, not re-checked here" — now independently re-checked on the raw Riksarkivet scan at 8× zoom and confirmed unambiguously as `75`.
- `367R L08` tok 4 (`84`): visibly overwritten/darkly blotted in the original ink, but confirms `84` (`e` in *gesundheit*).
- Remainder of `5786` (`00369R` and `00370`, 1,150 tokens) was not transcribed in this blind pass.
- No existing transcription, key, reading, translation, replay script, or score was modified.
