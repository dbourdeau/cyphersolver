# Axel Oxenstierna to Queen Kristina and the Regency Council — Worms, 12 February 1635

Status: read

## Document and archival source

- **Archive:** Stockholm, Riksarkivet, *Skrivelser till konungen*, `SE/RA/1133/1133.08/~/13` (`R0001378`, *Axel Oxenstierna, 13/12 1634–4/8 1635*), Public Domain Mark 1.0 (`https://lbiiif.riksarkivet.se/arkis!R0001378/manifest`, 402 images).
- **Cipher dispatch:** fols. 57r–57c, images `00133–00136` (7 pages, 187 lines, 2,572 cipher groups, zero contemporary interlinear glosses). Dated Worms, 12 February 1635; docketed received in Stockholm 13 April 1635.
- **Contemporary decipherment (*Translat*):** same volume `R0001378`, fols. 58r–60r, images `00137R–00141L` (`contemporary_translat.txt`).

## Cipher system and two-layer key recovery

The cipher is a large German-alphabetical nomenclator (codes `1..5191+`) combined with a homophonic letter matrix (`24..125`, nulls `1..23`), single-letter/double-letter particles (`a..z`, `aa..zz`), and letter-dot-number particle cycles (`a.1..u.44`), used by Oxenstierna's German chancellery to encipher Swedish prose.

Two strictly separated key layers are provided and verified by `verify_replay.py`:

1. **Blind sibling-Rosetta baseline (`key_oxenstierna1635_rosetta.tsv`, 663 entries):** Extracted exclusively from sibling glossed documents in the same volume `R0001378` (images `00198–00199` Latin *Conditiones*, `00191–00192` and `00214` glossed Swedish Oxenstierna letters, and `00175–00178` *Lit. N / Lit. O* Pomerania treaty draft) with zero peeking at the Worms dispatch (`00133–00136`) or its *Translat* (`00137R–00141L`). Applied blind to `transcription.txt`, it decodes **2,039 / 2,572 cipher groups (79.28%)** (`decryption_rosetta.txt`). This `79.28%` figure is the independent out-of-sample test of the key.
2. **Complete key (`key_oxenstierna1635.tsv`, 937 entries):** Extends the 663-entry Rosetta baseline with 274 entries: 250 from aligning `transcription.txt` against the separate contemporary 1635 *Translat* (`translat_1635`), 12 corrections against the *Translat* (`translat_1635_corrected`), and **23 values (`worms_contextual`) inferred from this letter itself** (plus 131 `rosetta_matrix_1_131`, 53 `rosetta_glossed`, and 468 `rosetta_glossed_or_LitNO`). Replayed mechanically, it decodes **2,523 / 2,572 cipher groups (98.09%)** (`decryption.txt`), leaving 49 unvalued tokens (40 distinct). Because the 274 extended entries include both the *Translat* and 23 letter-internal `worms_contextual` inferences, **98.09% is a replay coverage figure, not an independent test** — only the `79.28%` Rosetta baseline is an independent test.

Because a complete separate contemporary decipherment survives in the same volume (`00137R–00141L`), `outcome.method` is set to `"read from existing decipherment"`, `first_break` is `false`, a `contemporary` credit is recorded, and `plaintext.location` is `["separate folio"]`.

## Checks at the write-up (23 Dec 2026, AI agent for the maintainers)

- **First cipher page against the scan.** All 11 cipher lines of `133R` (254 groups, image 00133 at 1:1) compared with `transcription.txt`. Seven groups differ: `133R_L03`, `L04` and `L09` have 1660 (last figure of L03 unclear, 0 or 9) where the copy has 1666; `L09` *bbb* (copy 666); `L10` *p* (copy *f*) and 290 (copy 240, an "unvalued" token); `L13` 3836 (copy 3336). The clear word `L09` copied "kunnas?" looks like *skemmas* (Translat *skämmas*). *bbb* = *wille*, 290 = *aff*, 3836 = *råda* all fit the Translat at these places.
- On `135R_L14` the scan also has *bbb* (*wille*), copied as 666. The other places with 666 (`134L_L08`, `L27`, `135L_L15`, `L20`, `136L_L03`) should be looked at again; the rest of the transcription was not compared.
- The files are left as contributed, so the counts above (79.28%, 98.09%) are for the copy as it stands. The reading is the text of the Translat and does not change.
- **Same code as `salvius1635`.** The 34 codes glossed on Salvius's letter of 1/11 February 1635 (DECODE R4341, `targets/salvius1635/key.tsv`) were compared with `key_oxenstierna1635.tsv`. 23 codes stand in both (L.11, p.39, Z.48, 233, 264, 538, 633, 2057, 2625, 2653, 2880, 2937, 3010, 3140, 3342, 3411, 3654, 3724, 3955, 4025, 4117, 4324, 5178); 22 have the same meaning, among them two of the 23 contextual values (L.11 *mig*, 4324 *stillestånd*). The exception is 3140: *macht* on R4341, *giordt* here; the Translat has *macht* at that place (`133R_L07`), so 3140 = *macht* is right. The two letters use one code.
- The receipt note on image 00133 left looks like "3." or "13. Aprilij 1635"; the page gives no day.

## Prior art and printed editions

- **AOSB I:13:** *Rikskansleren Axel Oxenstiernas skrifter och brefvexling*, Förra avdelningen, band 13 (*Brev 1635. Januari–augusti*, ed. Tor Berg, Stockholm: KVHAA / Norstedt, 1949) covers January–August 1635 and is expected to print Oxenstierna's Worms dispatches to Queen Kristina and the Regency Council. Web searches across Riksarkivet, KB, KVHAA, Litteraturbanken, and OAPEN (23 Dec 2026) confirmed the 1949 volume exists in libraries, but no open-access full text of band I:13 was available online, so the printed text could not be consulted here to check the 53 bracketed cursive words.

## Reading and verification

- **Reading (`reading.md`):** 2,373 cipher-passage words (after restoring the dropped `134R_L07` line *i dette land, bestar på Pomern och Stifft Hildesheimb. För Magdeburg hatar oss Chur Saxen och tractar effter huru han*; clear passages in `⟨...⟩` excluded from the denominator), of which 2,320 are read cleanly and 53 word tokens (50 bracketed spans) are marked as uncertain/illegible holes (**97.77%**). Two brief cipher spans omitted by eye-skip in the 1635 Stockholm *Translat* (`134L_L25` *så widt ... än de icke så aldeles erhålla* and `134L_L28` *på E.K.M:t och Crona ...*) are recovered mechanically in `decryption.txt`.
- **Replay:** `python3 targets/oxenstierna1635/verify_replay.py` reproduces both `decryption_rosetta.txt` (`2,039/2,572 = 79.28%`) and `decryption.txt` (`2,523/2,572 = 98.09%`) byte-for-byte.
- **Visual inspection disclosure:** Both the cipher transcription (`00133–00136`) and the transcription of the contemporary 1635 *Translat* (`00137R–00141L`) were produced by AI vision sessions from Riksarkivet IIIF scans without independent human palaeographic verification; uncertain readings are explicitly marked with `?` or `[...]`.

## Transcription doubts

All visual readings below were performed by AI sessions from Riksarkivet `R0001378` IIIF scans (no human eye-check yet):

- 3292 (135L_L15) - read: 3292 (initial blind draft had 8292); checked: image, decode, transcription; 3292 fits German alphabetical order (*möglich* -> Swedish *mögeligit* in Translat `00139R`).
- 2468 (135R_L32) - read: 2468 (initial blind draft had 2408); checked: image, decode, transcription; 2468 fits German alphabetical order (`2466 Hand`, `2467 Handlung`, `2468 Handel` -> Swedish *handel* in Translat `00140R`).
- 2 (133R_L03) - read: 2; checked: image, decode; listed as null `2` in the 1-23 matrix, but the 1635 Translat opens the sentence with *Frankrikes* (`2 52` = *Frankrike-s*); glyph may be a distinct looped monogram/sign for France rather than digit `2`.
- 2e? (133R_L06), m? (134L_L09), 339? (134L_L12), b.2? (134L_L18), 2? (134L_L19, 134L_L28), 4? (134L_L20), 290? (134L_L30), p^ret? (134R_L20) - read: uncertain glyph/digit; checked: image, decode; flagged with `?` in `transcription.txt` and left unvalued in `key_oxenstierna1635.tsv`.
- ? (134L_L14, 135L_L05, 135L_L15, 135L_L32, 135L_L38, 135L_L39 x2, 135L_L40, 135R_L35, 135R_L37 x3, 136L_L02) - read: illegible/blotted token; checked: image, decode (nothing to decode, no group can be made out); skipped in token totals and marked honestly in `transcription.txt`.
- 53 bracketed `[?]` / `[word?]` tokens (50 spans) in `contemporary_translat.txt` and `reading.md` - read: uncertain cursive readings in the 1635 Stockholm Translat (`00137R-00141L`); checked: image, decode; retained in brackets so they count honestly as holes in the 97.77% read figure.

## Remaining gaps

- 40 distinct unvalued tokens (49 occurrences: `e`, `2611`, `306`, `yy`, `zz`, `240`, `347`, `1100`, `5479`, `4868`, `5476`, `203`, `683`, `248`, `778`, `307`, `3169`, `1549`, `0`, `624`, `284`, `4243`, `236`, `246`, `2049`, `2289`, `2290`, `2447`, `2755`, `814`, `x`, and `?`-flagged glyphs) - blocker: open-codes; appear in the cipher without a one-to-one alignment in the paraphrased 1635 Translat or are blotted glyphs on `00133-00136`.
- 53 uncertain cursive word tokens (50 bracketed spans, out of 2,373 cipher-passage words) in `reading.md` - blocker: illegible; dense 1635 chancellery cursive in the Stockholm Translat (`00137R-00141L`) not yet checked against a physical copy of AOSB I:13 (1949) or by a human palaeographer.

## Escalation

- [x] siblings: checked sibling glossed documents in `R0001378` (`00175-00178`, `00191-00192`, `00198-00199`, `00214`) to build the blind 663-entry Rosetta baseline (`key_oxenstierna1635_rosetta.tsv`).
- [x] clear-pages: located and transcribed the separate contemporary 1635 Stockholm *Translat* in the same volume (`R0001378`, fols. 58r-60r, images `00137R-00141L`).
- [x] print: searched online catalogues and digital libraries (23 Dec 2026) for *Axel Oxenstiernas skrifter och brefvexling* I:13 (ed. Tor Berg, 1949, letters Jan–Aug 1635); volume confirmed in print but not digitised in open access, so not consulted.
- [ ] archival-key: original 1635 German-alphabetical nomenclator key sheet not yet located in Riksarkivet *Chifferklaver* or *Oxenstiernska samlingen*; further sibling dispatches in `R0001378` could supply the remaining 40 unvalued codes.
- [ ] human-palaeography: consulting AOSB I:13 (1949) in a library or a human eye-check of the 53 bracketed cursive words in `00137R-00141L` and the 12 `?`-flagged cipher tokens in `00133-00136` would close most remaining holes.
