# ferdinand1473: Ferdinand of Aragon to John II, cipher letters of 1473 and 1474 (BNE MSS/20211/64 and /73)

Catalogue #857. Contributed by Michael Brackx (work done with Claude Code under his direction), 29 Oct 2026.

The [1914 edition and sign comparison](decryption/print_1914.md) identify the marquis in /61, support two words in /64, and correct the account of the marriage in /73. In /73, 18 of 20 double strokes fit *o* and all eight undotted A signs fit *l*. The /64 group after *Castilla*, two double strokes in /73, and the final sign of the marquis's title in /61 still need work.

## Status

- **d64**, MSS/20211/64 (bdh0000186643), Ferdinand, king of Sicily, to his father John II, Hostalric, 5 June
  1473 (catalogue #857): the cipher passage, nine lines of the recto (201 signs), is read except two signs. Key
  rebuilt from the interlinear notes of a second hand (words and single letters) and extended by sense.
- **d73**, MSS/20211/73 (bdh0000186628), the same to the same, Zaragoza, 3 Nov 1474 (not in the catalogue): the
  cipher passage (eleven lines, 310 signs, a different cipher) is read. Its plaintext is the clear paragraph at
  the foot of the same page; the key was first read from the interlinear letters, then aligned on that paragraph.
- **d56**, MSS/20211/56 (bdh0000186631), Dueñas, 12 Nov 1470: a third cipher (numbers and signs, probably
  syllabic) with a faint modern pencil decipherment. The [December trial](decryption/d56_print.md) applies Bertomeu’s numerical values and a new collation of document 35 to the fifteen recto lines. Not in `profile.json` documents.
- **d61**, MSS/20211/61, the same to the same, Alcalá, 13 March 1473: a sibling in the 1473 cipher of /64, found
  by Brice Dudout (PR #619, 14 Nov 2026). Eighteen runs (279 signs) under interlinear notes; the 1473 key recovers
  0.68 of the note letters against at most 0.40 for shuffled keys, under the 0.85 set beforehand, so the key is
  not validated by it. The December collation identifies individual passages (see d61). Not in `profile.json` documents.

Prior work: Galende Díaz, "La escritura cifrada durante el reinado de los Reyes Católicos y Carlos V", *Cuadernos
de Estudios Medievales y Ciencias y Técnicas Historiográficas* 18-19 (1994) 159-178, lists /56 and /73 as ciphered
letters of Ferdinand to John II, with no key; /64 is not in his list. The web search of 29 Oct 2026 found no edition or
decipherment of /64 or /73, but it did not reach the two sources below.

**Corrected 2 Nov 2026: this may not be a first reading.** Both sources were found after the reading and neither was used.

- DECODE has all three letters, created 26 Aug 2019 with status Decrypted: R1183 (/64), R1177 (/73), and /56 twice (R1174,
  R9530). R1183 and R1177 were opened: no document is listed on the record view, and both say Inline Plaintext: Yes, so the
  status may only reflect the interlinear notes. Not settled.
- Tomokiyo (2018) explicitly treats /64 in §2.2 and /73 with /98 in §2.3. His figures have yet to be collated sign by sign with the project keys.
- Paz y Meliá (1914) printed the plaintext of /61, /64, /73 and /98. Bautista (2020) gives the shelfmarks for the four edition numbers. See the [source pages, cipher boundaries and disagreements](decryption/print_1914.md).

## Sources

BNE Digital (images CC BY 4.0, Biblioteca Nacional de España). The "high" PDF of each record holds one JPEG per
page: /64 1085 x 1187 px, /73 1114 x 1510 px, /56 1117 x 1485 px. Read in the pdf.js viewer at 4-16x and on a
re-rendering of the page cut into line strips. BNE Digital blocks a client that requests many records quickly:
fetch one record at a time.

## d64 (1473)

**System.** Homophonic letter substitution, 39 kinds of sign as transcribed (about 30 with a value), set inside
the clear text: several signs for each vowel and for *c*; one place sign (`FI`, long s and i joined, with a
cross-bar), noted *barçna*, Barcelona. No other nomenclator sign. Signs that looked alike were separated at 12x
(`3` *h* / `3-` *y*; `-o-` *i*, `o-` *a*, `ooo` *ll*; `T` *r* in 8 of 8, `TT` *s* in 13 of 13). Key: `key_1473.md`.

**Decode.** `python3 dec1473.py transcription/d64_transcription.md` (no hand corrections; where a sign has two
values both are printed) -> `decryption/d64_decode.txt`. Reading `decryption/d64_reading.md`, English
`decryption/d64_en.md`.

**Content.** Ferdinand reports the troops he brings for the relief of Perpignan: his *continos* and men from
Castile and from Aragon, more than 500 horse in all, and the Valencians (some already at Barcelona, the rest within
the week), 800 horse in all with 100 men-at-arms.

## d73 (1474)

**System.** Homophonic letter substitution of its own (not d64's alphabet): bar signs (`-o-`, `-+-`, `o-`),
dotted signs, an undotted `A` first treated as a null (now supported as *l*), a sign for *qu* (`me`). The `4` sign gives *a*, *r* and *c*: probably
three look-alike signs. Key: `key_1474.md` (counts per sign).

**How it was read.** A 19-sign key read from the interlinear letters alone decoded *no res menos se*, *…matrimoni…
in / fanta mi hermana no se*, *mossen s…*, *se fa..na…*; the same words begin the clear paragraph at the foot of
the recto ("No res menos senyor yo he sabido…", `decryption/d73_clear.md`). `align1474.py` then aligns the 310
signs with the paragraph's 325 letters and re-estimates the key (`decryption/d73_alignment.txt`); `dec1474.py`
decodes with it (`decryption/d73_decode.txt`). Reading `decryption/d73_reading.md`, English
`decryption/d73_en.md`.

**Content.** Ferdinand is astonished that his half-sister Juana's marriage has yet to be concluded as negotiated. He reminds his father of a promise and asks that Mossèn Santcliment be sent if anyone is to go to the king of Naples on this business. The edition gives *concluido*. K02 reads `concl{u|v}ydo` in the revised trial.

## d61 (Alcalá, 13 March 1473): a sibling in the 1473 cipher (added 14 Nov 2026, Brice Dudout's session)

**Letter.** MSS/20211/61, Ferdinand to John II, Alcalá, 13 March 1473 (BNE record notes: "Notas interlineales"; not in
Galende 1994, not in the sibling list below). Eighteen cipher runs in lines 7-18 of the recto (279 signs), set in the
clear text, most of them under contemporary interlinear notes: *el duque nos ha enviado*, *luego*, *la ciudad*,
*marques*, *de tomar la dicha ciudad*, *quatro galeras*, *e sin ellas ninguna cosa*, *aquella ciudad*, *el dicho
duque*, *al dicho duque*, *un mes*. The verso has no cipher. Image 1 of 3, 1088 x 1456 px (about 120 ppi), CC BY 4.0.

**Test of the 1473 key.** Written down before the decode: the runs were transcribed blind (a second agent with the
shape table of `d64_transcription.md` only, no values, notes not used), the notes read separately and kept to words
legible without the cipher, and `dec1473.py`'s key applied unchanged. Score: letters of each note matched to the
best place in its run's decode (semi-global edit distance), against 200 keys made by shuffling the key's values
among its signs. Result (`check61/result.json`): **0.68** of 166 note letters, shuffled keys at most **0.40** (mean
0.31); 11 of 36 note words found exactly (shuffled at most 5). So /61 is in the cipher of /64 (`4` d, `1` e, `+` l,
`m` t, `x` q, `O` u, `d` e, `b` r all give the note letters: `R07a` decodes *i el duqve nor ha ...*, `R13a` *hauer
aqvelaciudat*, `R16a` *... al d chva duqve*). It does not reach the 0.85 set beforehand for a validation, and the
glossed runs (232 signs) are under 300, so this is a sibling identification, not a validation of the key. The
misses are mostly the 120-ppi transcription (`q`/`qo`, `O` against `o + + o`, `T`/`b`) and signs absent from the
key.

**At the November check.** No reading of /61 was claimed: the notes are a contemporary decipherment (existing), and a reading
would need a better image to settle the signs. The sign transcribed `FI?` in `R10a` (decoded *barcelona*) stands
where a struck note seems to read *cadiz* after `p 2 + h` (*cal...*), next to *marques* (the marqués de Cádiz?):
open. /56 (1470): only 95 of its 372 transcribed signs have a value in the 1473 key (0.26, numbers 8-93 absent), so
the 1473 key does not apply. The [December 1470 trial](decryption/d56_print.md) uses different values.

Files: `transcription/d61_transcription.md` (runs and notes), `decryption/d61_decode.txt` (machine decode, not a
reading), `check61/` (runs, notes, `score61.py`, result).

### Integration check (14 Nov 2026, PR #619)

- `check61/score61.py` re-run on the committed runs and notes with `dec1473.py` unchanged: 0.6807 of 166 note
  letters, 11 of 36 words, shuffled keys at most 0.3976 (mean 0.307), `PASS: false`; the figures of `result.json`
  reproduce exactly. A second control with 1,000 other shuffles: at most 0.404, mean 0.309. Per run the score runs
  from 0.55 (`R10b`, `R12b`) to 0.86 (`R09a`).
- A second decoder written from the key string of `dec1473.py` gives the same decode for all 18 runs (279 signs).
- **The test set beforehand as a validation failed**: 0.68 against the bar of 0.85 (the margin over the controls,
  +0.28, is also under the +0.30 the script asks). It is published as failed. What stands is the identification:
  the decode is far above every shuffled key and gives *el duque*, *quatro ... galeras*, *aquela ciudat*, *duque*
  under the notes that say so. The key of /64 is Michael Brackx's (PR #195) and is unchanged; the identification of
  /61 and the test are Brice Dudout's (PR #619, with AI agents).
- The order of events (protocol and blind transcription before the decode) is by the contributor's record: one
  commit, no protocol file with an outside time stamp.
- **Image not seen at integration**: BNE Digital answered 403 (its security block) to the one request made, so the
  18 runs were not sampled against the image. The transcription is the contributor's blind pass, kept as made.
- /61 is not added as a document of the profile and has no reading; the class and the read share of the target are
  unchanged.

## Tried and ruled out (do not repeat)

- The 1473 key on /73 and /56: different alphabets.
- A `p` split by shape (hooked top = *o*, plain = *c*) in d64: the plain p also stands for *o* (*ochocientos*,
  *ciento*); dropped.
- October trial (superseded by the [print comparison](decryption/print_1914.md)): *complido* for *rompido* in d73 on the strength of the cipher's first sign (`2`, *c* elsewhere): the clear text
  and the interlinear letter both give *r*; kept *rompido*.

## Remaining gaps

- d64 L05, two signs `H C` in `P H C qo` after *de Castilla* (*c-m-?-o*; `C` occurs only here) - blocker: open-codes; sense wants *con migo* or similar
- d64, the σ-like `6` (*a* in four words, *i/j* in *mios* and *juntos*) and the plain `p` (*c*, *o*, once *a*): values chosen by sense - blocker: illegible; the 1085-px scan does not separate the forms
- d73, *[prometido]* at K06: the first sign is transcribed `3` (*b* in the working key; `3°` is *p* elsewhere), so the cipher gives *mebrome{i|t}ido* where the clear paragraph and the 1914 edition have *prometido*; and *[recuerde]* at K05, where the decode has *rec{i|t}erde* (no *u*). Two of the 20 double strokes (after *praticado* in K03 and after *admirado* in K04) do not fit *o* - blocker: needs-physical-access; the 1114-px BNE scan does not separate the shapes, a better reproduction from BNE would
- d73, `fi` read *[Rey]* in *al [Rey] de Napols* from the edition's wording; it occurs once - blocker: workable; MSS/20211/98 (Bilbao, 5 Aug 1476), in the same cipher by Tomokiyo §2.3 and Bertomeu, is not yet transcribed and could test it and the two December values (`//` = *o*, undotted `A` = *l*)
- d61 (MSS/20211/61), the 18 cipher runs: decoded by machine with the 1473 key, not read; Paz y Meliá's doc. 46 prints *Caliz* for R09a-R10a, but the last sign (`FI?`) gives *barcelona* with the /64 key where the print needs *z* - blocker: illegible; the 120-ppi image does not settle the signs (0.68 of the note letters recovered in the blind test), and the notes above the runs are a decipherment of the time

## Transcription doubts

- `3` at K06 (first sign of *[prometido]*) - read: `3` (*b*); checked: decode, edition (contributor's collation, Dec 2026); the edition and the clear paragraph need *p* (`3°`), image not re-checked
- `//` at K03 (after *praticado*) and K04 (after *admirado*) - read: separator; checked: decode; the other 18 double strokes fit *o*; whether all 20 have one shape is open
- `11` at K01 - read: `11`; checked: transcription; Bertomeu gives 9 and 11 = *o* for this cipher, so it may be the same sign as `//`; image not re-checked
- d64 σ-like `6` and plain `p` - read: values by sense (13 places); checked: image at 12x, decode; see Remaining gaps

## Escalation

- [x] siblings: /56 and /73 (Galende 1994) found and transcribed; /73 read; /98 (Bilbao 1476, the /73 cipher) identified in Dec 2026 and not yet transcribed (BNE Digital answered 403 to the contributor)
- [x] clear-pages: /73's clear paragraph found to be the plaintext; /64 has no clear copy on its three images
- [ ] known-keys: Tomokiyo 2018 treats /64 (§2.2, fig. 2) and /73 with /98 (§2.3, fig. 3); his drawn keys have not been compared sign by sign with `key_1473.md` and `key_1474.md`. Bertomeu (pp. 210-212) gives some values for /73 and /98 (2 = *c*, 9 and 11 = *o*), consistent with the December revision
- [x] print: Paz y Meliá 1914, documents 46, 52, 70 and 111, identified by Bautista’s concordance.
- [x] key-rebuild: d64 from the notes; d73 aligned on the clear text
- [x] retry: transcription re-read at 8-16x after each round; decodes re-run without hand corrections
- [ ] other Ferdinand -> John II letters in MSS/20211 (/57 1471, /80, /82 1475, /99 1476, /105 1477, /120,
  /123 1478) not checked for cipher; /61 (13 Mar 1473) found in the 1473 cipher (14 Nov 2026, see d61); /54, /55,
  /58-60, /62, /63, /66-72, /75 look clear at 45 ppi (contact sheets, not read in full)

## Next steps (ranked)

0. Compare the signs of Tomokiyo 2018, figs. 2 and 3, with the project keys; open R1183 and R1177 logged in on DECODE.
1. Ask BNE for better images of /64 (L05 and the σ- and p-signs) and /73 (K03 and K04 double strokes, K06 initial consonant of *prometido*).
2. Transcribe MSS/20211/98 and test it against the /73 key using doc. 111 as a check.
3. /56: check the remaining glyphs against the pencil decipherment and Tomokiyo’s fig. 1. The [partial key and trial decode](decryption/d56_print.md) give word-level checks.

## Files

`transcription/d64_transcription.md`, `d73_transcription.md`, `d56_transcription.md` (sign tables and the
interlinear notes); `key_1473.md`, `key_1474.md`; `dec1473.py`, `dec1474.py`, `align1474.py`;
`decryption/` (decodes, alignment, clear paragraph, readings, translations); `transcription/d61_transcription.md`,
`decryption/d61_decode.txt`, `check61/` (the /61 sibling test).
`validation.tsv`: the d73 pairs from `align1474.py` for `docs/_validate.py` (verdict "not applicable": polyphony
0.2, the `4` and `q` signs carry more than one value).

## Checker output (29 Oct 2026)

- `docs/_check_profile.py ferdinand1473`: valid (4 unknown fields: homophones per letter, nomenclator size, nulls).
- `docs/_check_reading.py ferdinand1473`, re-run 10 Dec 2026 on the December d73 revision: d64 reading 7/8 sentences clean
  (readable, holes 0.092); d73 reading 5/8 sentences clean (marginal, holes 0.15). October result below.
- `docs/_check_reading.py ferdinand1473`: d64 reading 7/8 sentences clean, holes 0.11; d73 reading 3/7 sentences
  clean, holes 0.19 (probably the Catalan-Aragonese spellings *senyor*, *fechos*, *facan*, *bueltas* against
  the Spanish model; not checked). Both translated.
- `docs/_check_writeup.py ferdinand1473`: INCOMPLETE. Missing: the docs/ write-up surfaces (page, manifest, README
  row, portrait, snip, reveal, keys.json), which are for the maintainer on merge, and the `reading_review` of each
  reading, which is the reviewer's.

## Maintainers' review (round 36, 10 Dec 2026)

PR #1771 (two commits, minimumnz with OpenAI Codex; closes issue #1770) integrated as submitted, with this fixup.

- Reproduced: `dec1474.py` on `transcription/d73_transcription.md` gives `decryption/d73_decode.txt` unchanged, and
  `dec1474.py --print-test` gives `decryption/d73_print_test.txt`; K02 comes out `concl{u|v}ydo`. The main transcription
  has 20 `//` tokens and 8 undotted `A` tokens (counted here), and the per-line table in `decryption/print_1914.md`
  agrees. `dec1470.py` reproduces `decryption/d56_decode_trial.txt`.
- What changes: the October reading of the clear paragraph (*rompido*, *remede*, *promendo*, *si a ye*) was wrong in
  places; with `//` = *o* and undotted `A` = *l* the cipher itself gives *concluydo*, *como el*, *Napols*, *de los*,
  and the sense of the passage reverses (the marriage is not yet concluded). This is a correction of the reading,
  not of the method: the d73 key was always recovered from the adjacent clear paragraph, and the two new values were
  set by comparison with the 1914 print and then checked on every other occurrence (18 of 20, 8 of 8).
- Prior art: Paz y Meliá (1914) printed the plaintext of /61, /64, /73 and /98, so a reading of both passages existed
  in print 112 years before this one. It was found after the October reading and used only for the December
  correction. Credited in `profile.json` as a prior solution.
- Recount (cipher words of the reading files, brackets as holes): d73 77 of 80 (96.3%; holes *[recuerde]*,
  *[prometido]*, *[Rey]*); d64 94 of 97 (96.9%; holes *[mios]*, *[juntos]*, *c[...]o*); together 171 of 177 (96.6%).
  The 13 d64 values chosen by sense are not counted as holes (unchanged from the October count). The class stays
  read in part: d64 has two unread signs and d73 three supplied words, and the known-keys step (Tomokiyo's figures)
  has been open since November, so `_check_writeup.py` still reports the read-in-part justification incomplete, as
  it did before this PR.
- The /56 trial is sign coverage only (288 of 373 positions given a value, 23 of the 33 values inferred from the
  print); no reading of /56 is claimed or counted.
- Not checked here: the 1914 edition (Wikimedia answered 429), Bautista (host not reachable from this session),
  Bertomeu (Scribd) and Tomokiyo; the BNE images were not re-opened.
