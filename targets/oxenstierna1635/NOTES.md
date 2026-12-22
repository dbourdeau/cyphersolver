# Axel Oxenstierna to Queen Kristina and the Regency Council — Worms, 12 February 1635

## Document and archival source

- **Archive:** Stockholm, Riksarkivet, *Skrivelser till konungen*, `SE/RA/1133/1133.08/~/13` (`R0001378`, *Axel Oxenstierna, 13/12 1634–4/8 1635*), Public Domain Mark 1.0 (`https://lbiiif.riksarkivet.se/arkis!R0001378/manifest`, 402 images).
- **Cipher dispatch:** fols. 57r–57c, images `00133–00136` (7 pages, 187 lines, 2,572 cipher groups, zero contemporary interlinear glosses). Dated Worms, 12 February 1635; docketed received in Stockholm 13 April 1635.
- **Contemporary decipherment (*Translat*):** same volume `R0001378`, fols. 58r–60r, images `00137R–00141L` (`contemporary_translat.txt`).

## Cipher system and two-layer key recovery

The cipher is a large German-alphabetical nomenclator (codes `1..5191+`) combined with a homophonic letter matrix (`24..125`, nulls `1..23`), single-letter/double-letter particles (`a..z`, `aa..zz`), and letter-dot-number particle cycles (`a.1..u.44`), used by Oxenstierna's German chancellery to encipher Swedish prose.

Two strictly separated key layers are provided and verified by `verify_replay.py`:

1. **Blind sibling-Rosetta baseline (`key_oxenstierna1635_rosetta.tsv`, 663 entries):** Extracted exclusively from sibling glossed documents in the same volume `R0001378` (images `00198–00199` Latin *Conditiones*, `00191–00192` and `00214` glossed Swedish Oxenstierna letters, and `00175–00178` *Lit. N / Lit. O* Pomerania treaty draft) with zero peeking at the Worms dispatch (`00133–00136`) or its *Translat* (`00137R–00141L`). Applied blind to `transcription.txt`, it decodes **2,039 / 2,572 cipher groups (79.28%)** (`decryption_rosetta.txt`), scoring `z = +9.99` (`1000/1000` random permutations beaten on the `24–125` letter matrix against a 17th-century Swedish 5-gram model) and agreeing at **1,853 / 1,964 (94.35%)** against the separate contemporary *Translat*.
2. **Complete key (`key_oxenstierna1635.tsv`, 937 entries):** Extends the 663-entry Rosetta baseline with 274 nomenclator values and corrections attested by aligning `transcription.txt` against the separate contemporary 1635 *Translat* (`00137R–00141L`, `contemporary_translat.txt`), with every entry tagged by provenance (`rosetta_matrix_1_131`, `rosetta_glossed`, `rosetta_glossed_or_LitNO`, `translat_1635`). Replayed mechanically, it decodes **2,523 / 2,572 cipher groups (98.09%)** (`decryption.txt`), leaving 49 unvalued tokens (40 distinct).

Because a separate contemporary decipherment survives in the same volume (`00137R–00141L`), `first_break` is set to `false` and `plaintext.location` is recorded as `["separate folio"]`.

## Reading and verification

- **Reading (`reading.md`):** 2,349 cipher words (clear passages in `⟨...⟩` excluded from the denominator), 2,299 read and 50 marked as bracketed uncertain/illegible holes (**97.87%**). Two brief cipher spans omitted by eye-skip in the 1635 Stockholm *Translat* (`134L_L25` *så widt ... än de icke så aldeles erhålla* and `134L_L28` *på E.K.M:t och Crona ...*) are recovered mechanically in `decryption.txt`.
- **Replay:** `python3 targets/oxenstierna1635/verify_replay.py` reproduces both `decryption_rosetta.txt` (`2,039/2,572 = 79.28%`) and `decryption.txt` (`2,523/2,572 = 98.09%`) byte-for-byte.
- **Visual inspection disclosure:** Both the cipher transcription (`00133–00136`) and the transcription of the contemporary 1635 *Translat* (`00137R–00141L`) were produced by AI vision sessions from Riksarkivet IIIF scans without independent human palaeographic verification; uncertain readings are explicitly marked with `?` or `[...]`.

## Transcription doubts

All visual readings below were performed by AI sessions from Riksarkivet `R0001378` IIIF scans (no human eye-check yet):

- 3292 (135L_L15) - read: 3292 (initial blind draft had 8292); checked: image, decode, transcription; 3292 fits German alphabetical order (*möglich* -> Swedish *mögeligit* in Translat `00139R`).
- 2468 (135R_L32) - read: 2468 (initial blind draft had 2408); checked: image, decode, transcription; 2468 fits German alphabetical order (`2466 Hand`, `2467 Handlung`, `2468 Handel` -> Swedish *handel* in Translat `00140R`).
- 2 (133R_L03) - read: 2; checked: image, decode; listed as null `2` in the 1-23 matrix, but the 1635 Translat opens the sentence with *Frankrikes* (`2 52` = *Frankrike-s*); glyph may be a distinct looped monogram/sign for France rather than digit `2`.
- 2e? (133R_L06), m? (134L_L09), 339? (134L_L12), b.2? (134L_L18), 2? (134L_L19, 134L_L28), 4? (134L_L20), 290? (134L_L30), p^ret? (134R_L20) - read: uncertain glyph/digit; checked: image, decode; flagged with `?` in `transcription.txt` and left unvalued in `key_oxenstierna1635.tsv`.
- ? (134L_L14, 135L_L05, 135L_L15, 135L_L32, 135L_L38, 135L_L39 x2, 135L_L40, 135R_L35, 135R_L37 x3, 136L_L02) - read: illegible/blotted token; checked: image; skipped in token totals and marked honestly in `transcription.txt`.
- 50 bracketed `[?]` / `[word?]` spots in `contemporary_translat.txt` and `reading.md` - read: uncertain cursive readings in the 1635 Stockholm Translat (`00137R-00141L`); checked: image, decode; retained in brackets so they count honestly as holes in the 97.87% read figure.

## Remaining gaps

- 40 distinct unvalued tokens (49 occurrences: `e`, `2611`, `306`, `yy`, `zz`, `240`, `347`, `1100`, `5479`, `4868`, `5476`, `203`, `683`, `248`, `778`, `307`, `3169`, `1549`, `0`, `624`, `284`, `4243`, `236`, `246`, `2049`, `2289`, `2290`, `2447`, `2755`, `814`, `x`, and `?`-flagged glyphs) - blocker: open-codes; appear in the cipher without a one-to-one alignment in the paraphrased 1635 Translat or are blotted glyphs on `00133-00136`.
- 50 uncertain cursive words in `reading.md` (out of 2,349 cipher words) - blocker: illegible; dense 1635 chancellery cursive in the Stockholm Translat (`00137R-00141L`) not yet checked by a human palaeographer.

## Escalation

- [x] siblings: checked sibling glossed documents in `R0001378` (`00175-00178`, `00191-00192`, `00198-00199`, `00214`) to build the blind 663-entry Rosetta baseline (`key_oxenstierna1635_rosetta.tsv`).
- [x] clear-pages: located and transcribed the separate contemporary 1635 Stockholm *Translat* in the same volume (`R0001378`, fols. 58r-60r, images `00137R-00141L`).
- [ ] archival-key: original 1635 German-alphabetical nomenclator key sheet not yet located in Riksarkivet *Chifferklaver* or *Oxenstiernska samlingen*; further sibling dispatches in `R0001378` could supply the remaining 40 unvalued codes.
- [ ] human-palaeography: human eye-check of the 50 bracketed cursive readings in `00137R-00141L` and the 12 `?`-flagged cipher tokens in `00133-00136` would close most remaining holes.
