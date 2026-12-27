# `barocci122` — Byzantine Greek 180°-Inverted Marginal Note (Bodleian Library, MS. Barocci 122, f. 22v, `#3706`)

Status: **read in part**. The continuous Greek has 16 unmarked words in 24 proposed slots (0.6667). Join γαμ|βρὸς across the break. Count the dating group once, the minimum discernible extent, and each bracketed word once. Eight slots remain uncertain. The unattached marks after the month and the raised group have no established word value.

## Summary

The writer says he entered as a bridegroom or son-in-law. The [note](https://iiif.bodleian.ox.ac.uk/iiif/image/62934912-6c78-47ce-8881-44dd65bed12e/700,5850,4000,1050/full/0/default.png) sits below the commentary on the Psalms. The subscription on f. 223v dates the book to 1279/80. The writer of the addition is unidentified.

Read left to right, turning many letter bodies through 180°. Gamma, pi, rho, lunate sigma and tau show this clearly. A dotted cluster gives η and an interior dot distinguishes ω from υ. The kappa looks upright. Accents and breathings stay above the line. [Gardthausen, vol. 2, fig. 72](https://archive.org/details/griechischepalae02gard/page/306/mode/1up) shows partial parallels, including a dotted curve for epsilon in the Laurentian alphabet. Neither row supplies the complete key.

The native 600-DPI crop supports these readings.

1. **L1 end + L2 start (`γαμ|βρὸς εἰς [τὸ]`):** The final three glyphs of L1 (`⌟ α μ` with a hyphenation tick) join L2's opening four signs (`β ρ ο ɔ` with grave accent) to spell **`γαμβρὸς`** ("son-in-law / bridegroom"), followed by **`εἰς`** and transposed **`ο⊥ˋ`** (emended to **`[τὸ]`**).
2. **L2 pre-`βαπτισμένου` (`τοῦ βεβαπτισμένου`):** The two signs before `βαπτισμένου` are a faint `β` plus dotted square `ε` (identical to `ε` in `ἔτους`, `εἰς`, and `ἑσπέρ[α]`), yielding **`τοῦ Θεολόγου τοῦ βεβαπτισμένου`**. Θεολόγου may be a name or a title, and βεβαπτισμένου a participle or byname. The letters alone cannot identify a family.

3. **L2 binding fold (`ὀσπ[...]`):** The three signs at the right margin read **`ο σ π`** with a smooth breathing over `ο` and an abbreviation/continuation tick at the gutter (`2.37–2.40`). Neuter accusative singular after `εἰς [τὸ]` points to **`ὀσπ[ίτιον?]`** (or vernacular `ὀσπ[ίτιν?]`, "house", *LBG* p. 1156), matching Byzantine marriage-entry phrasing combining `γαμβρός` and `ὀσπίτιον` (e.g., Jerusalem Patr. 602, f. 290).
4. **L3 weekday (`ἡμέρᾳ πέμπ[τ]ῃ τοῦ ἁγίου Κορνηλίου`):** At 600-DPI lossless zoom, `ΠΕΜΠ` is followed by a compressed oblique stroke (`[τ]`), a five-dot quincunx `η`, and a **superscript inverted `τ` (`⊥`) directly over `ο`** + `υ` = `τοῦ`. This removes the ungrammatical `πέμπτου` division from the earlier pass and yields grammatical dative `ἡμέρᾳ πέμπ[τ]ῃ` ("on Thursday") + `τοῦ ἁγίου Κορνηλίου`.

## Internal check

The first transcription and key were saved locally before the recorded decode. There was no public freeze. The initial table gave `αγιουκορνχιου` and `γεπερατυγχακουεα`. K and X were predicted by shape. With doubtful signs and punctuation as boundaries, the 16-value table scores +3.50 standard deviations above random keys on 25 four-letter windows (3 of 10,000 at least as good). Restricting the table to the 14 labels seen on lines 1–2 leaves only 14 windows (+1.94, 291 of 10,000).

The completed collation uses all four lines. For a retrospective language check, split at numerals, line ends and unknown signs. Retain οτ and τωγχάνουσα and leave the gap in πέμπ[τ]ῃ open. On 119 mapped lexical letters the order-4 and order-5 random-key scores are +10.48 and +9.44 (95 and 87 windows). None of 10,000 shuffles per test reaches the observed score under random reassignment, permutation of letter classes or shuffling inside runs. No exchange of two of the 19 used lexical labels improves either score (171 pairs). Masking the proposed values at 3.06, 4.06 and 4.13 still gives +9.83 at order 4. The test measures overall language fit.

The Byzantine model uses 3,671,257 Greek letters from the Alexiad, Zonaras, Evagrius, Agathias and Catenae in Matthaeum in [First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/tree/ed91552c52530c8f5a3ddf2dd767e899372a804c). Greek letters were lowercased, accents dropped and final sigma folded to sigma. The comparison uses mean conditional log probabilities with 0.05 smoothing over 24 letters and seed 314159. [MorphGNT SBLGNT](https://github.com/morphgnt/sblgnt/tree/aaed91e57c8e4a8dc9a2383e129ca5e75fe6393d), Matthew through Acts, gives +9.70 and +10.80 on the same runs.

Codex recorded a separate internal reading before comparing texts. Its brief disclosed the proposed system, two values, saint and date. The two readings agree on ΓΑΜ|ΒΡΟΣ, ΒΕΒΑΠΤΙΣΜΕΝΟΥ and ΟΣΠ. They differ in confidence about individual forms. The Codex comparison prompted the correction to literal omega at 4.08.

An earlier collation proposed reading 4.06 as α turned 180° relative to [4.17](https://iiif.bodleian.ox.ac.uk/iiif/image/62934912-6c78-47ce-8881-44dd65bed12e/3853,6592,123,135/full/0/default.jpg) (kept as `R` in frozen `transcription_f22v.txt`), noting an unusual stem projection and wider splay; template matching favored λ, and a non-blind check that named the alpha hypothesis called 4.06 only a probable reversed α (temporarily raising the count from 16 to 17 of 24).

On 24 Dec 2026, a truly blind two-pass internal visual check (4/4 high-confidence controls, including α at 4.17 and λ at 2.16) returned `?` (low confidence; flaked interior crotch and single bottom stem), so `ἑσπέρ[α]` is bracketed as a hole pending human visual inspection (leaving frozen `transcription_f22v.txt` untouched, as with 3.06 and 4.13) and the count returns to **16 of 24 words (0.6667)**. No human sign check is claimed.

## Calendar and historical consistency

The [commemoration of St Cornelius](https://www.oca.org/saints/troparia/2026/09/13/102594-hieromartyr-cornelius-the-centurion) fits 13 September every year. With the September year start, [AM 6800, indiction 5?] gives [1291?] and reading Ε as the units digit gives [AM 6805, 1296?]. Both give a Julian Thursday on 13 September. The first is the only Thursday with indiction 5 in 1250–1550, but this interval is arbitrary and the combination recurs in 1576. Neither proposal explains the faint last group. The possible age [14?] rests on faded strokes.

## Second copy (issue #4068, 25 Dec 2026)

The last line and the end of the line above were copied again as shapes, without sound values, before this folder was opened. The shapes correspond to the transcription sign for sign, with these limits: the last α of line 4 was cut off in the copyist's crop and seen only afterwards, one γ got the label of a τ by a slip, and ε had two labels. Sign 4.06 got a label of its own, apart from the other α, so the bracket on ἑσπέρ[α] stays. The calendar statements were computed again and hold. The sound values were not derived anew.

Copy and check: Brice Dudout, with Claude agents. No person has checked the signs.

## Transcription doubts

- L1 after Σεπτεβρίῳ (1.15–16 and raised group) — read: ·/ ν-like fork and a small barred group, unresolved. Checked: image, decode, transcription. The fork might be a final stroke or ν. The marks have no certain attachment.

- L1 year, slanted `τ`-stroke, `Ε̄`, and faded post-`Ε̄` trace (`1.25–1.31`) — read: `[͵ϛτ?ω^(ου)? ε̄? η̄?]` (possibly AM 6800, indiction 5 = 1291 AD, or AM 6805 = 1296 AD). Checked: image, decode, transcription. The slanted `τ` (`1.26`, identical in form to superscript `⊥` in L3 `τοῦ`) cannot denote `300` before `ω = 800`; it may be a `στ` ligature for `6000` (Gardthausen II, p. 367) or an ordinal genitive ending `-τ(οῦ)` parallel to `͵ϛ^(ου) ω^(ου)` on f. 5v. At `1.31`, 600-DPI imaging reveals a flaked golden-brown five-dot quincunx under a macron (`η̄?`, confirmed not to be show-through from the blank lower margin of f. 22r) whose role is unresolved.
- L2 transposed article (`2.08–2.09`) — read: `[τὸ]` (manuscript literally writes `ο⊥ˋ`, i.e., `οτ` with grave accent). Checked: image, decode, transcription. Emended in brackets; likely an inversion error on a two-letter word (`ΤΟ` rotated as a block yields `⊥Ο`/`Ο⊥`).
- L2 pre-`βαπτισμένου` (`2.24–2.25`) — read: `βε` (`βεβαπτισμένου`). Checked: image, decode, transcription. The `β` has flaked golden-brown ink (identical flaking to `1.25` `ϛ` and `3.10–3.11` `ιδ`), while `2.25` is a clear dotted square `ε` matching `1.20`, `2.05`, and `4.01`; the internal readings agree on βε, with different confidence in β.
- L2 binding-fold noun (`2.37–2.40`) — read: `ὀσπ[...]` (tentatively `ὀσπ[ίτιον?]`). Checked: image, decode, transcription. Smooth breathing over `ο`, plain lunate `σ` (no middle dot), inverted `π`, and an abbreviation/continuation tick tight against the gutter; the ending is lost or abbreviated and stays bracketed as a hole.
- L3 (3.06) — read: χρόν[ω]ν. Checked: image, decode, transcription. The divided triangle differs from the dotted arch at 3.08 and has no repeat.
- L4 (4.06) — read: ἑσπέρ[α] (`?`). Checked: image, decode; blind single-sign check (4/4 high-confidence controls, including α at 4.17 and λ) returned `?` (low confidence; single-footed upward trident). Withdrawn from unmarked count pending human inspection.
- L3 age numeral (`3.10–3.11`) — read: `[ιδ̄?]` (14?). Checked: image, decode, transcription. The trema (`¨`) and numeral bar (`¯`) retain dark ink while the lower strokes of `ι` and hollow-triangle `δ` flaked to golden-brown ink (`P5 RGB (105,86,60)`); `δ` has no second occurrence in the note, so the numeral stays bracketed.
- L3 weekday (`3.18–3.25`) — read: `πέμπ[τ]ῃ τοῦ`. Checked: image, decode, transcription. Native 600-DPI lossless zoom separates the compressed oblique stroke (`[τ]`), the five-dot quincunx `η`, and the superscript inverted `⊥` directly over `ο` (`τοῦ`); `[τ]` remains compressed and bracketed as a hole.
- L4 (4.08 and 4.13) — read: `τ[υ]γχά[ν]ουσα`. Checked: image, decode, transcription. The dot inside 4.08 gives literal ω. Reading υ requires an emendation. The fork at 4.13 has an extra leg compared with ν at 2.34.

## Remaining gaps

- L1 date/indiction numeral cluster (`1.25–1.31`, including slanted `τ` and faded golden-brown quincunx `η̄?`) — blocker: illegible; the flaked ink and compressed numeral abbreviations leave the exact choice between AM 6800 (1291), AM 6805 (1296), and the role of faded `η̄?` open.
- L2 transposed article `οτ` (`2.08–2.09`) — blocker: too-short; two-letter sequence literally writes `ο⊥ˋ` (`οτ`), emended to `[τὸ]`.
- L2 right-margin noun `ὀσπ[...]` (`2.37–2.40`) — blocker: illegible; compressed/abbreviated with a tick tight against the inner binding fold so the suffix (tentatively `-ίτιον`) cannot be directly read on the scan.
- L3 age numeral `[ιδ̄?]` (`3.10–3.11`) — blocker: illegible; faded ink and absence of a second `δ` in the note leave `14` provisional.
- L3 weekday `πέμπ[τ]ῃ` (`3.22`) — blocker: illegible; compressed oblique stroke before the quincunx `η`.
- L3 χρόν[ω]ν (3.06) — blocker: too-short. The divided triangle lacks a repeat.
- L4 ἑσπέρ[α] (4.06) — blocker: illegible; blind two-pass visual check (4/4 high-confidence controls, including α and λ) returned `?` (low confidence; single bottom stem and flaked crotch); bracketed pending human inspection.
- L4 τ[υ]γχά[ν]ουσα (4.08 and 4.13) — blocker: too-short. The dotted arch gives ω and the fork has an extra leg. No parallel settles the intended spelling.

## Escalation

- [x] siblings: inspected other folios of `MS. Barocci 122` (f. 5v 1362 obituary, f. 7r, f. 22r blank lower margin ruling out show-through, f. 23r gutter, f. 46r lunar computus, f. 223v 1279/80 Syropoulos colophon) and comparative Bodleian `MS. Barocci 115`, f. 181v; no second encrypted note in this hand was found on those leaves.
- [x] clear-pages: checked full f. 22v and facing f. 23r at 600 DPI; the main text is a Greek Psalter commentary unrelated to the personal marginal note, with no clear-text transcription.
- [x] known-keys: checked conventional Byzantine cipher alphabets (numeral-complement ΑΘΒΗ as in `barocci197`, Gardthausen 1913) and compared this hand with Gardthausen vol. 2, pp. 305–306, Fig. 72 (`Laur. Conv. Soppr. 52` [1331 AD] and `MS. Barocci 50`).
- [x] print: checked Coxe (1853), Wilson's Bodleian TEI XML, Gardthausen (1913), Pinakes (`47409`), NKUA `simeiomata-kodikon` (entries `957` and `1800` for f. 223v and f. 5v), DOAKS, Internet Archive, Open Library, DECODE, Lasry, Cryptiana, Zenodo, and Google Books. Craig Vander Galien searched Turyn (1980) on HathiTrust. No query identified the note on pp. 27–28. The pages and snippets were unavailable. See [the queries](PRIOR_ART.md).
- [x] key-rebuild: compared the 16 initial blind assignments against the full 600-DPI 22-label collation and verified 0/171 improving single-letter swaps on a 3.67M-character Byzantine Greek prose corpus.
- [x] retry: re-read every uncertain glyph on 1:1/4× native lossless 600-DPI crops (`5406 × 7208`), resolving `γαμ|βρὸς εἰς`, `βεβαπτισμένου`, `ὀσπ[...]`, and `πέμπ[τ]ῃ τοῦ` while retaining explicit brackets on the eight uncertain slots (including `ἑσπέρ[α]` at 4.06, withdrawn 24 Dec 2026).

## AI Disclosure

Gemini and Claude assisted with the transcription, palaeographical analysis, Byzantine corpus controls, and draft. Codex prepared a separate transcription and reading and ran controls. All model reviews were internal. No maintainer reading grade is supplied.
