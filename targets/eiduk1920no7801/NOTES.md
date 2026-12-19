# Eiduk’s procurement instructions in SALAMBO 7801

Status: in progress

A provisional 26-column order on 531 modeled positions yields Russian procurement instructions signed `EIDUK`. The text concerns tyres and inner tubes in Hamburg, rubber boots for coal miners, prices in marks and priority dispatch alongside greatcoats. The likely quantities are **[45,000 pairs?]** and **[4,500 pairs?]**, with letter repairs in both phrases. The text is filed as **decoded, not read**. [Literal projection](decryption.txt) · [Russian draft](reading-ru.md) · [English translation](translation.md)

## Warsaw witness

The Central Military Archive of the Military Historical Bureau, Warsaw, preserves the two leaves in Polish High Command Division II, **I.301.8.660 part 6, folios 832–833, PDF pp. 132–133 upper**. Page 132 gives `Kopp-Berlin`, `moscou nr. 48 radio 4.11.20.` and `nummer 299 salambo`. The spoken figures give **24531**, and the last `odin` sits at the beginning of the first body row. An arrow to II after `OESLI` leads to the continuation `OSPHT` below II. The close after `IPGOR U` repeats **24531** and gives **3 November 1920**, **7801** and `tchitcherin`. The lower record on p. 133 is the separate dispatch 7796. [First leaf](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=132) · [Continuation](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=133) · [Image checksum](sources.tsv) · [Catalogue 6702](https://cyphersolver.com/solve/6702.html)

## Transcription doubts

Two separately frozen Sol high image passes agree on **526 letters**, **105** five-letter groups and the separate closing **U**. The first leaf supplies 420 positions in 17 rows. The continuation supplies 106 in five rows. The small dots and slants recorded in the mark ledger have no letter positions. The U is a visible letter before the service check. The opening `IGARA` follows `ODIN`. The page gives ordinary spacing between `XYOEE` and `KAEXT`. The five proposed slots after cell 260 are an inference from layout tests. They are absent from both manuscript transcriptions. [First rows](evidence/first-rows.tsv) · [Cold rows](evidence/cold-rows.txt) · [Marks](evidence/manuscript-marks.tsv) · [Group ledger](evidence/manuscript-groups.tsv)

The body gives `EIDUK` at the end. The opening `EIDKKA` requires K→U for the genitive. The two occurrences of Rykov’s apparent name, `RYKGVA` and `PYKOVA`, require separate repairs. `GWRTLER` could be Gürtler, `I X RADI` may mean “and Radi,” and `EI?MONT` could give Эйсмонт with an S fill. These fragments leave the people’s exact identities and roles open. `NARKOMVNESHT?RG` suggests Наркомвнешторг with an editorial O. [Position trace](evidence/position-trace.tsv) · [Frozen annotation](evidence/frozen-reading.md)

The number words `SOROK PIATY TYSIACK` and `CLETYRE S POLOVINOI TYSIACH` support the two proposed quantities with repairs. `STO SOROK MAROK` projects directly in the provisional order. The following `SIE` has a clearly copied E, so [CIF?] requires a repair. Franco, Reval and Hamburg are visible in the other price clause. Exact terms, actual order amounts and the last funds clause remain uncertain.

## Recovery and replay

The unpadded search of widths 11–34 missed a connected reading. Its highest real score was **0.0991821** per cell at width 26. The indicator’s last three digits, **531**, support exploring five extra positions. Two other Warsaw copies, 7796 and 6911, have indicators ending in their literal lengths, 155 and 309. The width-and-offset search found a real score of **0.978349** with a width-26 rank and five unknowns after wire 260. The selected-width run reproduces that projection with a best score of **−0.0453066** in 39 shuffled refits. Both rank and group-boundary insertion are refitted in each shuffle. The comparisons condition on the settings tested on this message. [Recovery recipe and tables](RECOVERY.md)

The unchanged rank gives the best group-boundary score at **260**. Allowing all offsets, **258** is best at **0.9892016** and changes four projected cells. The top five offsets share **523 of 531** cells. The 260 version remains the primary projection so the original search, frozen reading and source coordinates stay aligned. Masks and proposed repairs remain visible. [Offset table](recovery/offset6702.tsv) · [Literal projection](decryption.txt)

The stock replay uses the 83 editorial lexical spans in the frozen division. It excludes 26 stop and X markers, marks repairs and leaves open names and phrases unresolved. The supplied prepositions and conjunction in the prose edition have no wire positions. The span counts describe agreement with the mechanical projection. [Stock comparison](replay.tsv) · [Replay restorations](evidence/replay-restorations.tsv)

## Remaining gaps

- The five unknown letters and their locations remain open. The service indicator supports investigating the 531-position model.
- The exact quantities, the second shipping term, the identities linked to the offers and the final funds clause remain provisional.
- An independent repeat, clear original or period key would test both the layout and the institutional details.

Daniel Bourdeau’s catalogue project identified the exact leaves and clear routing. Polish interception staff preserved the cipher copy. Andrew Beling with AI agents contributed the provisional ciphertext-only rank, both manuscript transcriptions and the draft bilingual reading. [Earlier work](PRIOR_ART.md)

## Escalation

- [x] siblings — dispatch 7796 on the lower half of p. 133 and dispatch 6911 are separate messages under other indicators. Their indicators end in their literal lengths (155 and 309), which motivated the 531 model. No second copy of 7801 has been identified.
- [x] clear-pages — read the headings, wrappers, indicators, closes and service numbers on the leaves; they set the modelled length (see the witness section above).
- [x] known-keys — on 13 December 2026 the 53 column orders known in this traffic (SALAMBO, ROSSIA, VIOLET, Stomoniakov, Voikov, Lejava and the other Warsaw fits) were applied unchanged to the literal tape. None read it (best −0.637 per cell). This order, applied to the other 109 Warsaw tapes, read none of them (best −0.067).
- [x] print — searched the published diplomatic material and Nowak's study of the Kopp reports; no same-text edition (PRIOR_ART.md).
- [x] key-rebuild — ciphertext-only fit, width 26 on 531 positions: 0.978 per position against −0.045 for the best of 39 shuffled refits (RECOVERY.md).
- [x] retry — two independent image transcriptions, enlarged rereads of the disputed groups, and the fixed order replayed on both transcriptions (see Transcription doubts).
- [ ] independent witness — a second reception, the Soviet outgoing copy (Archive of Foreign Policy of the Russian Federation) or a GC&CS decrypt (The National Archives, HW 12) would test the layout and the key. Not yet available.

## Model attribution

GPT-6.2 Sol (high) handled transcription, independent reading and evidence checks. GPT-6.3 Astra (high) coordinated the research, ran the column searches and checked the proposed key and submission.
