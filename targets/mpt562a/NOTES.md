# mpt562a: Athens, Metochion cod. 562 (inside front board, part 1): Greek ownership note in the Byzantine numeral cipher

Status: finished (Byzantine 9+9+9 numeral reversal applied unchanged to the printed catalogue text; 12/12 letters, 3/3 words; paired with `mpt562b` for part 2 on the same board in 24-letter Atbash).

National Library of Greece (ΕΒΕ), Athens, Metochion of the Holy Sepulchre cod. 562 (ΜΠΤ 562; 17th century, Theophilos Korydaleus's *Logic*), inside front board. Printed unread by Athanasios Papadopoulos-Kerameus, *Ἱεροσολυμιτικὴ Βιβλιοθήκη* V (St. Petersburg, 1915), p. 119 (verified on Archive.org `pk5.pdf` p. 129).

## How the cipher works

The classic Byzantine 9+9+9 numeral-reversal cipher (Gardthausen, *Griechische Palaeographie* II, 1913, pp. 301–304): units 1–9 (`α↔θ, β↔η, γ↔ζ, δ↔ϛ, ε↔ε`), tens 10–90 (`ι↔ϙ, κ↔π, λ↔ο, μ↔ξ, ν↔ν`), and hundreds 100–900 (`ρ↔ϡ, σ↔ω, τ↔ψ, υ↔χ, φ↔φ`). In the 1915 print (`«πθ ϡψλςεβο ϡλχ: —»`), the 17th-century curved-pi koppa (`ϙ = 90`) is set with the same curved-pi punch used for sampi (`ϡ`), and the typesetter's spaces fall before each koppa rather than at word boundaries; restoring koppa and standard word spacing gives:

- `π θ ϙ` -> `κ α ι` (**καί**, "and")
- `ψ λ ϛ ε` -> `τ ο δ ε` (**τόδε**, "this [book]")
- `β ο ϙ λ χ` -> `η λ ι ο υ` (**Ἠλίου**, "of Elias")

Part 2 on the same board (`μ̅ε̅μ̅φ̅υ̅ω̅ρ̅ω̅μ̅ω̅η̅π̅κ̅ε̅` = **νῦν δὲ Ἀθανασίου**, "and now of Athanasios") uses a different key (24-letter Greek Atbash) and is packaged separately as `mpt562b` (one folder per key).

## What was happening

In a 17th-century manuscript copy of Theophilos Korydaleus's *Logic* (a core textbook of post-Byzantine Greek Aristotelianism), an owner named Elias wrote a standard Greek book-ownership formula ("And this too is Elias's") in the Byzantine numeral cipher inside the front cover. A later owner named Athanasios added the continuation ("and now Athanasios's") immediately after the dash in 24-letter Atbash (`mpt562b`).

## Earlier work

Papadopoulos-Kerameus (1915, p. 119) printed both cryptograms unread. No mention was found in upstream `targets/`, `research/`, DECODE, or web searches.

## Verification

- **Replay (`docs/_replay.py mpt562a --check`):** 12 of 12 letters (100%), 3 of 3 words exact, 0 unmarked differences.
- **Control (`control.py`):** 20,000 random 27-letter numeral-style involutions scored with `lang/lm.py` (`el-phonetic`): key -3.583/letter vs 20,000 random 27-letter numeral-style involutions (median -7.118, best -2.222, 173/20,000 at or above, p = 0.0087).
- **Print witness:** verified on the rendered Archive.org scan of P-K V (1915), p. 119. The manuscript board in Athens (NLG ΜΠΤ 562) has not yet been seen.

## Remaining gaps

- Original inside front board image of NLG Athens ΜΠΤ 562 not yet inspected — blocker: `needs-physical-access` (National Library of Greece digitization or scan order would confirm the curved koppa glyph directly).

## Transcription doubts

- `ϙ` (two places: positions 3 and 10) — read: koppa (`ϙ`), so `ι`; checked: P-K V p. 119 printed scan, decode; the 1915 printer used the curved-pi punch (`ϡ`) for the 17th-century manuscript koppa (`ϙ`), a well-known Byzantine/post-Byzantine paleographic identity (cf. Gardthausen II p. 302). With sampi (`ϡ -> ρ`) both words fail (`καρ`, `ηλρου`); with koppa (`ϙ -> ι`) both give standard Greek `καὶ τόδε Ἠλίου`.
- `ϛ` (position 6) — read: stigma (`ϛ`), so `δ`; checked: P-K V p. 119 printed scan, decode; printed as final sigma `ς`, the standard 19th/20th-century typographic substitute for stigma.

## Escalation

- [x] siblings: paired with `mpt562b` (part 2 on the same board, 24-letter Atbash) and `taphos415` (same P-K catalogue sweep).
- [n/a] clear-pages: ownership inscription on inside front board; no clear copy printed.
- [x] known-keys: classic Byzantine 9+9+9 numeral reversal fits 12/12 letters unchanged.
- [x] print: verified P-K V (1915) p. 119 scan; no prior reading found.
- [n/a] key-rebuild: standard published system.
- [x] retry: verified letter by letter on the rendered P-K V p. 119 scan.
