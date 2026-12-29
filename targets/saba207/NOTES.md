# saba207: Jerusalem, Hagios Sabas cod. 207, f. 142r (13th century): corrected Byzantine cipher alphabet and unprinted marginal cipher word

Status: finished (12-letter correction to Papadopoulos-Kerameus 1894 p. 319 + previously unprinted 7-sign cipher word `Δέσποτα` read 7/7 = 100%, 5/7 unambiguous on image alone).

Jerusalem, Library of the Greek Orthodox Patriarchate, Hagios Sabas cod. 207 (Menaion for December–February, 11th/12th-century parchment core with 13th-century paper additions on ff. 138–142), top margin of f. 142r. Microfilmed in 1949–1950 for the Library of Congress (`https://www.loc.gov/item/00279394136-jo/`, frame `0158`, public domain). Described in Athanasios Papadopoulos-Kerameus, *Ἱεροσολυμιτικὴ Βιβλιοθήκη* II (St. Petersburg, 1894), pp. 316–319.

## How the cipher works

In the top margin of f. 142r, a 13th-century hand wrote a complete 24-letter Byzantine invented-sign monoalphabetic substitution alphabet with each Greek plaintext letter (`α` to `ω`) written directly above its cipher sign: nineteen signs (`α` through `τ`) stand on Row 1 left-to-right, and the last five signs (`υ` through `ω`) continue on Row 2 left-to-right.

Directly to the right of the final sign (`⊙` = `ω`) on Row 2, after a punctuation separator (`\ —`), the same hand wrote a 7-sign cipher word with no plaintext gloss above it:
- `S04` (open-necked teardrop loop) -> **`δ`**
- `S05` (`⊃`, reversed C) -> **`ε`**
- `S18` (`S`, glossed `Σ` on Row 1) -> **`σ`**
- `S16` (`⫫`, inverted `π`, glossed `π` on Row 1) -> **`π`**
- `S15` (open-top circle, glossed `ο` on Row 1) -> **`ο`**
- `S19` (cramped `⊥`, inverted `T`, glossed `τ` on Row 1) -> **`τ`**
- `S01` (small dark pointed `A`-triangle) -> **`α`**
- Result: **`Δέσποτα`** ("O Master" / "O Lord", vocative of `δεσπότης`).

### Correction to Papadopoulos-Kerameus (1894, II p. 319)

When Papadopoulos-Kerameus printed this alphabet in 1894 (vol. II, p. 319), the zincograph/woodcut strip for the second row (`ν–ω`, 12 signs) was **inserted upside-down (rotated 180°)** beneath the printed Greek headings `ν ξ ο π ρ σ τ υ φ χ ψ ω`. Rotating a 12-sign strip by 180° simultaneously reversed the entire left-to-right order (`ν↔ω, ξ↔ψ, ο↔χ, π↔φ, ρ↔υ, σ↔τ`) and flipped every glyph upside-down:
- Manuscript `ω` (`⊙`, with its gloss `ω`) appeared upside-down under `ν`;
- Manuscript `ψ` (arc + ring, with its gloss `ψ`) appeared upside-down under `ξ`;
- Manuscript `χ` (`Λ`) appeared inverted as `V` under `ο`;
- Manuscript `φ` (`Φ`) appeared under `π`;
- Manuscript `υ` (`∩` with dot) appeared inverted as an open cup under `ρ`;
- Manuscript `τ` (`⊥`) appeared upright as `T` under `σ`;
- Manuscript `σ` (`S`) appeared under `τ`;
- Manuscript `ρ` (circle + diagonal + 2 dots) appeared inverted under `υ`;
- Manuscript `π` (`⫫`) appeared upright as `Π` under `φ`;
- Manuscript `ο` (open-top circle) appeared open-bottom under `χ`;
- Manuscript `ξ` (triple cross) appeared under `ψ`;
- Manuscript `ν` (`G`-hook) appeared inverted under `ω`.
- On Row 1 (`α–μ`), `δ` was also engraved as a closed figure-`8` instead of the manuscript's open-necked teardrop loop.

The unprinted cipher word `Δέσποτα` on the same line independently confirms four of the twelve corrected letters (`σ = S`, `π = ⫫`, `ο = O`, `τ = ⊥`) and would read as gibberish (`δ ε τ φ χ σ α`) under the inverted 1894 print.

## What was happening

Hagios Sabas cod. 207 is an 11th/12th-century parchment Menaion (liturgical calendar for December–February) belonging to the monastic library of Mar Saba near Jerusalem. In the 13th century, paper leaves (ff. 138–142) were added containing pre-festal Triodia for Christmas and Epiphany and a Life of St. Michael the Syncellus of Jerusalem (f. 141v–142r), followed at the foot of f. 142r by 14th-century binding and ownership notes naming hieromonk Gerasimos, Manasses of the Holy Sepulchre, and Nikephoros of Crete. A 13th-century reader or scribe entered the 24-sign secret alphabet across the top margin of f. 142r and tested it immediately to the right with the familiar Byzantine liturgical address `Δέσποτα` ("O Lord / Master").

## Earlier work

Papadopoulos-Kerameus (*Hierosolymitike Bibliotheke* II, 1894, p. 319) catalogued the manuscript and printed the 24-sign alphabet, but inverted the second twelve-letter block (`ν–ω`) and omitted the 7-sign cipher word to the right of `⊙`. Upstream project sweep `research/sweep_2026-12-27_unread_in_print_2` (`key_leads.json`) noted the P-K II p. 319 alphabet without confirming the codex number (`Saba 207`) and tested P-K's printed table unsuccessfully against Paris BnF Grec 2558 f. 42r. No earlier notice of the 180° plate inversion or earlier reading of the marginal word `Δέσποτα` was found.

## Verification

- **Blind second-reader image check (29 Dec 2026, AI agent):** Given only the zoomed full-resolution LoC crops (`00279394136-jo` frame `0158`) and P-K II p. 319, a separate blind AI agent read all 24 manuscript glosses and sign shapes, diagnosed the 180° rotation of the 1894 Row-2 plate across all 12 letters `ν–ω`, and decoded the unprinted 7-sign marginal word as **`δέσποτα`** (`δ ε σ π ο` unambiguous on image alone = **5/7 = 71.4%**; `τ` and `α` at positions 6–7 constrained on the image to cramped `⊥` and a dark pointed `A`-shape and uniquely settled in context by the manuscript key directly above = **7/7 = 100.0%**). No person has checked the reading.
- **Replay (`docs/_replay.py saba207 --check`):** 7 of 7 signs (100.0%), 1 of 1 word exact, 0 unmarked differences.
- **Control (`control.py`):** tested against 20,000 random injective 7-letter assignments scored with `lang/lm.py` (`el-phonetic`). (Exact control line recorded in `profile.json`.)
- **Measured counts:** Image-only unambiguous = **5/7 signs (71.4%)** (`δ ε σ π ο`, 0/1 complete word without context); with constrained-shape contextual resolution of positions 6–7 (`⊥` = `τ`, pointed dark `A` = `α`) = **7/7 signs (100.0%)**, 1/1 word, 0 holes.

## Remaining gaps

- Positions 6–7 (`τ`, `α`) of `Δέσποτα` are cramped/darkly inked (with a small vertical paper crease/flap at sign 7) on the black-and-white 1950 microfilm (`illegible`): a colour scan from the Greek Orthodox Patriarchate in Jerusalem would sharpen the right foot of `⊥` (`τ`) and the inner chevron of `A` (`α`).
- No check by a person (`workable`, left for maintainer/human review).

## Transcription doubts

- Separator immediately after `⊙` (`ω`, Row 2 before L1) - read: punctuation (`\ —`, not cipher signs); checked: image, decode; neither the short slanted stroke nor the horizontal dash matches any sign of the 24-letter table, and both separate the key from the sample word.
- Sign 6 (L1 pos 6, `S19`) - read: `τ` (`⊥`); checked: image, decode; horizontal base bar with an upright rising from right-center (cramped right foot, `┘`-like on the microfilm), matching Row 1 #19 (`⊥`) and uniquely yielding a Greek word (`Δέσποτα`).
- Sign 7 (L1 pos 7, `S01`) - read: `α` (`A`); checked: image, decode; sits across a small vertical paper crease/flap with a pointed `A`/`Λ`-like apex and heavily inked right stroke, matching Row 1 #1 (`A`) and uniquely yielding a Greek word (`Δέσποτα`).

## Escalation

- [x] siblings: checked the rest of f. 142r, f. 142v, and the back board (frames `0158`–`0159`); the lower-margin notes on f. 142r and f. 142v are in ordinary Greek script (already printed by P-K II p. 319). Also tested the corrected 24-sign alphabet against Paris BnF Grec 2558 f. 42r (`btv1b8470442q` view 87): different sign family.
- [x] clear-pages: the 24 Greek letter glosses on f. 142r stand directly above the signs.
- [x] known-keys: key taken directly from the 13th-century manuscript glosses on the same folio.
- [x] print: checked Papadopoulos-Kerameus II (1894), pp. 316–319 on rendered scans; confirmed the 180° plate inversion of Row 2 (`ν–ω`).
- [n/a] key-rebuild: full 24-sign manuscript table transcribed directly in `key.tsv`.
- [x] retry: full-resolution LoC IIIF image (`5802x4147`) downloaded and blind-checked by a second AI reader.
