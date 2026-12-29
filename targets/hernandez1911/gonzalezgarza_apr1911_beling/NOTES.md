# hernandez1911/gonzalezgarza_apr1911_beling: Federico González Garza to Braulio Hernández, 9 April 1911 (CEHM-Carso CMXV.15.1493.1, Hernández swap card)

Status: read. 5 of 5 cipher words (41 of 41 cipher letters, 100.0%) decode verbatim under the Hernández letter-swap card (`targets/hernandez1911/key.tsv`) with zero repairs and zero doubtful letters.

**New bare document read with a held key (`first_break: false`).** The Hernández swap card (`CMXV.16.1557.1`, scan 16) was applied in `targets/hernandez1911` by William Echols (issue #351, 9 November 2026) and extended by Daniel Jalkut (PR #831) and Ashton Allen (issue #1087). `CMXV.15.1493.1` (CEHM record 9020) is a two-page typed letter carrying five bare cipher words with no pencil gloss or contemporary decipherment on either page, and was not previously included in `targets/hernandez1911` or `targets/duron1911/siblings/`. Note on prior art: the CEHM online catalogue synopsis for record 9020 already bracket-identifies `[VENUSTIANO CARRANZA]`, `[COAHUILA]`, and `[OJINAGA, CHIHUAHUA]` in its summary without naming the cipher or key; this package supplies the first full transcription, mechanical key replay, and exact reading of all five cipher words (including the period seseo spelling `Carransa`).

## How the cipher works

The Hernández card (`CMXV.16.1557.1`, scan 16; `targets/hernandez1911/key.tsv`) swaps five vowel-consonant pairs reciprocally (`a <-> l`, `e <-> n`, `i <-> r`, `o <-> s`, `u <-> t`) and leaves all other letters unchanged. Worked example on the first cipher word (`vnetourles`):

- `v` -> `v` (unchanged)
- `n` -> `e` (`e <-> n`)
- `e` -> `n` (`e <-> n`)
- `t` -> `u` (`u <-> t`)
- `o` -> `s` (`o <-> s`)
- `u` -> `t` (`u <-> t`)
- `r` -> `i` (`i <-> r`)
- `l` -> `a` (`a <-> l`)
- `e` -> `n` (`e <-> n`)
- `s` -> `o` (`o <-> s`) -> *Venustiano*

The remaining four cipher words decode identically: `cliileol` -> *Carransa* (twice, period seseo spelling for *Carranza*, `o -> s`), `cslhtral` -> *Coahuila*, and `sjrelgl` -> *Ojinaga*.

## What was happening

In early April 1911, while Maderista forces under Antonio I. Villarreal and José de la Cruz Sánchez were operating around Ojinaga, Chihuahua, Federico González Garza wrote from the El Paso revolutionary junta headquarters to Braulio Hernández at Ojinaga to relay word from Gustavo A. Madero in San Antonio: Venustiano Carranza had decided to cross into Coahuila via Ojinaga and asked Colonel Sánchez for an escort of 30 men (or 8–10 from El Paso if Ojinaga could not spare them), directing Hernández to coordinate the crossing directly with Adolfo González in San Antonio. The letter also confirms $250 sent via Captain Lewis, reports a lost letter and $40 reimbursement to Mr. Hughes, notes Villarreal's column near Rancho del Porvenir (and that Julián Robles had been killed by one of Gabino Cano's men rather than rurales), and adds a postscript on 4,000 .44 cartridges shipped via Valentine.

## What was checked

All 41 cipher letters across the five runs on page 1 (`CMXV.15.1493.1.0001.jpg`) were transcribed directly from a high-resolution crop of the typed letter; page 2 (`0002.jpg`) was inspected in full and contains only clear text. `decode.py --check` and `docs/_replay.py hernandez1911/gonzalezgarza_apr1911_beling --check` both pass (41/41 letters exact, 5/5 cipher words exact). No person has checked the scans or reading.

## Transcription doubts

- None: every typed character in `vnetourles`, `cliileol` (lines 1 and 10 of the cipher paragraphs), `cslhtral` (clearly lowercase `a` in position 7), and `sjrelgl` is sharp on the scan. Image-only count equals main count: 5 of 5 cipher words (100.0%).

## Remaining gaps

- Text length is 41 cipher letters (5 words, below the 80-letter standalone language-model validation threshold) — blocker: `too-short`; the Hernández card itself is an archive key sheet (`CMXV.16.1557.1`, scan 16) confirmed on multiple letters in `targets/hernandez1911`.
- Whether the letter is printed in Narváez (2011/2019) or published Madero/Carranza editions — blocker: `needs-physical-access`; those printed volumes were not checked here.
- No check by a person — blocker: `workable` (all transcription and verification steps were performed by AI agents).

## Escalation

- [x] siblings: extends `targets/hernandez1911` in its own subfolder without modifying existing files
- [x] clear-pages: both pages read in full; no contemporary decipherment stands on either sheet
- [x] known-keys: applies `targets/hernandez1911/key.tsv` unchanged (41/41 letters exact)
- [x] print: checked upstream `targets/`, `catalogue.json`, and `research/`; CEHM catalogue synopsis credited; Narváez 2019 not checked
- [x] key-rebuild: all 15 distinct cipher letters observed match `targets/hernandez1911/key.tsv` verbatim
- [x] retry: every letter verified directly on a zoomed crop of the scan
- [n/a] physical: public CEHM scans are sharp and complete

## Images

CEHM-Carso public viewer (`visor.cehm.org.mx`), no login required. The site footer states "Todos los derechos reservados". Scans are linked in `sources.tsv` and not copied into the repository.
