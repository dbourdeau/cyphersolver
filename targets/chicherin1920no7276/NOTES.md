# SALAMBO dispatch 7276, catalogue 6889

Status: in progress

Georgy Chicherin to Viktor Kopp, 1 November 1920. Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, **I.301.8.660 part 6, f. 712, PDF p. 12 upper**. The typescript names Kopp at Unter den Linden 11, Berlin, under a Moscow wrapper dated 2 November. It shows radio no. 290, SALAMBO and closing indicator 49266, followed by dispatch no. 7276 and Chicherin's name. The other original 7276, catalogue 6642, runs Berlin to Moscow on 13 December. [Archive facsimile](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=12) · [Catalogue 6889](https://cyphersolver.com/solve/6889.html) · [Wrapper](evidence/wrapper.md)

## Transcription doubts

Two independent transcriptions of one typescript agree on 247 of the 256 positions both read as letters. The first preserves 268 visible positions including eight masks, in seven rows. The image shows four short chunks when `KR IO` is grouped, both separately typed `PIGVA` tokens, six letters in `SKESEB`, and the isolated O-like mark before 49266. The 267-position endpoint stops before that mark. The other reader also measured one blank pitch between R and I, which makes a 269-position working grid. Its 268 visible positions include six masks. The visible variants remain as read. Particularly clear divergences include `OOQPI/OOCPI`, `PLSOR/PISOR`, `TEUYS/TEUVS` and `LVCOA/LYCOA`. [Literal and alternate endings](ink.txt) · [Second reader's grid](cold-grid.txt) · [Image adjudication](evidence/adjudication.tsv)

The preferred model starts with 268 positions. It groups `KR IO` without supplying a letter at that step. It folds one of two identical `PIGVA` groups, removes the fifth letter from `SKESEB` to make `SKESB`, supplies one mask in each of the four short groups, and preserves the terminal O. The ledger uses the second copy of `PIGVA` as the excluded group for source position tracing. Either produces the same fitted input. That gives **268 − 5 − 1 + 4 = 266**, with 12 masks. All six excluded printed cells remain in the diplomatic stream. The preferred mask sites produce `?WA?J XUK?I KRI?O TK?NM`. All four insertions are model choices. The one measured gap falls between R and I in `KR IO`, giving `KR?IO`. The preferred mask sits one pitch farther right. A neighboring high-scoring layout uses `K?RIO`. Both the reason for the visible irregularities and the function of the final round type in the historical wire remain open. [Layout and key](key.json) · [Position trace](evidence/provenance.tsv) · [All alternatives](recovery/library-layouts.tsv)

## Projection and reading

The earliest coherent width-21 fit survives as the `restore4` trial. It puts all four masks at the ends of their short groups and omits the final B in `SKESEB`. Its reading of the request predates the historical comparison. The preferred projection agrees at 256 of 266 positions. The same frozen rank and edits applied to the second image reading give `BRONSKOMU`, `VXVENU` and `KANTOROV?CH` at the disputed passages. Its measured-gap variant also gives these strings. This is a transfer across independent readings of the same image, conditional on the edits. It strengthens the likely Bronsky and Vienna readings and makes Kantorovich more plausible. The X boundary and the missing letter in the surname remain editorial questions. The second courier and Moscow are supported by both fits. [First reading](evidence/first-reading.md) · [Span comparison](evidence/span-comparison.tsv) · [Second-reading transfer](evidence/cold-transfer.tsv) · [Provisional edition](PROVISIONAL.md)

The historical parallels concern the library and the people involved. In his memoir Trotsky reports leaving the library in Vienna, eventually receiving it and donating it to an unnamed learned institution in Moscow. Ottokar Czernin's diary records an offer to forward the books on 10 January 1918. Verena Moritz's work independently places Mieczysław Broński in Vienna in 1920 and documents his courier traffic to Moscow. *Moskva–Berlin* documents Boris Ilyich Kantorovich's diplomatic-courier role. The historical reader found the Vienna and courier context before opening the projection and made the Kantorovich comparison afterward. These sources provide no same-wire plaintext or independently dated November shipment. [Trotsky's memoir, chapter 31](https://marxists.pages.dev/archive/trotsky/1930/mylife/ch31.htm) · [Czernin's diary](https://www.gutenberg.org/cache/epub/18160/pg18160-images.html#Page_235) · [Moritz, pp. 63–67](https://www.residenzverlag.com/en/media/download/10401#page=58) · [Courier department, doc. 51 n. 3](https://djvu.online/file/U7anxGkeJ4X5I)

## Why this is more than a working order

The strict word count is low: 12 of 45 words exact (27%), while 186 of 254 letter units are exact (73%; `docs/_replay.py --check`). Most misses come from the typescript's own irregularities (a repeated group, a six-letter group, four short groups) and the four masks we insert there. Across those breaks the projection still gives one connected instruction: pass a message to Bronsky [in Vienna?], at Comrade Trotsky's request arrange for his library to be sent to Moscow, part of it with the courier and the rest with the next courier. The same order on the second, independent transcription gives `BRONSKOMU`, `VXVENU` and `KANTOROV?CH` (0.823 per position, 247 of 266 positions agree). The best of 39 shuffled refits at the same width and budget scores 0.208, against 0.696. The subject also matches what is independently recorded: Trotsky's library was left in Vienna and later reached Moscow, Broński was in Vienna in 1920 and sent couriers to Moscow, and Kantorovich worked as a diplomatic courier ([PRIOR_ART.md](PRIOR_ART.md)). We therefore offer the order as a provisional key for this dispatch, not as an attempt only. The text stays **decoded, not read**.

## Remaining gaps

- Intended 266-position layout — blocker: illegible. The actual lengths and causes of the apparent type errors remain uncertain.
- Exact wording, addressee identification and sign-off — blocker: illegible. The likely route and names rely on a conditional projection and the historical parallels. No confirmed reading of the carrier's name, timing phrase or sender of the inner request.
- Period clear copy or same-order message — blocker: needs-physical-access. The closest specific contextual correspondence is Broński's 3 November report, Archive of Foreign Policy of the Russian Federation **04/1/1/5, ff. 19–25**. The cited parts discuss political reporting. The full text and any library transfer record remain unchecked.

The Polish interception staff made the surviving typescript. Daniel Bourdeau's 8 December catalogue work identified and vetted it. Craig Vander Galien and collaborators' readings of distinct SALAMBO messages and tttzqw's Stomoniakov corpus and transliteration are credited as precedents. The exact 19 inputs to the scorer are listed with hashes. Andrew Beling with AI agents contributed the image readings, conditional key, editorial reading and controls. Sol high performed the image, linguistic and packaging comparisons. No same-dispatch prior solution was identified in the held comparison or the documentary search. [Source receipt](sources.tsv) · [Model sources](recovery/source-hashes.txt) · [Historical sources](evidence/history-sources.tsv) · [Replay](RECOVERY.md)

The frozen historical memo is retained as a record of what was known before comparison. The final historical check cites Verena Moritz's *Gegenwelten*, and dates the letter carrying the editorial excerpt from Broński's no. 158 to **12 May 1921**. The dates and roles above use the checked final references. [Frozen memo](evidence/independent-history.md) · [Checked sources](evidence/history-sources.tsv)

## Escalation

- [x] siblings — the other dispatch numbered 7276 (catalogue 6642, Berlin to Moscow, 13 December) is a different message. No second copy of this one has been identified.
- [x] clear-pages — read the headings, wrappers, indicators, closes and service numbers on the leaves; they set the modelled length (see the witness section above).
- [x] known-keys — on 13 December 2026 the 53 column orders known in this traffic (SALAMBO, ROSSIA, VIOLET, Stomoniakov, Voikov, Lejava and the other Warsaw fits) were applied unchanged to the literal tape. None read it (best −0.581 per cell). This order, applied to the other 109 Warsaw tapes, read none of them (best −0.129).
- [x] print — searched the documentary editions and the Trotsky, Czernin and Moritz sources in PRIOR_ART.md; no same-text edition. Broński's 3 November report (AVP RF 04/1/1/5, ff. 19–25) is unchecked and needs archive access.
- [x] key-rebuild — ciphertext-only fit, width 21 on 266 positions: 0.696 per position against 0.208 for the best of 39 shuffled refits (RECOVERY.md).
- [x] retry — two independent image transcriptions, enlarged rereads of the disputed groups, and the fixed order replayed on both transcriptions (see Transcription doubts).
- [ ] independent witness — a second reception, the Soviet outgoing copy (Archive of Foreign Policy of the Russian Federation) or a GC&CS decrypt (The National Archives, HW 12) would test the layout and the key. Not yet available.

## Model attribution

GPT-6.2 Sol (high) handled transcription, independent reading and evidence checks. GPT-6.3 Astra (high) coordinated the research, ran the column searches and checked the proposed key and submission.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Georgy Chicherin to Viktor Kopp, 1 November 1920](https://www.ww1ciphers.com/m/15307) (his count: deciphered). 35% of his words stand without brackets; our key on our transcription gives 30% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Georgy Chicherin to Viktor Kopp, 1 November 1920](https://www.ww1ciphers.com/m/15307). 35% of the words of his text stand without brackets. Our own key on our own transcription gives 30% letter for letter. State kept.
