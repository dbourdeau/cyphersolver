# SALAMBO 671

Status: in progress. The column order yields fragments of connected Russian. It is confirmed by a second message: without any change it gives Russian for dispatch 504 of 18 November 1920, which has the same key number 01 (`targets/grzhebin1920no504`, Vincent Johansson, issue #4291). The reading and translation remain provisional.

Catalogue 6757 preserves Viktor Kopp’s radiogram 671 to Georgy Chicherin, dated 7 December 1920. The Polish reception copy is held in the Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660 part 7, f. 907 upper, PDF p. 67. The Polish form records a 9 December receipt of the Nauen-to-Moscow transmission and gives the service mark W.70. The spoken check normalizes to `01265`, which also precedes the typed closing `KOPP. AR. AR.` The lower dispatch on the same form is serial 676. [Archive leaf](https://wbh-wyszukiwarka.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=67) · [Catalogue 6757](https://cyphersolver.com/solve/6757.html)

## Typed body and conditional layout

The first image transcription gives 55 five-position groups and twelve masks. Positions 231–240, body row 6 fields 2–3, are visibly overstruck. Their underlying letters resemble the earlier row 5 fields 5–6, which the later collation reads `TOIXE XMOAD`. A dark dash-like mark follows the overstrikes. The working 265-cell layout omits only these two groups and agrees with the count suggested by the final three check digits. The scan leaves the operator’s exact intention and some individual glyphs open. [First ink groups](frozen/ink-groups.tsv) · [Independent collation](frozen/collation-groups.tsv)

The ciphertext-only search fitted a ragged width-26 rank on the 265-cell omission stream. The frozen fitted projection has ten masks. The later preferred image readings reduce that to two at the same rank. There are nine cell changes across eight spans. The only non-mask change is O to C in the disputed `OVTOO` / `OVTCO` group on row 3. The fitted and recollated projections stay separate. [Rank](key.json) · [Frozen fit input](frozen/fit-input.txt) · [Preferred later input](ink-rechecked.txt) · [Exact change ledger](frozen/changes.tsv)

The extended fit scores 0.663487 per cell. The strongest of 19 matched shuffled refits scores 0.314569. At the fixed rank, the full 275-cell stream loses all five exact anchors. An independently refitted width-26 screen of the full stream returned 0.160957 under its smaller screening budget. The extended comparison is conditional on selected width and layout. The overstrike, indicator, and phrase evidence converge on the reduced stream while the deletion remains a documentary hypothesis. [Search details](RECOVERY.md) · [Full-stream fixed-order negative](frozen/failed-275.txt)

## Transcription doubts

- Row 1 field 3 (raw 11–15) - read: SIANN - checked: image, decode, transcription. Pale S-shaped opening. The catalogue gives IIANN.
- Row 1 field 6 (raw 26–30) - read: NOEZR - checked: image, decode, transcription. Second character has an oval without an evident separate stem.
- Row 3 field 2 (raw 96–100) - read: ZN??S - checked: image, decode, transcription. Central impressions overlap. ZN?ES and shorter ZNMS remain alternatives.
- Row 3 field 3 (raw 101–105) - read: OOHXH - checked: image, decode, transcription. Two round initial impressions. The second O is clearer.
- Row 3 field 4 (raw 106–110) - read: QSSCO - checked: image, decode, transcription. Lower right stem favors Q. Multiple impressions remain.
- Row 3 field 7 (raw 121–125) - read: OVTCO - checked: image, decode, transcription. Fourth letter is narrower and more open at right than the fifth letter O.
- Row 4 field 7 (raw 166–170) - read: RERIV - checked: image, decode, transcription. Dark last cell shows a V-like impression with a second rounded stroke.
- Row 5 field 5 (raw 201–205) - read: TOIXE - checked: image, decode, transcription. Median stroke favors E in the darker last cell.
- Row 5 field 6 (raw 206–210) - read: XMOAD - checked: image, decode, transcription. Crossed diagonals favor X. The short lower stroke may be secondary.
- Row 6 field 2 (raw 231–235) - read: possible cancelled repeat {?OI??} - checked: image, decode, transcription. Overstruck apparent repeat of row 5 fields 5 and 6. Preserve in the 275-position views.
- Row 6 field 3 (raw 236–240) - read: possible cancelled repeat {?M?A?} - checked: image, decode, transcription. Overstruck apparent repeat of row 5 fields 5 and 6. Preserve in the 275-position views.
- Row 7 field 1 (raw 271–275) - read: OSECA - checked: image, decode, transcription. A-like outline beneath a heavier second impression.

## Reading

The separate projection-only reading highlights a telegram via Reval, a key written `NIMA`, and a nonexistent page cited by the cipher department. The sender relays a renewed inquiry about travel. A likely surname is Bronsky, with Blonsky equally close to the damaged Latin string. The final routing probably reads via Berlin, with several alphabetic repairs. The phrase `POEZDKI V POEZDKU` is physically distributed over distinct retained cells. Its repeated lexical material is preserved as a semantic gap. [Frozen reading](frozen/BLIND.md) · [Full word alignment](frozen/positions.tsv) · [Ink coordinates](frozen/source-alignment.tsv) · [Russian edition](reading-ru.md) · [English translation](translation.md)

The edition credits **13 direct words of 38** in the fitted reading. The 22 restorations and three open positions yield 25 holes under the stated strict convention. The seven protocol spans are outside the count. The post-fit O in the proposed preposition and the resolved `STOP` remain in the collation ledger. The counts refer to the separately frozen reading baseline. Sol high performed the image transcriptions, independent linguistic reading and local fixed-rank and numeric checks with Andrew Beling directing the work. [Restorations](restorations.tsv) · [Replay](replay.py)

## Remaining gaps

- Overstruck repeat and row 3 fields. Blocker: illegible. The physical and quantitative evidence favors the reduced layout, with the original handling and two middle positions open.
- Surname, repeated travel phrase and final routing. Blocker: illegible. The candidate edits leave substantive alternatives. [Comparison of restorations](frozen/restoration-alternatives.tsv)
- Independent repeat receipt or clear counterpart. Blocker: needs-physical-access. The consulted local records distinguish the upper dispatch and the adjacent serial 676. No matched second reception is identified. [Earlier work](PRIOR_ART.md)

## Escalation

- [x] siblings — Verified the separate lower dispatch on the same leaf and screened same-series catalogue and target records.
- [x] clear-pages — Checked the service text boundaries and the existing catalogue vetting of the exact dispatch.
- [x] known-keys — Applied the three published SALAMBO message orders to both 671 layouts. All six comparisons returned zero exact anchors. [Transfer check](recovery/prior-transfer.tsv)
- [x] print — Reviewed the existing exact-serial catalogue vetting and recorded its limits in [Prior art](PRIOR_ART.md).
- [x] key-rebuild — Compared both body hypotheses, screened widths, and extended the conditional fit with matched shuffled controls.
- [x] retry — Replayed the separately collated stream and checked word-level alternatives without promoting contextual repairs to exact words.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Kopp, Berlin, to Chicherin, Moscow, 7 December 1920](https://www.ww1ciphers.com/m/2767) (his count: deciphered). 40% of his words stand without brackets; our key on our transcription gives 40% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Kopp, Berlin, to Chicherin, Moscow, 7 December 1920](https://www.ww1ciphers.com/m/2767). 40% of the words of his text stand without brackets. Our own key on our own transcription gives 40% letter for letter. State kept: no higher state by our count.
