# Kopp’s SALAMBO dispatch 409

Status: in progress. Dispatch 409 is read in part since 2 January 2027 (25 of the 43 words of George Lasry's text stand on our own key); folio 838 is decoded, not read. SALAMBO 36171 (catalogue 9201, dispatch 9018) is read in part: 21 of 26 words as received (80.8%), the rest one letter away.

The provisional reading reports a notice from Solomon about a transfer of ten million German marks in Kopp’s name, then asks for a weekly transfer of ten million, probably marks. The last clause probably refers to forty million previously requested for purchases already made. It appears to exclude the earlier request from the proposed weekly amount. Some letters underlying that distinction remain uncertain. [Literal output](decryption.txt) · [Russian reading](reading-ru.md) · [English translation](translation.md)

## Witness and transcription doubts

Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660 part 6, f. 801, PDF p. 101. The header names Chicherin in Moscow and identifies a repeat of Kopp’s dispatch **409 of 29 October 1920**. The separate stamp gives Toruń receipt **5 January 1921 at 20:46** and blue office number **134**. The service sequence says SALAMBO and begins with 36284 across a line break. The number repeats before the Kopp sign-off. A separately headed Moscow radio no. 310 on p. 136, dated 6 November 1920, requests repetition of 409 among other traffic that could not be deciphered. The surviving cipher body is the January repeat of the October dispatch. [Repeat](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=101) · [Repeat request](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=136) · [Source record](sources.tsv)

The first complete transcription records **284 positions in 57 groups**, with 281 visible letters and three masks. The interior `CCC 50 CCC` after group 33 is retained in the group ledger as a service-like mark outside the cipher stream. Terminal LNXE has four letters. The cold image reader initially counted 283 positions, reading row 2 group 7 as SDIS. Enlarged review found two joined initial S strokes and read SSDIS. The reviewed 284-position stream agrees with the earlier stream at 277 visible positions, has one unmasked conflict at wire 171 (M/N), and has six positions masked in at least one transcription. Its projection preserves the main subject but retains damaged words. The package keeps the two equal-length streams and the 283-position failed projection. OCR did not return usable text. [Full group ledger](evidence/groups.tsv) · [Cold and reviewed groups](evidence/cold-proof/groups.tsv) · [Inked alternatives](evidence/cold-proof/variants.tsv)

The fitter used the first complete transcript and retained masks at wire 6, 184 and 246. A language-first sight review favors N, M and R respectively. The image-first rereading favors N, with the other two masks retained. These map to projection 122, 252 and 249. The alternative stream and both glyph reports preserve disagreements at other coordinates. In particular, the pristine-looking ink group SOROK is a ciphertext group. Projected SO?OK comes from different groups. [Position trace](evidence/TRACE.tsv) · [Projection comparison](evidence/cold-proof/projection.tsv) · [Earlier glyph alternatives](evidence/INK_VARIANTS.tsv)

## Recovery and exact forms

Width 23 scored 1.051361582 with the 284-position stream. The highest of 39 fixed-width shuffled refits scored 0.236658450. An unpadded 283-position repeat check gave −0.144132, and the reviewed 284-position stream gives 1.046248 under the same order. The frozen segmentation gives 26 exact lexical spans, 15 requiring repair and three unresolved across 44 non-marker spans in the preferred projection. The original and reviewed streams preserve uncertainty in the first name, weekly transfer wording and closing amount. Both the candidate key and the text remain provisional. The profile class is `not read`, with the display marked `decoded, not read`. [Recovery and controls](RECOVERY.md) · [Frozen spans](evidence/reading-freeze/FROZEN_SPANS.tsv)

## Two further intercepts under the 409 order

The unchanged order has also been proposed for [6953](https://github.com/dbourdeau/cyphersolver/pull/2128). On two additional Warsaw leaves it gives the following provisional readings. On 13 December neither entered a reading count; 36171 does since 28 December (next section). The 409 transcription, key and recovery evidence are unchanged.

- [SALAMBO 36171](related/READING.md), 19 November 1920, probably no. 9018. A request for assistance for Vasilyev. The 170 grouped positions failed and remain in the evidence. An independent transcription included the detached H, giving the length 171 indicated by the service number. A mask in place of H also works. The language score alone prefers T by a narrow margin.
- [Folio 838](related/cold-reading.md), second sheet. The sender seems to request money for internees. Each transcription favors a 273-cell layout with an inferred opening gap of 20. The gap and apparent amount remain conjectural. There is no basis to identify it with the payment in 409.

[Sources, ink and sensitivity tests](related/README.md) · Run `python3 -IB related/replay.py` from this folder. The Polish radio staff copied the messages. Andrew Beling with AI agents compared the witnesses. These are related applications of one order.

## SALAMBO 36171 read again (Bryce Adams, 28 December 2026)

Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 5, f. 684, PDF p. 124 (lower), Karakhan to Kopp, 19 November 1920, number 9018, catalogue 9201. Bryce Adams with Antigravity (Gemini) sent a third transcription (issue #4817, CC BY 4.0) and the order of 6953, which is the order of 409. The issue does not name the reading of 13 December in [related/READING.md](related/READING.md), which is the first one and is Andrew Beling's. The two agree sentence by sentence.

The new copy differs from the earlier ones in six places, and the scan supports it in all six (review, 28 December): r, not z, in *sdret, xarlt, vrole, orixt* (the same small r stands in the clear words *praes* and *november* on the sheet), and the two overwritten letters t in *iiity* and e in *vrole*, which were left open. So the surname at the beginning is *Verhovskogo*, Verkhovsky, not Vezhovsky, and *telegrammu, oktiabria, proshu* and *iavliaetsia* are whole. The detached *h* belongs to the cipher: with it the length is 171, as in the indicator.

[Transcription](9201/transcription.md) · [ciphertext](9201/ciphertext.txt) · [output of the key](9201/decryption.txt) · [words](9201/reading.tsv) · [reading](9201/reading.md) · [English](9201/translation.md) · `python 9201/decode.py --check`

## Remaining gaps

- SALAMBO 36171, five words with one corrected letter - blocker: workable. ta (na), dvadyatq, soobscaa, naoi, sodeisivie: one wrong or lost letter each, clear on the sheet, so they are slips of the sending or the reception.
- Folio 838, missing opening and amount - blocker: workable. No opening sheet was located. The 20 leading slots are fitted. The proposed sum and unit require repairs and do not identify a payment in 409.

- **Ink.** SDIS in the blind first pass gives a failing 283-slot projection. Enlarged examination supports SSDIS. The M/N conflict and all ink masks are still visible in the alternate transcriptions, and the fitted wire retains three masks.
- **Language.** LEJOVE suggests a message for Lezhava and CTTO could give Otto with a correction. Both stay qualified. The body reports a transfer notice. The precise weekly wording and the relation of the last clause to the previously requested sum are still uncertain. The visible first amount’s denomination does not supply an independently established denomination for the final forty.
- **External witness.** The Soviet outgoing file and British decrypts remain uninspected at dispatch level. The Moscow repeat request, Solomon’s later memoir and the two contemporary context dispatches supply separate evidence. Those sources leave the wording of 409 open. [Prior reading](PRIOR_ART.md) · [Context](CONTEXT.md)

## Escalation

- [x] siblings — the unchanged 409 order reads SALAMBO 36171 (probably 9018) and folio 838 (see Two further intercepts). It is also proposed for 6953 in #2128. Moscow radio no. 310 asks for the repeat of 409.
- [x] clear-pages — read the headings, wrappers, indicators, closes and service numbers on the leaves; they set the modelled length (see the witness section above).
- [x] known-keys — on 13 December 2026 the 53 column orders known in this traffic (SALAMBO, ROSSIA, VIOLET, Stomoniakov, Voikov, Lejava and the other Warsaw fits) were applied unchanged to the literal tape. None read it (best −0.561 per cell). This order, applied to the other 109 Warsaw tapes, read none of them (best −0.075). The exception is 36171: on its literal 170 positions the order scores −0.075, but on the 171-position stream with the detached H it scores 0.936, and none of 9,999 order and 9,999 letter controls reached it (related/README.md).
- [x] print — searched the 1959 *Dokumenty vneshnei politiki SSSR* vol. III, the 1971 Soviet–German edition, the 2011 *Moskva–Berlin* collection and Nowak's study of the Kopp reports, with the DECODE and cipher bibliographies. No same-text edition was found (PRIOR_ART.md).
- [x] key-rebuild — ciphertext-only fit, width 23 on 284 positions: 1.051 per position against 0.237 for the best of 39 shuffled refits (RECOVERY.md).
- [x] retry — two independent image transcriptions, enlarged rereads of the disputed groups, and the fixed order replayed on both transcriptions (see Transcription doubts).
- [ ] independent witness — a second reception, the Soviet outgoing copy (Archive of Foreign Policy of the Russian Federation) or a GC&CS decrypt (The National Archives, HW 12) would test the layout and the key. Not yet available.

## Credits

The Polish receiving staff made the surviving intercept. Daniel Bourdeau’s catalogue identified the dated dispatch and earlier repeat request. Andrew Beling directed the contribution. GPT-6.3 Astra (high) ran the original key searches and selected-width shuffle refits. GPT-6.2 Sol (high) made the ink transcriptions and image checks, froze the bilingual interpretation, checked the documentary context, and replayed the controls. The two ink passes are separate evidence records by the same model. The reference language model inherits corpus and transliteration from tttzqw with Gemini 4 Carbon and includes related readings by Craig Vander Galien and collaborators. The memoir gives its own participant account and receives separate credit. [Sources and contribution scope](PRIOR_ART.md)

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Kopp, Berlin, to Chicherin, Moscow, 29 October 1920](https://www.ww1ciphers.com/m/2744) (his count: deciphered). 63% of his words stand without brackets; our key on our transcription gives 58% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Kopp, Berlin, to Chicherin, Moscow, 29 October 1920](https://www.ww1ciphers.com/m/2744). State raised from "decoded, not read" to "read in part": our own key gives 25 of the 43 words letter for letter ([ww1ciphers_6893.md](ww1ciphers_6893.md)).
