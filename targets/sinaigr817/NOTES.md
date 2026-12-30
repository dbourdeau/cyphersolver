# sinaigr817: Sinai, St. Catherine's Monastery, gr. 817, f. 210r (added note in a 1258 Oktoechos): monastic address in Byzantine 9+9+9 cipher

Status: finished (27-letter Byzantine 9+9+9 cipher with μ left unchanged; 47/47 letters decoded mechanically = 100.0%, 10/10 words, 0 holes; 43/47 = 91.5% unambiguous on the image alone).

Sinai, St. Catherine's Monastery, gr. 817 (Oktoechos-Parakletike copied on Mount Sinai by Deacon Arsenios on 13 August 1258 AD, with a bilingual Greek-Arabic colophon on f. 209v), added cryptographic address on the facing back flyleaf (f. 210r). Microfilmed in 1950 for the Library of Congress (`https://www.loc.gov/item/00271074499-ms/`, frame `0213`, public domain). Described by Viktor Gardthausen, *Catalogus codicum graecorum Sinaiticorum* (Oxford, 1886), p. 177 ("In fine additae sunt preces cryptographice scr. quae incipiunt: Ἀδελφοὶ καὶ πατέρες, κ.τ.λ.").

## How the cipher works

Standard 27-letter Byzantine 9+9+9 reciprocal substitution (Gardthausen, *Griechische Palaeographie* II, 1913, pp. 301-304) with one local quirk: the scribe leaves `μ` unenciphered (`μ -> μ`) in `μθω` (`μας`), alongside the standard fixed letters `ε`, `ν`, and `φ`:

- Units: `α↔θ, γ↔ζ, δ↔ϛ, ε↔ε`
- Tens: `ι↔ϟ, κ↔π, λ↔ο, μ↔μ, ν↔ν`
- Hundreds: `ρ↔ϡ, σ↔ω, τ↔ψ, φ↔φ`

The spelling is phonetic post-Byzantine vernacular Greek (`πατέραις` for `πατέρες`, `εἰ` for `οἱ`, `γεδικεί` for `ἐδικοί` / `δικοί` with intervocalic glide `γ`, `παλαιεί` for `παλαιοί`, `ναιεί` for `νέοι`).

Line-by-line decoding:

- Line 1: `θ ϛ ε ο φ λ ϟ` -> **`ἀδελφοί`**; `π θ ϟ` -> **`καί`**; `κ θ ψ ε ϡ θ ϟ ω` -> **`πατέραις`** (`πατέρες`); `ε ϟ` -> **`εἰ`** (`οἱ`); `ζ ε ϛ ϟ π ε ϟ` -> **`γεδικεί`** (`γεδικοί` / `ἐδικοί`)
- Line 2: `μ θ ω` -> **`μας`**; `ε ϟ` -> **`εἰ`** (`οἱ`); `κ θ ο θ ϟ ε ϟ` -> **`παλαιεί`** (`παλαιοί`); `π θ ϟ` -> **`καί`**; `ν θ ϟ ε ϟ` -> **`ναιεί`** (`νέοι`)

Immediately after the cipher on Line 2 and continuing onto Line 3, the same hand wrote the first eight words in plain Greek: `ἀδελφοὶ καὶ πατέρες οἱ δυκί μας οἱ παλαιοί`, omitting the final two enciphered words `καὶ νέοι` ("and young").

## What was happening

Sinai gr. 817 is a dated 13th-century Oktoechos written on Mount Sinai by Deacon Arsenios in August 1258 (AM 6766), attested by both Greek and Arabic colophons on f. 209v. On the facing flyleaf (f. 210r), alongside later monastic pen trials and the common scribal colophon couplet `ὥσπερ ξένοι χαίρουσιν ἰδεῖν πατρίδα...`, a post-Byzantine reader (15th-16th century) entered a two-line monastic greeting in Byzantine 9+9+9 cipher: "Brothers and fathers, our own, the old and the young", then copied the first eight words out again in plain script right beside it.

## Earlier work

Gardthausen (*Catalogus codicum graecorum Sinaiticorum*, 1886, p. 177) noted the cryptographic addition and quoted only the opening three words ("Ἀδελφοὶ καὶ πατέρες, κ.τ.λ."), without transcribing the ciphertext or printing the remainder of the phrase (including the vernacular `οἱ γεδικοί μας οἱ παλαιοί` and the cipher-only ending `καὶ νέοι`). Vogel and Gardthausen (1909) and Benešević (1911) record only the 1258 colophon of Deacon Arsenios. No earlier full transcription or reading of the ciphertext was found.

## Verification

- **Blind second-reader image check (29 Dec 2026, separate AI agent):** Given only the zoomed full-resolution crop of f. 210r (`00271074499-ms`, frame `0213`) with no key or solution, a separate blind AI agent transcribed all 47 cipher letters, blindly matching the squared stigma (`ϛ`) in both `ἀδελφοί` (L1 pos 2) and `γεδικεί` (L1 pos 23), confirming the unmistakable two-humped `μ` in `μθω` (`μας`) versus the narrow straight-legged `ν` in `νθϟεϟ` (`νέοι`), and confirming the tailed koppa (`ϟ`) across all 12 occurrences. No person has checked the reading.
- **Replay (`docs/_replay.py sinaigr817 --check`):** 47 of 47 cipher letters (100.0%), 10 of 10 words exact, 0 unmarked differences.
- **Control (`control.py`):** 20,000 random injective letter assignments scored with `lang/lm.py` (`el-phonetic`): key `-1.799`/char vs. random mean `-7.652` (sd `1.454`, median `-7.730`, best `-3.299`, `z = +4.02`, 0/20,000 at or above, `p < 0.0001`).
- **Measured counts:** Main count: **47 of 47 cipher letters (100.0%)**, 10 of 10 words, 0 holes. Image-only unambiguous count (excluding 4 cramped/stained letters where the blind pass listed multi-shape shortlists: L1 pos 23 stained `ϛ`, L1 pos 15 `ϡ`, L2 pos 6 `κ`, and L2 pos 16 `ν`): **43 of 47 letters (91.5%)**.

## Remaining gaps

- No check by a person — blocker: `workable` (transcribed and blind-checked by two separate AI agent sessions from the full-resolution Library of Congress microfilm; left for human/maintainer review).

## Transcription doubts

- L1 pos 2 and pos 23 (`[ϙ/σ/π/τ]`) - read: `ϛ` (square-topped stigma = `δ`), yielding `ἀδελφοί` and `γεδικεί`; checked: enlarged image, blind transcription, decode; both occurrences share the exact same flat-topped, left-bellied, right-stemmed glyph (pos 23 sits in a dark stain whose contour matches pos 2).
- L1 pos 15 (`[π/η/ϡ]`) - read: `ϡ` (sampi = `ρ`), yielding `πατέραις`; checked: enlarged image, blind transcription, decode; drawn as a flat-topped two-legged arch with an elongated left leg, matching post-Byzantine sampi forms.
- L2 pos 6 (`[κ/μ/ν/η]̀`) - read: `κ` (`π`), yielding `παλαιεί` (`παλαιοί`); checked: enlarged image, blind transcription, decode; matches `κ` in L1 pos 11 (`πατέραις`) and plain `καὶ` on the same line.
- L2 pos 16 (`[ν/μ/η/κ]`) - read: `ν` (`ν`), yielding `ναιεί` (`νέοι`); checked: enlarged image, blind transcription, decode; clearly narrower and straighter-legged than the wide two-humped `μ` at L2 pos 1 (`μας`), completing the standard monastic pair `παλαιοὶ καὶ νέοι` ("old and young").

## Escalation

- [x] siblings: inspected ff. 209r-210v and back board (frames `0212`-`0214`); the other notes are Arsenios's 1258 Greek-Arabic colophon, an Arabic waqf note, a second Arabic reader's note, and the plain Greek scribal verse `ὥσπερ ξένοι χαίρουσιν...`.
- [x] clear-pages: the first eight words follow immediately in plain Greek on Lines 2-3 (`ἀδελφοὶ καὶ πατέρες οἱ δυκί μας οἱ παλαιοί`), confirming the opening words while omitting the final cipher-only pair `καὶ νέοι`.
- [x] known-keys: standard 27-letter Byzantine 9+9+9 key (with `μ` unchanged) fits 47 of 47 letters.
- [x] print: checked Gardthausen (1886, p. 177), Vogel and Gardthausen (1909), Benešević (1911), and web searches; only the first three words were ever printed.
- [n/a] key-rebuild: standard published Byzantine 9+9+9 key with one fixed letter (`μ -> μ`).
- [x] retry: full-resolution Library of Congress IIIF image downloaded and verified blindly by a separate AI transcriber.
