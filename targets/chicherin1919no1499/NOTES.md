# Moscow to Litvinov, December 1919 · dispatches 1499 and 1577

Catalogue 6238 and 9475. Partial readings with the same 22-column order.

## Dispatch 1499 from Chicherin, 7 December 1919

The telegram reports a decree restricting export of art and antiquities, describes General Glazenap’s activity at Narva and proposes moving the talks. The British consul at Reval agrees to forward radio messages. The last sentence may concern receipts from Lyngby. The decree is likely the one issued on 19 September 1918. The telegram gives the day and month. [Published decree](https://docs.historyrussia.org/ru/nodes/12501).

[Russian reading](reading_ru.md) · [English translation](translation_en.md) · [Mechanical decryption](decryption.txt) · [Alignment and word counts](alignment.tsv).

### Cipher and key

The sender wrote transliterated Russian across a grid and sent down the columns in a permuted order. The final three digits of indicator 22550 give 550 positions. A ciphertext-only search recovered the 22-column order. Five-letter radio groups can cross column boundaries. The [key](key.json) records the alignment separately from the permutation. The digit indicator is the only one on these sheets. The 22-column permutation is distinct from the orders published for the later [ROSSIA traffic](../rossia1920/NOTES.md).

The edition accounts for all 550 positions, with 11 marked unknown. Of 90 words, 51 are intact, 28 corrected and 11 doubtful. The 39 holes include the split in uedeli and the withdrawal of `[?выясним]` (group 40 cell 2, `nnulv`/`rmulv`, a class A four-minim ambiguity in `second_look.tsv`) alongside `[?квитанции]` (`manoc`, group 63 cell 5, also class A), leaving zero class A doubts counted exact. The corrected words contain 35 changed or supplied cells. Three terminal x cells are padding. The other x cells delimit names. One delimiter before Narva is supplied from a received g and appears as [x]. The count includes the transmitted word стоп and excludes the name markers, padding and clear routing text.

Run `python targets/chicherin1919no1499/replay.py` to reconstruct the stream from the page files, decrypt and re-encipher all positions and measure the words against the displayed reading. `check_order.py` compares the full key with random orders and every single swap using the published Stomoniakov evaluation corpus through the ROSSIA replay. These controls compare permutations for the chosen alignment.

## Dispatch 1577, series 77, 15 December 1919

The opening reports fighting near Narva and Kiev, the capture of locomotives and railway cars, and a surprise raid on two headquarters. The key gives *штабы конкорпуса Мамонтова и сводгруппы* exactly. The next name comes out as `shkure`. Shkuro is plausible. The heading names Litvinov in Copenhagen. Attribution to Chicherin rests on the route and related messages. No signature survives on these copies.

[Russian reading](9475/reading_ru.md) · [English translation](9475/translation_en.md) · [Grid](9475/decryption.txt) · [Alignment](9475/alignment.tsv) · [Receptions side by side](9475/collation.tsv) · [Catalogue 9475](https://cyphersolver.com/solve/9475.html).

The [station 11 manuscript](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=78) by Folkman, CAW-WBH I.301.8.653/2, supplies the complete opening ([p. 78](9475/page078.txt), [p. 79](9475/page079.txt)). The [ciphertext](9475/ciphertext.txt) incorporates seven letters from other receptions and two revised c-hook readings on these sheets. [Choices](9475/choices.tsv) lists each change against the earlier F text. Its typed relay on pp. 67–68 is a derivative witness. The Wilno fragment on pp. 19 and 75 has 30660 and a different radio number. Its groups agree sufficiently to place it at the beginning. The fragments on p. 120 fit groups 22–34, 36–42 and 69–73, with a possible omission at 35. A dash in a comparison column means no coverage. A question mark records a doubtful sign. Short and long groups in the comparisons retain their lengths. Page 121 gives the date and number after the continuation.

### Reading the opening with the 1499 order

The [order recovered for 1499](https://github.com/dbourdeau/cyphersolver/pull/2006) fits without adjustment. Read the six groups of each column downwards in the order in [key.json](key.json), then take the rows across. The older file’s indicator, page list and alignment edits belong to 1499 alone. The final digits of 40660 give 660 cells, filling 30 rows of 22. Group 132 supplies the fifth column in the last five rows. The manuscript block ends `sstog vtbbt`, the relay `sstop vtbbt`. The last g in the manuscript gives `svodgruppy` with the p in group 12. Taking the relay’s final p instead gives `svodpruppy`.

The following `vtbbt` occupies the position of a repeated indicator before the continuation notice. Its repeated letters fit the pattern of 40660, though the precise numeral convention is uncertain. Stopping one group early or including both groups spoils the grid. An early trial of the continuation failed its control. A later alignment gives passages of Russian, but the last two columns remain uncertain. The edition ends with the fragment `star`. Neither the translation nor any count includes the continuation.

On the earlier F transcript, the 1499 order scored above 2,000 random orders and all 231 single swaps on the complete opening (z = 18.57). These comparisons test the order at the chosen boundary. The second look at the manuscript came after the text was visible. This is an internal check with no claim of a preregistered test.

Of 96 words, 74 read exactly, 14 have repairs and eight remain doubtful. The Russian compound Полтавско-Харьковском counts as a single hole. Three м. abbreviations and the transmitted стоп count. The 24 separators stay outside the count. The [word ledger](audit.tsv) shows the zero-based ranges, including every withheld word, for both telegrams.

### What the other copies add

The collation follows one cross-station rule applied identically here and in dispatch 1576: an unambiguous letter from an independent second reception (Wilno on pp. 19 and 75, or station 16 on p. 120) may replace an erroneous letter inside a multi-letter word whose remaining letters already stand intact (excluding lone single-letter words beside a doubtful passage); conversely, re-reading a tight stroke on the main manuscript never overrides a clear conflicting letter in an independent reception.

Under this rule, the two independent Wilno copies (pp. 19 and 75) supply `sicrr` at group 19: `четырнадцатое` (cell 52, group 19.3) rests on the two Wilno copies rather than on Folkman's p. 78 hook alone, and the final `r` of `sicrr` helps the first front heading (while `mtdf` is too short to place `f` securely). The Wilno copies also give `rsvis` (group 2.2, `s` in `перестрелка`), `atjoc` (group 3.5, corroborating `c` in `Паричи`), and `phuks` (group 6.2, `h` in `Бирюча`). Station 16 (p. 120) gives the final `t` of `Погост` (32.4, `chltt`), the `h` of `Паричи` (33.5, `nvm?h`) and the `b` of `бой` (39.5, `aiiib`). The transmitted word before `бой` is the usual abbreviation `арт.` Compare the full adjective earlier in the text. The unit `в.` and direction `сев.` recur in a longer form or the same form at the next positions of this kind. The intended number near Bobruisk remains in doubt. The name between separators reads `olsa`. [Shalai’s memoir](https://vgulage.name/books/shalaj-i-i-iz-bezdny-temnyh-sil/) places that river by Klichev.

On pp. 78–79 Folkman often closes the upper hook of `c`. The [measurements](9475/loops.tsv) record the white space in the loop of every `c` or `e` on the earlier transcription (embedded PDF image, origin at upper left, red channel below 125, 145 or 165 in a 100-pixel square). Small hooks enclose at most 59 pixels and the other loops at least 155, but the test is retrospective and is not used where an independent reception disagrees or the stroke stays ambiguous: only 3.5 (`Паричи`, corroborated by Wilno `atjoc`) and 49.4 (inside the still-repaired hole `[двоеточие]`) are taken from Folkman's sheet. Group 4.4 (`oovep`, offsets 392–399 `[двадцать]`) stays bracketed because Wilno pp. 19 and 75 clearly write open-loop `e`; group 89.5 (`imave`, offsets 533–540 `[двадцать]`) stays bracketed because the p. 79 stroke does not clearly separate `c` from `e` with no second witness. At 53.5 and 130.4 the manuscript still has `c` in place of the `e` one might expect.

The [Radio-ROSTA summaries in Krasnyi Ural](9475/press.tsv) run in a different order and contain additional details. [16 December](https://permnewspapers.ru/wp-content/uploads/2017/07/ural-1919-12-16-137.pdf#page=1) separates Poltava and Kharkov. [17 December](https://permnewspapers.ru/wp-content/uploads/2017/07/ural-1919-12-17-138.pdf#page=1) reports the crossings and the raid and has a singular headquarters where this wire has a plural. The next report concerns Starobelsk. No words from the summaries have been inserted into the decryption.

### The Hughes instrument

The wire of 7 December has x iuza x at positions 283–288. These delimiters and the discussion of the negotiations suggest the Hughes telegraph. Compare the [Estonian treaty provision](https://dvp.sssr.su/II.pdf#page=345) for direct telegraph service and the [Latvian delegation request](https://dvp.sssr.su/II.pdf#page=424) in Documents of Soviet Foreign Policy II. Both use the genitive Юза. Neither reproduces this telegram. Reading the following eoche ue deli as an announcement that it had yet to be provided requires one change in each word. No credit for those changes. The с after возстановить may be the first letter of a longer word. At the end, the last stroke of manoc was formerly read e, and this operator’s writing does not give the same test as Folkman’s.

OpenAI Codex compared the manuscripts and press reports under Craig Vander Galien’s direction and updated the count and replay. Earlier reviews concern the previous transcription.

## Transcription doubts

- DOENT, VDIZN PSZSX CNZSX, SLNOP (pp. 63–64) - read: doent, vdizn pszsx cnzsx, slnop; checked: image, decode, transcription; enlarged scans resolve the letter shapes better than the first readings.
- OVATN lub (ORATN) (p. 64, second group) - read: oratn in the grid; checked: image, decode; the clerk gives both alternatives explicitly.
- PSZSX / CNZSX (p. 63, groups 7–8) - read: both in the page transcription; checked: image, decode; the groups differ in two positions. The grid retains PSZSX. A repeat is one possible explanation.
- Join after LVIXX and underlined VXIEI (p. 63) - read: five unknown cells after LVIXX; checked: image, decode; the position of the five cells is inferred. The clerk underlines VXIEI. The grid places it across ten positions as `??vxiei???`. This expansion is an alignment hypothesis.
- .OKED (p. 64) - read: ?oked for the grid; checked: image, decode; the initial dot leaves one position unknown.
- rmulv / nnulv (p. 63, group 40, cell 2) - read: kept doubtful as [?выясним].; checked: image, decode, transcription; the four minims before u-breve do not separate r+m from n+n (class A in second_look.tsv).
- manoc (p. 64, group 63, row 3 column 1) - read: final letter kept doubtful ([?квитанции]); checked: image, decode, transcription; this operator's closing stroke does not cleanly separate c from e (class A in second_look.tsv).

- 1577, groups 4, 8 and 9 (p. 78) - read: oovep, liyul, mdnos; checked: image, decode, transcription; the first o exits high, the i is dotted and the descender from the line above crosses d. The relay has aovep. The Wilno copy supports oovep and the ending nos.
- 1577, groups 12, 15–16, 31, 48 (p. 78) - read: xczup, irlam aodna, ezeov, pnlou; checked: image, decode, transcription; the p has an ascender, irlam has an insertion mark and the last u a breve. The relay confirms the insertion, z and u.
- 1577, groups 50–51 (p. 78) - read: auxna rtoxa; checked: image, decode, transcription; crossed strokes without i dots give two delimiters. The relay has six letters in rtoixa.
- 1577, groups 59, 74, 80, 83 (p. 79) - read: pvvmi, invrm, papex, depyw; checked: image, decode, transcription; the relay also has pvvmi. The shoulder of r, e loop and double trough of w favor these readings. The relay has papax, which would give raiona in place of raione. The w leaves scw unresolved by the key.
- 1577, groups 95, 116, 126 and 128 (p. 79) - read: iizad, iamri, bzste, rlioi; checked: image, decode, transcription; the oval in iizad occupies one position where the relay prints iizecd. The m has three arches. The crossed t gives Mamontov. The o stands between dotted i signs.
- 1577, groups 130 and 132 (p. 79) - read: poica, sstog; checked: image, decode, transcription; the tall p in poica contrasts with the final g in sstog. The latter has the shape of g in rrgyy. The relay ends sstop. The collation records all 17 changes to the manuscript transcription.
- 1577, 9475/choices.tsv (7 cross-reception letters from Wilno pp. 19/75 and station 16 p. 120, plus 2 Folkman c hooks at 3.5 and 49.4) - read: as listed in [9475/choices.tsv](9475/choices.tsv); checked: image, decode, transcription; `четырнадцатое` (19.3) rests on the two Wilno copies (`sicrr`), `Паричи` (3.5) is corroborated by Wilno `atjoc` and Folkman's hook, and `rsvis`, `phuks`, `chltt`, `nvm?h`, `aiiib` are confirmed on the Wilno and station 16 scans. Both `[двадцать]` cells (4.4, where Wilno clearly writes `oovep`, and 89.5, ambiguous on p. 79) stay bracketed.

## Remaining gaps

- Earlier prohibition (`lonsee`), the class A four-minim word (`vyiasnim`), a possible delay in negotiations (`zsnaogivaiut`), the words after Юза (`eoche ue deli`), and the subject of “did not send” (`?w`) - blocker: needs-physical-access. A clean copy or another reception could resolve these words and the last c in manoc (p. 64, group 63).
- `s mosiveu il` in the Curzon clause - blocker: needs-physical-access. The letters do not establish an object for “restore”. The reading leaves the three positions doubtful.
- Letter differences in the 28 bracketed words, the supplied name delimiter, and the uncertain group placements - blocker: needs-physical-access. A parallel reception, Soviet file copy or contemporary decrypt could resolve them.

- 1577, the remaining Belarusian names and distance, the first front heading, the unit near Piriatin, Shkuro and the corrected words marked in the alignment - blocker: needs-physical-access. No surviving comparison here resolves the full wording. The Soviet file copy or a contemporary decrypt could do so.
- 1577, final star - blocker: too-short. Starobelsk fits the published report but the first block contains only four letters.

## Escalation

- [x] siblings — Compared the catalogue of I.301.8.653. The later Moscow–Copenhagen [dispatch 1586](../chicherin1919no1586/NOTES.md) uses a 20-column order. Dispatch 1499 uses 22 columns. The later dispatch supplies neither a matching order nor a clear copy of this telegram.
- [x] clear-pages — Checked both sheets, the heading and closing, and the handwritten alternative on the continuation. No key table or gloss for this telegram is transcribed with either sheet.
- [x] known-keys — Compared the reconstructed key against the accepted and pending ROSSIA orders. Every one has a different width.
- [x] print — Searched the editions and indexes listed in [PRIOR_ART.md](PRIOR_ART.md). The December file in British series HW 12 is catalogued by British serial and requires the decrypts themselves for comparison.
- [x] key-rebuild — Reconstructed the full grid and reversed the permutation. The collation records changes against the earlier transcription.
- [x] retry — The enlarged sheets were re-read after the key search. The word alignment records the supplied and unresolved places.

For 1577 the comparison included the 1499, 1586 and 1576 orders, the other receptions listed above, the group search across all six parts of file 653 and the military and diplomatic editions in [PRIOR_ART.md](PRIOR_ART.md). No gloss, complete parallel plaintext or key sheet for the opening surfaced. The British catalogue does not identify the Soviet serials. The underlying HW 12/2 decrypts and Moscow originals were unavailable for comparison.

## Sources and credit

Central Military Archive, Military Historical Bureau (CAW-WBH), Warsaw, Division II of the Polish Supreme Command, I.301.8.653/2, PDF pp. 63–64. Field radio station no. 1 recorded the intercepted message. [Page 63](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=63) · [Page 64](https://web.archive.org/web/20200703160304id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_653_2.pdf#page=64) · [Cyphersolver catalogue 6238](https://cyphersolver.com/solve/6238.html).

Daniel Bourdeau and contributors catalogued the Polish intercepts. The columnar search and controls build on the Stomoniakov work by tttzqw with Gemini 4 Carbon. [Stomoniakov study](../stomoniakov1921/NOTES.md).

AI tools were used under Craig Vander Galien’s direction. Claude Fable 5.2 transcribed the sheets, recovered the order and made the reading. OpenAI GPT-6.3 Astra checked the order and the proposed readings against the images and plaintext grid. OpenAI GPT-6.2 Sol prepared the edition and its reproducibility checks. Craig Vander Galien takes responsibility for the submission.

Daniel Bourdeau with Codex grouped the series 77 receptions in [the catalogue survey](https://github.com/dbourdeau/cyphersolver/pull/2206). Craig Vander Galien’s dispatch 1499 supplies the key. The controls use the ROSSIA replay and the Stomoniakov corpus prepared by tttzqw with Gemini 4 Carbon from Russian Wikipedia (contributors, CC BY-SA 4.0). For 1577, OpenAI Codex transcribed and tested the intercept and prepared the reading, translation and replay. Google Gemini 4 Neon checked the five pp. 78–79 c-loop crops and the Wilno and station 16 scans against controls. Craig Vander Galien directed and reviewed the original work; no human collation of this revision is claimed.
