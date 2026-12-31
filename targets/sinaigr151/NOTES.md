# sinaigr151: Sinai, St. Catherine's Monastery, gr. 151, f. 253v (11th century): Four Gospels colophon of Georgios in Byzantine 9+9+9 cipher with on-leaf key sequence

Status: already solved (prior Greek reading printed in Gardthausen 1886, p. 33, with print error `ταπεινοῦ (sic)` -> `ταπεινῷ`; 11th-century Byzantine 9+9+9 colophon verified from full-resolution microfilm; 8 of 8 cipher words read = 100.0%, 0 holes; 39/39 cipher letters decoded = 100.0%, 34/39 = 87.2% unambiguous on the image alone before blind-shortlist resolution [32/39 = 82.1% if circumflexed σ/ο is also excluded]; adds the first full-resolution ciphertext transcription, corrects `ταπεινοῦ (sic)` -> `ταπεινῷ`, and transcribes the unprinted 24-sign medieval key sequence on the same leaf).

Sinai, St. Catherine's Monastery, gr. 151 (Four Gospels / Tetraevangelion, Gregory-Aland 1188, parchment, 19.5 x 15 cm, 11th century), f. 253v, directly following the explicit of the Gospel of John (`Jn 21:25`, `χωρῆσαι τὰ γραφόμενα βιβλία ἀμήν`) and a plain-Greek doxology (`Δόξα σοι ὁ Θεὸς ὁ δοὺς πέρας τοῦ τοιούτου βιβλίου...`). Microfilmed in 1950 for the Library of Congress (`https://www.loc.gov/item/00271078201-ms/`, frame `0260`, public domain). Catalogued by Viktor Gardthausen, *Catalogus codicum graecorum Sinaiticorum* (Oxford, 1886), p. 33, and Marie Vogel and Viktor Gardthausen, *Die griechischen Schreiber des Mittelalters und der Renaissance* (Leipzig, 1909), p. 87.

## How the cipher works

Standard 27-letter Byzantine 9+9+9 reciprocal numeral substitution (Gardthausen, *Griechische Palaeographie* II, 1913, pp. 301-304), pairing the nine units, nine tens, and nine hundreds around their fixed centers (`ε`, `ν`, `φ`):

- Units: `α↔θ, β↔η, γ↔ζ, δ↔ϛ, ε↔ε`
- Tens: `ι↔ϟ, κ↔π, λ↔ο, μ↔ξ, ν↔ν`
- Hundreds: `ρ↔ϡ, σ↔ω, τ↔ψ, υ↔χ, φ↔φ`

Directly beneath the two-line cipher colophon on f. 253v, a medieval hand wrote the 24-sign cipher sequence in exact alphabetical order of the 24 ordinary Greek letters (`α β γ δ ε ζ η θ | ι κ λ μ ν ξ ο π | ρ σ τ υ φ χ ψ ω`):

`θ η ζ ϛ ε γ β α ϟ π ο ξ ν μ λ κ ϡ ω ψ χ / φ υ τ σ`

Each sign maps 1-to-1 to the standard 9+9+9 involution (verified by `derive_key.py --check`). The colophon itself is written in *scriptio continua* (no ink word spaces) after an initial cross `+`, with Greek breathings and accents placed over the cipher letters corresponding to plaintext vowels.

Line-by-line decoding:

- Line 1 (`20` signs): `π χ ϡ ϟ ε` -> **`Κύριε`** ("Lord"); `η λ β α ε ϟ` -> **`βοήθει`** ("help"); `ψ σ` -> **`τῷ`** ("the"); `ε χ ψ ε ο ε ω` -> **`εὐτελές`** ("humble", vernacular/indeclinable form for `εὐτελεῖ`, confirmed verbatim by the clear gloss below)
- Line 2 (`19` signs): `ψ σ` -> **`τῷ`** ("the"); `π θ ϟ` -> **`καί`** ("and"); `ψ θ κ ε ϟ ν σ` -> **`ταπεινῷ`** ("lowly" — clearly `σ = ω`, correcting Gardthausen's `ταπεινοῦ (sic)`); `ζ ε σ ϡ ζ ϟ σ` -> **`Γεωργίῳ`** ("Georgios")

## What was happening

At the end of an 11th-century parchment Tetraevangelion preserved at St. Catherine's Monastery on Mount Sinai, the scribe Georgios (Vogel and Gardthausen 1909, p. 87) added a traditional two-line Byzantine prayer formula (`Κύριε βοήθει τῷ εὐτελεῖ τῷ καὶ ταπεινῷ Γεωργίῳ`) in the 9+9+9 numeral cipher immediately after the Gospel of John and before the lectionary pericope tables (ff. 254r ff.). A medieval reader supplied the 24-sign cipher alphabet directly beneath the colophon, and a later reader added plain-Greek transcriptions both in the left margin (pencil Arabic numeral values `80. 400. 100. 10 / 5 2 70 8 9 / 10` above `κυριε βοηθει τω ευτελεω τω καὶ ταπεινω γεωργι`, beneath an earlier abbreviated ink note `κυριε βοηθ(ει)`) and along the foot of f. 253v (`κύριε βοήθι τῶ εὐτελες τῶ καὶ ταπινῶ γεωργίω`).

## Earlier work

Viktor Gardthausen (*Catalogus codicum graecorum Sinaiticorum*, 1886, p. 33) published a decoded reading without printing any ciphertext glyphs or mentioning the 24-sign key table or the clear glosses: *"Subscriptum est cryptographice: κύριε, βοήθει τῷ εὐτελες (sic) τῷ καὶ ταπεινοῦ (sic) γεωργίω."* Vogel and Gardthausen (1909, p. 87) entered Georgios under 11th-12th century scribes from that notice. Our full-resolution microfilm check establishes the exact 39-letter ciphertext, recovers the unprinted 24-sign medieval key sequence on f. 253v, and corrects Gardthausen's print error `ταπεινοῦ (sic)` to **`ταπεινῷ`** (`ψ θ κ ε ϟ ν σ`, confirmed by the bottom clear gloss `ταπινῶ`).

## Verification

- **Blind paleographical audit (29 Dec 2026, separate AI agent):** A blind transcriber inspected cropped full-resolution ink strips (cropped to exclude both the left-margin and foot clear glosses) with no key or reading. It recovered all 39 colophon signs (20 + 19) and all 24 key-table signs (20 + 4), flagging sinuous koppa (`ϟ` in `κυριε` and `ταπεινω`), closed-bottom pi (`ϖ` in `και`), initial `[ψ/+]` on Line 2, and cursive `ζ` in `γεωργιω`.
- **Key derivation (`derive_key.py --check`):** Rebuilds all 27 pairs from the Byzantine 9+9+9 involution rule and cross-checks all 24 entries against the f. 253v key sequence.
- **Replay (`docs/_replay.py sinaigr151 --check`):** Reproduces with 0 unmarked differences (`words 8`: 8 exact [100.0%], 0 marked, 0 unmarked, 0 unread; `units 36`: 36 exact [100.0%]).
- **Control (`control.py`):** 20,000 random injective letter assignments scored with `lang/lm.py` (`el-phonetic`, unspaced *scriptio continua*): key **`-3.024`/char** vs. random mean **`-8.479`** (sd `1.087`, median `-8.492`, best `-4.319`, **`z = +5.02`**, **0 of 20,000** at or above, `p < 0.0001`).
- **Measured counts:** **8 of 8 cipher words (`100.0%`, 0 holes)**; **39 of 39 alphabetical cipher tokens (`100.0%`)** across **17** distinct Greek cipher signs; **34 of 39 (`87.2%`)** unambiguous on the image alone (or **32 of 39 = 82.1%** if the two circumflexed `[σ/ο]` signs in L1 pos 13 and L2 pos 12 are also counted conservatively).

## Remaining gaps

- No check by a person — blocker: `workable` (transcribed and blind-audited by separate AI agent sessions from the full-resolution microfilm; left for human/maintainer review).

## Transcription doubts

- Sinuous koppa (`[ζ/ξ]` in L1 pos 4 `πχϡ[ϟ]ε` and L2 pos 10 `ψθκε[ϟ]νσ`) - read: `ϟ` (`ι`), yielding `Κύριε` and `ταπεινῷ`; checked: enlarged image, blind transcription, decode, on-leaf clear gloss; the scribe uses a sinuous S-shaped koppa allograph medially and a hooked arched koppa in L1 pos 11, L2 pos 5, L2 pos 18, and the key table.
- L2 pos 1 (`[ψ/+]σ`) - read: `ψ` (`τ`), yielding `τῷ`; checked: enlarged image, blind transcription, decode, on-leaf clear gloss; aligned directly beneath Line 1's `π` (not Line 1's projecting margin cross `+`) and required by `τῷ καὶ ταπεινῷ`.
- L2 pos 3 (`[ω/π]θϟ`) - read: `π` (`κ`), yielding `καί`; checked: enlarged image, blind transcription, decode, on-leaf clear gloss; standard 11th-century Byzantine closed-bottom minuscule pi (`ϖ`).
- L2 pos 13 & 17 (`[ζ/ξ/ϛ]εσϡ[ζ/ξ]ϟσ`) - read: `ζ` (`γ`), yielding `Γεωργίῳ`; checked: enlarged image, blind transcription, decode, on-leaf clear gloss; tall curved Byzantine minuscule zeta (`ζ`).
- L1 pos 13 & L2 pos 12 (`ψ[σ/ο]̂`, `ν[σ/ο]̂`) - read: `σ` (`ω`), yielding `τῷ` and `ταπεινῷ`; checked: enlarged image, blind transcription, decode, on-leaf clear gloss; both show the flat top-right lip of minuscule `σ` beneath the circumflex.
- Key table pos 4 (`[σ/δ]`) - read: `ϛ` (`δ`), fourth sign of `θ η ζ ϛ ε γ β α`; checked: enlarged image, blind transcription, decode, 9+9+9 key derivation; standard 11th-century round-bellied flat-topped stigma.

## Escalation

- [x] siblings: inspected surrounding spreads (frames `0256`, `0260`, `0264`); f. 254r begins the plain-Greek lectionary pericope tables and no other enciphered passage appears on the adjacent leaves.
- [x] clear-pages: documented both later plain-Greek glosses on f. 253v (left margin and foot) and the medieval 24-sign key sequence directly below the colophon.
- [x] known-keys: standard 27-letter Byzantine 9+9+9 reciprocal key matches the on-leaf 24-sign key sequence and decodes 39/39 letters verbatim.
- [x] print: checked Gardthausen (1886, p. 33) and Vogel and Gardthausen (1909, p. 87); credited Gardthausen's prior reading and corrected his misprint `ταπεινοῦ (sic)` to `ταπεινῷ`.
- [x] key-rebuild: `derive_key.py --check` rebuilds all 27 entries from the 9+9+9 involution and cross-checks all 24 signs of the f. 253v key table.
- [x] retry: full-resolution Library of Congress IIIF scan (`4227x2830`) transcribed and verified by a separate blind AI paleographical audit on cropped ink images.
