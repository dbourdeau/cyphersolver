# SALAMBO telegrams from Viktor Kopp in Berlin to Moscow, 1920

Status: read in part.

Three typed Polish intercepts of Kopp's Berlin–Moscow traffic under the SALAMBO indicator read as Russian under single columnar transposition, each telegram with its own order. On 30 November Kopp passes on the Berlin council's offer of peas and beans; on 7 December he relays an offer of tanning extracts in Danzig and, in a second telegram of the same day and page, a report on Urbanowicz's memorandum about a Soviet embassy in Warsaw and the resignation of the railway minister. The Moscow–Copenhagen ROSSIA telegrams are in [rossia1920](../rossia1920/NOTES.md) and Kopp's VIOLET telegram of 21 December in [violet1920](../violet1920/NOTES.md).

| Catalogue | Date (1920) | Dispatch · indicator | Correspondents | Cipher words read |
|---|---|---|---|---:|
| [6208](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=24) | 11-30 | 608 · SALAMBO 58404 | Viktor Kopp → Georgy Chicherin, for Lezhava | 27 of 61 |
| [6644](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=120) | 12-07 | 669 · SALAMBO 48463 | Viktor Kopp → Moscow, for Lezhava | 41 of 71 |
| [6645](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=120) | 12-07 | 673 · SALAMBO 90749 | Viktor Kopp → Georgy Chicherin, relaying [Łapiński] | 49 of 100 |

In all, 117 of 232 cipher words are read (50.4%). A word counts as read only when the received letters give it with nothing supplied or corrected; transmitted stops count as words (without the three stops of 6645, 46 of its 97 lexical words). Unread stretches count as one hole per L letters, rounded, where L is the mean length of the telegram's read words. `replay.py` measures these figures and checks them against profile.json. Brackets mark supplied or corrected letters and words in both languages.

## A field-post list in two parts, 17 December

[Dispatch 771](supplement-771-772/771.md) appears to match Polish field-post numbers with military units. The second reception closes with `PRODSLED`, short for “continuation follows”. [Dispatch 772](supplement-771-772/772.md) begins `PRODNOMERA`, “continuation of number”. The words that follow are damaged. The shared subject and sequence favor 771 as the antecedent.

| Catalogue | Warsaw I.301.8.660 part 6, PDF pages | Received positions | Working length | Proposed width |
|---|---|---|---:|---:|
| 6816, no. 771 | [87–89](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=87) and [93–95](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=93) | 887 and 884 | 888 | 27 |
| 6817, no. 772 | [89–90](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=89) and [95–96](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=95) | 264 and 219 | 264 | 24 |

Andrew Beling with AI agents collated the copies and proposes both column orders. GPT-6.2 Sol checked the alignments, disputed signs and projections. Daniel Bourdeau's catalogue identified the witnesses. The earlier three readings and their 117/232 word count remain Craig Vander Galien's. The column order of 772 is now confirmed: without any change it gives Russian for dispatch 565 of 24 November 1920, which has the same key number 10 (`targets/kopp1920no565`, Vincent Johansson, issue #4291). Both additions are **decoded, not read**. Their [evidence and replay](supplement-771-772/README.md) keep the transcription alternatives, literal outputs and editorial interpretations separate.

The best priority layout for 771 scored 0.327442. The primary 772 scored 0.153664 and the second copy on that frame 0.189847. All fall below our original 0.35 language-score threshold even though they exceed the corresponding fixed-order shuffle controls. The 771 grid depends on a retrospective deletion. The 772 search adapted its scoring to the preceding dispatch. Refitting with unedited 771 projections also gives the same 772 order. Neither shared layout provides a blind holdout. The exact unit assignments and the missing or extra signs are open.

## Documents

- **6208** · [Russian](telegrams/6208/reading_ru.md) · [English](telegrams/6208/translation_en.md) · [witness](telegrams/6208/witness.md). Berlin's municipal council offers peas and beans bought for the population and no longer needed, at five marks per kilogram; the quantity of fifteen million kilograms needs repairs. Kopp asks for a decision and expects payment in instalments, given the socialist majority of the council.
- **6644** · [Russian](telegrams/6644/reading_ru.md) · [English](telegrams/6644/translation_en.md) · [witness](telegrams/6644/witness.md). An offer of tanning and dyeing extracts held in Danzig from a Le Havre factory read as Dubosc, with brands and prices; the first quantity is uncertain.
- **6645** · [Russian](telegrams/6645/reading.md) · [English](telegrams/6645/translation.md) · [word alignment](telegrams/6645/words.tsv). Kopp relays a report that Urbanowicz has submitted, through Skulski, a memorandum arguing that a Soviet embassy in Warsaw would help the police trace links between local communists and Moscow, and that the railway minister [Bartel] resigned for budgetary, not political, reasons. This is the correspondent's account.

## Keys and verification

[keys.json](keys.json) gives the orders of 6208 (width 27) and 6644 (width 31; its first fitted order is kept as `initial_order_zero_based`); [frozen/key.json](frozen/key.json) gives the width-23 order of 6645 with its frozen transcription. Each order was fitted on the transcribed telegram with the Stomoniakov solver, without plaintext cribs; no 1921 message key was used. The indicator endings give the number of slots, which the grids fill (6645 after one repeated group is collapsed).

Run `python3 targets/kopp1920/replay.py` from the repository root with NumPy installed. It replays 6208 and 6644 with the shared engine of [rossia1920](../rossia1920/replay.py) (first transcription, scan collation, edits, controls, word alignment) and 6645 with its own checks (frozen inputs, independent copy, 2,000 wrong orders, planted widths 15, 23 and 25, the equal-budget shuffle and the failed 112-position masked search), then measures cipher words and holes for all three.

| Catalogue | Width | Slots | z, 2,000 keys | Edition z, 200 keys | Shuffled fit | Independent copy |
|---|---:|---:|---:|---:|---|---|
| 6208 | 27 | 404 | 14.25 | 14.75 | z 8.20 | 78 of 83 groups (collated) |
| 6644 | 31 | 463 | 15.52 | 15.27 (revised order) | z 7.55 | 91 of 93 groups |
| 6645 | 23 | 749 | 26.12 | — | delta 0.18 against 1.53 | 5 letters differ in 754 |

The typed lines of 6208 and 6644 were compared with the scans on 11 December 2026. One letter of 6208 differs from the first transcription (RECLI, p. 24, line 2; it gives социалистического); the change is in `telegrams/6208/collation.tsv` and the first transcription is in `telegrams/6208/first/`. 6644's carbon copy on p. 122 repeats the same typing and is not an independent witness.

## Transcription doubts

- Six signs at 771, compact positions 591–596 - read: all six preserved on the literal tapes, final sign omitted on the fitted grid only. Checked: image, decode, transcription. The service total suggests one surplus position but cannot identify it.
- Groups of unequal length on pp. 90 and 96 of 772 - read: SLDV, ?ECZRA and TALV on the primary. Checked: image, decode, transcription. The second-only projection leaves unsupported positions masked.

- RECLI (6208, p. 24, line 2, group 11) - read: recli; checked: image, decode, transcription; the third letter is a typed c, which gives социалистического.
- OGOCI and ESEAS (6208, p. 24, lines 7 and 8) - read: ogoci, eseas; checked: image, decode; the fourth letter of OGOCI is a c open on the right and the first of ESEAS is overtyped; стоп stays bracketed in both places.
- ipoho, kax, booe, uory (6208, p. 24) - read: one ipoho dropped, kax dropped, booe and uory masked; checked: image, decode, transcription; adjacent duplicate, heavily overstruck short group, and two malformed internal groups.
- HMZMM and LNNUE (6644, p. 120, lines 5 and 8) - read: hmzmm, lnnue; checked: image, decode, transcription; at full resolution the typed letters are as first read.
- aeaio / ksgbt, yyr (6644, p. 120) - read: split at the five-letter boundary; short final group kept; checked: image, decode, transcription; the carbon on p. 122 has the same typing.
- 6645, p. 121, line 6 - read: ta?is; checked: image, decode, independent transcription; the overstrike is unresolved on the primary copy; the independent copy reads talis, giving полиции; the count leaves it open.
- 6645, p. 121, line 7 - read: svvcv svvcv; checked: image, decode, independent transcription; both transcribers record an immediate repetition; collapsing one group gives the 749 positions of the indicator.
- 6645, pp. 120–121 - read: five differences in 754 positions; checked: image, decode, independent transcription; the edition uses the primary copy.

## Prior readings

No earlier reading of the three telegrams was located in the searches recorded in [PRIOR_ART.md](PRIOR_ART.md). British decrypts (GC&CS, HW 12 at The National Archives), the Soviet foreign-trade files and the Polish cabinet files are unchecked, so `prior_solution.exists` stays "unknown".

## Remaining gaps

- 6208, 6644 and 6645, letters wrong in the received text (for example стоп typed stcp and step, [Дюбоск] typed dubosc, dukosc and dubbosc, [двести?] typed gvesti) - blocker: needs-physical-access; the typed letters were compared with the scans and are as transcribed; the transmitted letters can come only from another witness (the Soviet file copy in Moscow, or a British intercept in TNA HW 12); the 6644 carbon repeats the same typing.
- 6208, the letters of the short groups BOOE and UORY - blocker: needs-physical-access; both are typed with four letters, so a letter was lost in reception and the groups stay masked; only another witness can restore them.
- 6645, the overstruck letter in TA?IS and the names supplied in brackets ([Лапинский], [Бартель]) - blocker: illegible; the overstrike is unresolved on the only typed copy.

## Escalation

- [x] siblings — Compared no. 669 (6644) and no. 673 (6645) on the same page and day, and the carbon of 669 (p. 122); replaying the 6645 order on no. 672 of the same date gave no reading.
- [x] clear-pages — Checked the typed headings, indicators, closings and relay notes on pp. 24 and 120–122.
- [x] known-keys — Compared the Stomoniakov, Voikov and Lejava orders of 1921 and the other SALAMBO telegrams; no shared order.
- [x] print — Searched the Soviet diplomatic and Soviet–German document editions and the Soviet–Polish volume listed in PRIOR_ART.md; Nowik (2010) and *Bitwa o Ukrainę* were not checked; HW 12 needs an archive order.
- [x] key-rebuild — Fitted each order; planted widths and 2,000 wrong orders for each; the 6644 order was revised after an independent review and both orders are kept.
- [x] retry — Compared every typed line of 6208 and 6644 with the scans (11 December 2026) and the independent transcriptions of all three.

## Sources and credit

The intercepts are held by the Central Military Archive of the Military Historical Bureau (CAW-WBH), Warsaw, Division II records I.301.8.660. The links lead to public archived WBH PDFs; no scan reproductions are included. [Scan references and PDF digests](sources.tsv).

Daniel Bourdeau and the Cyphersolver project catalogued the intercepts. Marek Grajek described the archival collection, and Michael Peterson identifies SALAMBO as a historical system. The columnar solver, Russian corpus and controls come from the 1921 Stomoniakov study by tttzqw with Gemini 4 Carbon; the orders here were fitted separately. [Stomoniakov study](../stomoniakov1921/NOTES.md) · [Grajek](https://ecp.ep.liu.se/index.php/histocrypt/article/download/158/114/57) · [Peterson, *Before BOURBON*](https://www.nsa.gov/portals/75/documents/news-features/declassified-documents/cryptologic-quarterly/Before_Bourbon.pdf).

For the three counted readings, AI tools (Codex, Claude, Gemini) were used under Craig Vander Galien's direction: Codex transcribed, fitted and edited the telegrams, Gemini made the independent transcriptions and reviews, and Claude compared the typed lines with the scans. Responsibility for this submission rests with Craig Vander Galien. Please credit him for these readings.

## Write-up check (11 December 2026)

- The site page was written from this file and profile.json; every figure on it was recomputed from them. No new search, key attempt or escalation step was run for the page.
- Statistical token-key test: recorded as not applicable (transposition; the letters are unchanged). The controls are those in the table above.
- No crop of the scans is on the page: the reuse terms of the CAW-WBH PDFs are not stated and no copy is held in the repository, so the page links the public archived PDFs and shows the cipher as transcribed text.
- `replay.py` is this folder's own check script, not a `docs/_replay.py` adapter (no `mechanical()` or `reading()`), so `python docs/_replay.py kopp1920` cannot run it.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Viktor Kopp to Georgy Chicherin, 17 December 1920](https://www.ww1ciphers.com/m/15313) (his count: 53 of 53 (deciphered)). 36% of his words stand without brackets; our key on our transcription gives 36% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Viktor Kopp to Georgy Chicherin, 17 December 1920](https://www.ww1ciphers.com/m/15312). 38% of the words of his text stand without brackets. Our own key on our own transcription gives 31% letter for letter. State kept.
- [Viktor Kopp to Georgy Chicherin, 17 December 1920](https://www.ww1ciphers.com/m/15313). 36% of the words of his text stand without brackets. Our own key on our own transcription gives 36% letter for letter. State kept: no higher state by our count.
