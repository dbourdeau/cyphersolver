# Chicherin’s SALAMBO dispatch 8870

Status: in progress

The Warsaw intercept preserves **984 letters in 197 written groups**. A provisional 33-column order yields an editorial reading in which Chicherin discusses the press report of Kopp’s interview with Pinsker, requests a public refutation, turns to cipher personnel and asks about French naval activity. The profile records the text as `decoded, not read` (read in part since 2 January 2027, with the fuller text in `ww1ciphers_6699.md`). [Article](WRITEUP.md) · [Literal output](decryption.txt) · [Russian reading](reading-ru.md) · [English translation](translation.md)

## Witness and transcription doubts

The Polish intercept copy is CAW-WBH I.301.8.660 part 6, ff. 826–827, PDF pp. 126–127. The heading gives Kopp at Berlin, Moscow on 4 November 1920, radio number **303**, SALAMBO and the spelled indicator **26984**. The arrow to II and the next leaf’s II link the cipher body. The dated close gives **26984**, dispatch **8870**, and Chicherin’s name. A separate pencilled **253** has an unestablished function. [Opening leaf](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=126) · [Continuation and close](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=127) · [Source record](sources.tsv) · [Literal wrapper](evidence/wrapper.md)

Page 126 has 505 letters in 101 groups across 17 rows. Page 127 has 479 in 96 groups across 19 rows. The transcriber kept the handwritten group lengths, including `NPVS` (4), `AEAAIX` (6) and `UEIC` (4). A pencil strike touches the foot of the `J` in `QRZJP`. The letter retains its dot and descender. The small dot after `PSSXE` is recorded as nonalphabetic ink. The later projection-first reader inspected both pages, including their openings, the end of p. 126 and the three irregular groups on p. 127. The full group ledger reassembles mechanically to the solver input. [Ink notes](evidence/ink-notes.tsv) · [Physical rows](evidence/rows.tsv) · [Group ledger](evidence/groups.tsv)

## Provisional order and reading

The observed fit reached 1.007418981 per position at width 33. The best of 39 additional shuffled refits at that width scored −0.163248878. The complete width screen and selected-width search are supplied along with model inputs and a recipe. The width was selected on the same telegram used to fit the order. The round-trip verifies input preservation. The shuffles measure the behavior of this search and model on the same letter multiset. Transfer to a separate message remains untested. [Key](key.json) · [Search and replay](RECOVERY.md)

The first language pass used only the fitted projection. Its full ledger covers **165 spans and 984 positions**. The 143 non-marker spans comprise 79 exact (414 positions), 59 needing repair (492) and 5 unresolved (36). Twenty-two marker spans account for 42 more positions. Several spans contain damaged or uncertain words, so these are editorial units. The repository comparator checks the 79 exact units and carries the other 64 as holes. The Russian and English editions retain the proposed sense. The positional trace connects each literal to the original group and in-group position. [Frozen bilingual reading](evidence/frozen-reading.md) · [Span ledger](evidence/frozen-spans.tsv) · [Positional trace](evidence/trace.tsv)

The frozen title string `DASHIDESHEFOLK` and the date and surname led to the 30 July 1920 issue of *Dos Yiddishe Folk*. Its interview report names Pinsker and Kopp and corroborates the sequence of topics in the opening passage after the fit and freeze. That sequence comes from the local research records. The hashes preserve the files, but cannot independently date the discovery. The newspaper attributes its report to the Jewish Correspondence Bureau. The later request for a refutation, cipher-staff discussion and closing fleet question are readings from the fitted telegram. Keep the names `JIBEIKO`, `JENU` and `IOHELIA` and the final `CGOI` open. [Newspaper article](https://www.nli.org.il/en/newspapers/?a=d&d=dydflk19200730-01.2.32) · [Prior publications and scope](PRIOR_ART.md)

## Credits

Polish radio intercept staff made the surviving copy. Daniel Bourdeau’s catalogue identified the intercept and its continuation. Pinsker’s interview and the Jewish Correspondence Bureau report predate this work. Andrew Beling directed the research and contributed the transcription, provisional key and editorial reading with AI agents. The recovery drew on earlier SALAMBO work by Craig Vander Galien and collaborators, and on the model and transliteration precedent of tttzqw with Gemini 4 Carbon in the Stomoniakov work. [Catalogue 6699](https://cyphersolver.com/solve/6699.html) · [Kopp traffic](https://cyphersolver.com/kopp1920.html) · [Stomoniakov study](https://cyphersolver.com/stomoniakov1921.html)

GPT-6.2 Sol (high) made the transcription and projection-first editorial reading in separate passes, identified the newspaper after the freeze, and packaged and verified the evidence. GPT-6.3 Astra (high) coordinated the research and ran the initial column searches and control checks.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Chicherin, Moscow, to Kopp, Berlin, 4 November 1920](https://www.ww1ciphers.com/m/2751) (his count: deciphered). 74% of his words stand without brackets; our key on our transcription gives 56% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Chicherin, Moscow, to Kopp, Berlin, 4 November 1920](https://www.ww1ciphers.com/m/2751). State raised from "decoded, not read" to "read in part": our own key gives 83 of the 147 words letter for letter ([ww1ciphers_6699.md](ww1ciphers_6699.md)).
