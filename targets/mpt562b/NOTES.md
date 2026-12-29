# mpt562b: Athens, Metochion cod. 562 (inside front board, part 2): Greek ownership note in 24-letter Atbash

Status: finished (24-letter Greek Atbash applied unchanged to the printed catalogue text; 14/14 letters, 3/3 words; paired with `mpt562a` for part 1 on the same board in Byzantine numeral reversal).

National Library of Greece (ΕΒΕ), Athens, Metochion of the Holy Sepulchre cod. 562 (ΜΠΤ 562; 17th century, Theophilos Korydaleus's *Logic*), inside front board, second half after the dash. Printed unread by Athanasios Papadopoulos-Kerameus, *Ἱεροσολυμιτικὴ Βιβλιοθήκη* V (St. Petersburg, 1915), p. 119 (verified on Archive.org `pk5.pdf` p. 129).

## How the cipher works

24-letter Greek Atbash (`α↔ω, β↔ψ, ..., μ↔ν`). In the 1915 print, all 14 letters carry continuous overbars (`μ̅ε̅μ̅φ̅υ̅ω̅ρ̅ω̅μ̅ω̅η̅π̅κ̅ε̅`), written without spaces:

- `μ ε μ` -> `ν υ ν` (**νῦν**, "now")
- `φ υ` -> `δ ε` (**δέ**, "and / but")
- `ω ρ ω μ ω η π κ ε` -> `α θ α ν α σ ι ο υ` (**Ἀθανασίου**, "of Athanasios")

This continues the immediately preceding ownership note of Elias (`mpt562a`, in Byzantine numeral reversal: *καὶ τόδε Ἠλίου*, "And this too [was] Elias's") to form the classic Greek ex-libris couplet *"καὶ τόδε Ἠλίου — νῦν δὲ Ἀθανασίου"*.

## What was happening

A second 17th-century owner, Athanasios, acquired the manuscript of Korydaleus's *Logic* from Elias and appended his own enciphered ownership continuation after Elias's numeral-cipher note (`mpt562a`), switching from the 27-character numeral reversal to 24-letter Atbash (the same alphabet used in `taphos415`).

## Earlier work

Papadopoulos-Kerameus (1915, p. 119) printed the 14 overbarred letters unread. No prior reading was found in upstream `targets/`, `research/`, DECODE, or web searches.

## Verification

- **Replay (`docs/_replay.py mpt562b --check`):** 14 of 14 letters (100%), 3 of 3 words exact, 0 unmarked differences.
- **Control (`control.py`):** 20,000 random 24-letter involutions scored with `lang/lm.py` (`el-phonetic`): key -2.557/letter vs 20,000 random 24-letter involutions (median -7.840, best -2.348, 2/20,000 at or above, p = 0.00015).
- **Print witness:** verified on the rendered Archive.org scan of P-K V (1915), p. 119. The manuscript board in Athens has not yet been seen.

## Remaining gaps

- Original inside front board image of NLG Athens ΜΠΤ 562 not yet inspected — blocker: `needs-physical-access`.

## Transcription doubts

- None in the printed text (`μ̅ε̅μ̅φ̅υ̅ω̅ρ̅ω̅μ̅ω̅η̅π̅κ̅ε̅` is clearly printed in P-K V, p. 119; word breaks added by us).

## Escalation

- [x] siblings: paired with `mpt562a` (part 1 on the same board, Byzantine numeral reversal) and `taphos415` (same 24-letter Atbash key).
- [n/a] clear-pages: ownership inscription on inside front board; no clear copy printed.
- [x] known-keys: 24-letter Greek Atbash fits 14/14 letters unchanged.
- [x] print: verified P-K V (1915) p. 119 scan; no prior reading found.
- [n/a] key-rebuild: standard published system.
- [x] retry: verified letter by letter on the rendered P-K V p. 119 scan.
