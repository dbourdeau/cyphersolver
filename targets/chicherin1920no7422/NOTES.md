# Chicherin’s SALAMBO dispatch 7422 to Kopp

Status: in progress

Polish High Command Division II, Central Military Archive of the Military Historical Bureau, Warsaw, **I.301.8.660 part 6**, pencil folios **589–590**, PDF pp. **7–8**. On the first Toruń form the black sheet mark is 707 and blue service mark is 2299. The routing address gives Kopp at Unter den Linden 11, Berlin, radio number 293, and SALAMBO. The form records reception on **3 November at 19:50**. The second sheet has mark 708, the same 2299, and the signed Chicherin close with **2 November 1920** and dispatch **7422**. The spoken heading and the written close give **00846**. These fields are outside the cipher body. [Opening sheet](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=7) · [Closing sheet](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=8) · [Catalogue 6887](https://cyphersolver.com/solve/6887.html)

The literal body has **837 positions in 168 groups**, with nine uncertain characters. The two sheets contribute 434 and 403 positions. It begins `LOKOQ IKPEC OTASA` and ends `NSOKT`. The marginal `YIOEK` opens the second sheet. The first capture had seven masks and differs at eight positions from the final ink reading. The revised ledger preserves the four short groups, the six-letter `HSAYWS`, exact boundaries and both freezes. [Revised ledger](evidence/frozen/ink/6887-ledger.tsv) · [First ledger](evidence/frozen/ink/6887-ledger-first.tsv) · [Eight ink revisions](evidence/ink-revisions.tsv)

## Transcription doubts

- `ACE?O` and `SMO?Y` (7.5.3 and 7.5.7) - read: I or L at the fourth position of the former, E or Q in the latter. The first has a loop above the baseline and the second has a dark overwrite.
- `HIES`, `MIRA`, `MNSU`, and `VTPI` are four-letter groups. A dot before `HIES` is separate. The other three have underline marks. `HSAYWS` is a six-letter group, including the W at ink position 289.
- `RAOV?` and `?RIXK` (7.9.6 and 7.9.8) - read: K or E at the final position in the first. In the second the ink looks like `t(l)rixk(t)`. The five-position baseline may be `TRIXK`, with possible altered endpoints.
- `B?IOE`, `I??EL`, `QWER?`, and `NA?RI` (8.5.5, 8.7.8, 8.8.7, 8.10.1) - alternatives include P/R, WZ/NR, E/L and D/K respectively. The two positions in `I??EL` were initially read as NR and masked after crop review.
- The service figure’s interpretation as an original length is a working inference. The spacing between `HOWNI` and `MITOA` on the image is ordinary.

[Full line transcription](evidence/frozen/ink/6887-lines.tsv) · [Ink-to-projection trace](evidence/position-trace.tsv)

## Proposed recovery and interpretation

The selected frame takes the four short groups to five cells by appending masks. It omits the visible W from `HSAYWS` for modeling only. That gives **840 cells** with 13 masks. Six more masks at normalized offset 655 give the **846-cell** model, after observed position 652 between `HOWNI` and `MITOA`. The ragged width is 28. In the selected-width comparison the observed model scores **0.87905762**, and the best of 39 shuffled refits scores **−0.17926763**. With the rank fixed, offset 656 is slightly better at **0.88042383**. The top five placements share **838/846** positions. [Fit, earlier trials and controls](RECOVERY.md) · [Framing ledger](evidence/normalization.tsv)

The provisional projection has an exact surname `XROPPX` and phrases consistent with official powers to negotiate, talks in Berlin and general rights for churches. It appears to describe a position taken by the sender about Archbishop Eduard von der Ropp and negotiations with the Catholic Church. His claims about a Catholic International and the Vatican are allegations in the telegram. October documents independently establish the identity and policy topic. The opening, several connective phrases, and the final condition remain damaged. [Parallel sources and limits](PRIOR_ART.md) · [Original reading freeze](evidence/frozen/reading/FIRST_READING.md) · [Marked Russian](reading-ru.md) · [Marked English](translation.md)

The freeze called `AGENTAMI` an exact anchor. The literal projection reads `AOGENTAMI`, and this proposal stays out of the exact-anchor list. After the cold freeze the neighboring 7423 projection supplied a local comparison for reading `PUHTG` as conjectural `PUSTG` (“let him”). The marked updated rendering adopts this as a possible Berlin instruction. `TMRHKA` may be a corrupted punctuator. The closing `ITSLIURASAMARAIMETHAKOWPO` remains open, including the suggestion that it refers to the Curia taking a position. [Literal projection](decryption.txt) · [Explicit editorial changes](evidence/editorial-edits.tsv) · [Anchor check](evidence/anchors.tsv)

## Remaining gaps

- Missing cells, their placement and the interpretation of 00846 require independent evidence. The supplied normalization makes no ink correction to the 837-position transcription.
- The opaque opening and closing, the optional Berlin imperative and other repairs need a parallel of dispatch 7422 or a reliable clear text. The 2005 Vatican correspondence publication (*Istoricheskii arkhiv* 2005, no. 1, pp. 56–104) has not been checked: no accessible copy was found on 13 December 2026.
- The selected-width controls use this one wire. The 7423 and 7424 texts have separate headers and closes. Neither provides a verified continuation or an unchanged-key confirmation.

## Escalation

- [x] siblings — dispatches 7423 and 7424 of the same day are on the neighbouring sheets. They use other orders and give no textual join (PRIOR_ART.md).
- [x] clear-pages — read the headings, wrappers, indicators, closes and service numbers on the leaves; they set the modelled length (see the witness section above).
- [x] known-keys — on 13 December 2026 the 53 column orders known in this traffic (SALAMBO, ROSSIA, VIOLET, Stomoniakov, Voikov, Lejava and the other Warsaw fits) were applied unchanged to the literal tape. None read it (best −0.673 per cell). This order, applied to the other 109 Warsaw tapes, read none of them (best −0.104).
- [x] print — searched the Soviet diplomatic and Soviet–German editions named in PRIOR_ART.md; no same-text edition. Not checked: Odintsov and Chernobaev, *Istoricheskii arkhiv* 2005, no. 1, pp. 56–104 (Chicherin's Vatican correspondence); no accessible copy was found on 13 December 2026.
- [x] key-rebuild — ciphertext-only fit, width 28 on 846 cells: 0.879 per cell against −0.179 for the best of 39 shuffled refits (RECOVERY.md).
- [x] retry — two independent image transcriptions, enlarged rereads of the disputed groups, and the fixed order replayed on both transcriptions (see Transcription doubts).
- [ ] independent witness — a second reception, the Soviet outgoing copy (Archive of Foreign Policy of the Russian Federation) or a GC&CS decrypt (The National Archives, HW 12) would test the layout and the key. Not yet available.

## Attribution

Daniel Bourdeau’s catalogue identified and vetted the dispatch. The Warsaw archive preserves the Polish intercept copy. **GPT-6.2 Sol (high)** transcribed the two sheets, independently read the supplied projection, investigated historical comparators and replayed the evidence. **GPT-6.3 Astra (high)** coordinated the work and ran the column searches and original controls. Andrew Beling directed the work with AI agents. [Related work and credits](PRIOR_ART.md)

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Georgy Chicherin to Viktor Kopp, 2 November 1920](https://www.ww1ciphers.com/m/15306). 50% of the words of his text stand without brackets. Our own key on our own transcription gives 31% letter for letter. State kept.
