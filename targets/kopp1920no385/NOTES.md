# Kopp’s October SALAMBO dispatch, 385/395

Status: in progress

Three Warsaw intercepts preserve the same 28 October 1920 body under different numbers. The typescript says **395** and carries Kopp’s signature. The handwritten relay appears to say **385**. The third, a typed copy of the relay numbered 385, was found on 26 December 2026 (see below). All have the spoken groups for 30917 before the cipher, and the typescript repeats the number at its close. The provisional opening refers to no. 384. The source leaves the relationship between the two wrapper numbers open. See [shelfmarks and exact page links](sources.tsv) and [prior work](PRIOR_ART.md).

| Witness | Leaves | Preserved cipher body |
| --- | --- | --- |
| Typescript 395 | Part 6 ff. 702–703, PDF pp. 2–3. The copy records Nauen to Moscow, 31 October at 09:00, and `l. 228`. Blue 195 on the second sheet is a separate mark. | 178 groups with 889 slots, including eight masks. It continues 256 positions beyond the common `EDAPI`. The final `UN` is in the body. The adjoining figure 3 is a separate mark of uncertain function. [Stream](ciphertext.txt) · [Typed rows](evidence/frozen/typed/rows.tsv) · [Exceptions](evidence/frozen/typed/notes.tsv) |
| Handwritten 385 | Part 6 ff. 715–716, PDF pp. 15–16. Berlin relay 208, 29 October, Polish receipt 2243 on 2 November. The later image review favors W205, while the first header pass records W285. No secure Kopp signature follows this body. The upper reference to Kopp belongs to a separate service note. | 132 groups with 649 slots, including five masks. The body ends at `EDAPI` before `ar` and a further operator mark. [Stream](wires/hand-385.txt) · [First-pass rows](evidence/frozen/ink/cold.rows) · [Header pass](evidence/frozen/ink/cold-header.txt) |

## The third copy (26 December 2026)

Part 1, f. 13, [PDF p. 14](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=14) (catalogue 11185) is a typed copy of the whole message: Berlin 208, 205 words, no. 385 of 28 October 1920, received on 2 November, closed `30917 kopp`. Vincent Johansson (OrjanLax345), with Google Gemini, saw that it is this text and copied it (issue #4291, MIT licence): [typed-385](wires/typed-385.txt). The review looked at the sheet: it has the five groups `VVEGB AIHWY OEMMT NAPRG REOIS` between `WAXHM` and `LAPAI`, where the first copy lacks 25 letters.

This copy was not used when the column order was found. `python third_copy.py` puts its letters into the 36 open places and leaves the order as it is: 32 are filled, 4 stay open ([output](decryption_third_copy.txt), new letters in lower case). They complete Russian words, for example `XPiLSUDSKO`, `XPeTLWRY`, `SKePTICHESLI`, `DEmOBILIZACII`, `ZRASTAWSCeE`, `SOVETSKOIROSSIeI`. So the order and the length now have an outside witness. (The contributor counts one open place; the script is stricter with groups that have a letter too few.) The frozen files and the strict reading above are unchanged.

**The three copies compared (27 December 2026).** The contributor compared all 917 places of the three copies. The review did this again with its own script: same result. In 13 places the other two copies agree against the first, and all 13 give Russian letters. With the letters for the open places, only one place stays open (*interesa*). [Collation](collation.tsv) · [script](three_copies.py) · [output](decryption_three_copies.txt) · [Russian](reading-three-copies.md). 94 of 125 words (75.2%) are exact; from the first copy alone it was 69 of 125 by the contributor's count.

In 13 more places two copies differ and there is no third. Here we keep the first copy. The contributor also gives a count of 103 of 125 (82.4%), with the letter of the third copy at these 13 places; but these letters were chosen because they give Russian, so we do not use that count.

## Transcription doubts

The association is grounded in shared cipher runs through the early handwritten close, indicator 30917 and the date. The manuscript’s five intervening groups sit at positions 177–201. The typed witness takes `WAXHM` directly into the fused `LAPAIRRPEO`. The [positional alignment](evidence/frozen/ink/alignment.tsv) is descriptive. The [ink variants](evidence/frozen/ink/variants.tsv) preserve short or fused groups, doubtful glyphs and superscripts. In particular the handwritten `ME?R` comes from a dotted group with an extra possible stroke. Its literal layout `ME.LR` and five-slot alternative `ME?LR` remain recorded separately.

- `VVEGB` and `AIHPY` (hand p. 15, groups 37–38) - read: `VVE?B` and `AIH?Y` in the conservative strip. The enlarged strokes leave G/Q and P/F respectively. The fixed-order score measures the whole sequence, and the typescript is missing both groups.
- `IBCY` and `ME?R` (hand pp. 15–16, groups 10 and 88) - read: frozen at four positions. The image suggests `IBCYI` and a dotted form `ME.LR`. The typescript reads `IBCYI` and `MERLR`. These variants were kept out of the typed fit.
- `HIPM`, `TAP?` and `LIXN` (typed pp. 2–3) - read: four slots each in the frozen body. The image, handwritten parallels where aligned and competing scores are recorded in the ledgers. A pad is a modeling choice. The eight typed masks remain visible in the frozen transcription.

The linked ledgers enumerate the other glyph doubts, including the overwritten opening manuscript group and the typescript’s overstrike and isolated closing mark. Their corresponding projections are retained wherever a branch was run.

## Recovery and remaining gaps

The primary machine stream is the typed-only projection with 36 masks, 25 of them in the modeled omission. The cautious Russian and English readings follow that stream. The transfer projections leave the order fixed and differ only at the manuscript strip’s positions. The original independent transcription preceded reopening the typed tape for collation. The reader already knew the pairing context. The 22-letter visual comparison occurred after the coordinator had fitted the typescript and seen the earlier pairing notes. The reading of the frozen projection preceded the strip comparison. See [recovery and controls](RECOVERY.md) and the [first reading ledger](evidence/frozen/reading/spans.frozen.tsv).

Andrew Beling directed the work on the first two copies. GPT-6.3 Astra (high) coordinated the search, ran the typed-only key fits, recorded the tentative strip and ran the original strip controls. GPT-6.2 Sol (high) reviewed the archive, paired the witnesses, transcribed the typescript and manuscript, independently marked the projection reading, and prepared and replayed this dossier. The Polish intercept clerks preserved the two witnesses. [Earlier related priority](PRIOR_ART.md)

## Remaining gaps

Gathered from the section above and the escalation list (maintainer edit, 18 Dec 2026).

- One open place, and 31 of 125 words with a wrong or missing letter after the comparison of the three copies: blocked, the copies known are used up.
- The 22-letter strip comparison was made after the typescript fit and the pairing notes had been seen, so it is not an independent check. The third copy now has the same five groups, with small differences.
- No. 384, named in the opening, has not been located: blocked until it is found.
- No clear copy of the text is known (Soviet outgoing copy, HW 12 decrypt).

## Escalation

- [x] siblings — the two Warsaw copies (typescript 395 and handwritten 385) carry the same body, indicator and date and were collated position by position. The no. 384 named in the opening has not been located.
- [x] clear-pages — read the headings, wrappers, indicators, closes and service numbers on the leaves; they set the modelled length (see the witness section above).
- [x] known-keys — on 13 December 2026 the 53 column orders known in this traffic (SALAMBO, ROSSIA, VIOLET, Stomoniakov, Voikov, Lejava and the other Warsaw fits) were applied unchanged to the literal tape. None read it (best −0.603 per cell). This order, applied to the other 109 Warsaw tapes, read none of them (best −0.126).
- [x] print — searched the editions named in PRIOR_ART.md; no same-text edition.
- [x] key-rebuild — ciphertext-only fit on the typescript: all three 892-cell padded variants recover the same width-31 order (RECOVERY.md).
- [x] retry — two independent image transcriptions, enlarged rereads of the disputed groups, and the fixed order replayed on both transcriptions (see Transcription doubts).
- [x] independent witness — the third copy (part 1, PDF p. 14) confirms the layout and the order. Still not available: the Soviet outgoing copy (Archive of Foreign Policy of the Russian Federation) or a GC&CS decrypt (The National Archives, HW 12) would test the text.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Kopp to Chicherin, Moscow, 28 October 1920](https://www.ww1ciphers.com/m/2742) (his count: deciphered). 54% of his words stand without brackets; our key on our transcription gives 50% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Kopp to Chicherin, Moscow, 28 October 1920](https://www.ww1ciphers.com/m/2742). 54% of the words of his text stand without brackets. Our own key on our own transcription gives 50% letter for letter. State kept: too many brackets in his own text to follow it.

## Credit order (2 January 2027)

At George Lasry's request (R0011 of `research/ww1ciphers_lasry_2027-01-02/requests.md`): Vincent Johansson is credited with a solution of 26 December 2026: the third copy of the dispatch and its reading (issue #4291).
