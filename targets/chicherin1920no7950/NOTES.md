# Chicherin’s SALAMBO dispatch 7950

Status: read in part (upgraded 2026-12-25: control z = +9.15, 61/76 lexical units exact, order reused unchanged on salambo1920no764, PR #3862 pending)

Georgy Chicherin’s provisional reading tells Viktor Kopp that three cipher telegrams sent to Nauen for Leandrov, Berlin, were intended for onward transmission to Belgrade. Chicherin says a telegram in the clear is being sent to cover the matter. Roza Mavrikievna Radek asks to have a relative sent to Moscow urgently. The ending reports trouble with one cipher telegram and successful deciphering of another. [Literal projection](decryption.txt) · [Russian reading](reading-ru.md) · [English translation](translation.md)

## Witness and transcription doubts

Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660 part 6, ff. 836–837, PDF pp. 136–137 upper. The copy heading gives Kopp–Berlin, Moscow 6 November 1920 and radio no. 310. The signed close gives Chicherin, 5 November 1920 and dispatch **7950**. The purpose of the later heading date remains open. The clear preamble requests repeats of 297 of 14 October and 380, 394, 406 and 409. The last digit of 380 is heavily inked. The cipher begins at BYSXA after the SALAMBO spoken digits 35526. Its continuation runs from GPERO to NVQSA. The last written group is HOVMN. A 1-shaped stroke and 526 stand before the signed close. A rule separates the next dispatch, 7970. [Opening leaf](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=136) · [Closing leaf](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=137) · [Source record](sources.tsv)

The full wire transcription has **105 groups and 523 positions**, with 521 legible letters and two stain masks. Two groups have four visible letters, OQSE and TVIN. A small dot follows OQSE. Both letters under the stain in AEA?? stay masked. R and O are possible visual readings. Enlarged inspection after the first searches changed QAICE to QAIEE at literal position 19 and STRAP to STVAP at position 401. The E and V map to EGO and LITVINOV in the preferred output. The first transcripts and the corrections remain in the dossier. [Final group ledger](evidence/groups.tsv) · [First stream](evidence/ciphertext-first.txt) · [Scan and model position map](evidence/position_trace.tsv)

## Recovery and exact forms

The preferred model has 26 ragged columns and 526 positions. Three masks represent inferred slots before OQSE, before TVIN and after HOVMN. The paired masks in AEA?? represent unresolved ink. These two kinds of masks are distinguished in the positional ledger. The header and trailer motivate the 526-slot hypothesis. The provisional order scores 1.16341074 per position, with −0.01252059 the highest among 39 shuffled refits at that width and search budget. Earlier and competing formats are present in the recovery records. The best competing short-group layouts score 1.16046 and 1.15545. [Rank and mask ledger](key.json) · [Recovery and full commands](RECOVERY.md)

The bilingual interpretation was frozen from the first projection before the fit or historical research files were consulted by the reader. The preferred Russian segmentation has **61 exact lexical spans**, 14 repaired spans and one possible initial, 76 lexical units in all. Three STOP and two ABZAC words are service tokens here. Seventeen X/XX separator spans, a loose Q and an isolated mask are also excluded. The five leading tail placements at the preferred rank agree in 521 of 526 positions. Fifty-two exact lexical forms agree across the five best tail placements and all five corrected paired-group placements. This is an internal diagnostic on a provisional fit. The profile class is now `read in part` (2026-12-25): `fraction_read` 0.803 = 61 exact of these 76 lexical units; `docs/_replay.py` checks a separate 10-word / 63-unit sample, all exact. [Frozen bilingual reading and limits](evidence/frozen-reading/FIRST_READING.md) · [Lexical spans](evidence/frozen-reading/FIRST_SPANS.tsv) · [Stability by span](evidence/word_stability.tsv)

## Remaining gaps

- **Layout.** The two short groups and terminal length indication leave multiple credible placements for the three absent positions. The preferred third mask and its alternatives come from the score. A second copy could settle where the letters belong.
- **Wording and serials.** The stain still obscures two possible letters. 691 has malformed number words in the preferred fit. The final 692 has three exact number words in that fit, but DVA varies in the close alternatives. The first useful number comparison is a matching incoming copy of Kopp’s wires, independent of the separate clear preamble. The forms RAPPORTA and LEANDROVU are legible in the projection. Rapport’s possible initial K, and Nina’s and Leandrov’s identities, are unresolved. Historical sources establish Roza Radek’s name and the operating radio station at Nauen.
- **External witness.** The Soviet outgoing file and British diplomatic decrypt volumes have not been checked at document level. The printed diplomatic editions yielded no clearance of this body. There is still no second witness of dispatch 7950 itself, but the same order, unchanged, reads a second dispatch (`salambo1920no764`, Cat. #12128; PR #3862, pending at the time of writing). [Prior art and archive routes](PRIOR_ART.md)

## Escalation

- [x] siblings — the same leaf continues with dispatch 7970. No second copy of 7950 has been identified. Its clear preamble asks for repeats of 297, 380, 394, 406 and 409; 409 survives as the January repeat (kopp1920no409) under a different order.
- [x] clear-pages — read the headings, wrappers, indicators, closes and service numbers on the leaves; they set the modelled length (see the witness section above).
- [x] known-keys — on 13 December 2026 the 53 column orders known in this traffic (SALAMBO, ROSSIA, VIOLET, Stomoniakov, Voikov, Lejava and the other Warsaw fits) were applied unchanged to the literal tape. None read it (best −0.589 per cell). This order, applied to the other 109 Warsaw tapes, read none of them (best −0.117).
- [x] print — searched the 1959 *Dokumenty vneshnei politiki SSSR* vol. III, the 1971 Soviet–German edition, the 2011 *Moskva–Berlin* collection and Nowak's study of the Kopp reports. No same-text edition was found (PRIOR_ART.md).
- [x] key-rebuild — ciphertext-only fit, width 26 on 526 positions: 1.163 per position against −0.013 for the best of 39 shuffled refits (RECOVERY.md).
- [x] retry — two independent image transcriptions, enlarged rereads of the disputed groups, and the fixed order replayed on both transcriptions (see Transcription doubts).
- [ ] independent witness — a second reception, the Soviet outgoing copy (Archive of Foreign Policy of the Russian Federation) or a GC&CS decrypt (The National Archives, HW 12) would test the layout and the key. Not yet available.

## Credits

Polish radio intercept staff copied the signal. Daniel Bourdeau’s catalogue survey identified the dispatch and its continuation. Andrew Beling directed the contribution. GPT-6.3 Astra (high) ran the original column searches and controls. GPT-6.2 Sol (high) transcribed both leaves, settled two scan corrections, independently interpreted the fitted text and packaged and reran the evidence. The recovery inherits the frozen Russian corpus and transliteration from tttzqw with Gemini 4 Carbon and uses earlier projected texts from Craig Vander Galien and collaborators, among other contributors. Their related SALAMBO dispatches are distinct. [Attribution and prior readers](PRIOR_ART.md)

## Verification Upgrade (2026-12-25)
- `control.py`: observed external 58-bigram score 0.40698 vs width-26 permutation null 0.24488 +/- 0.01771: z = +9.15, 0/5,000 ties (p < 0.0002), on the 526-position padded wire.
- The same order, unchanged, reads `targets/salambo1920no764` (Cat. #12128, indicator 35770), closing the earlier gap about reuse on another dispatch.
- Single denominator: 61 of 76 lexical units exact (`fraction_read` 0.803); the 100 rows of FIRST_SPANS.tsv also hold 22 markers and 3 uncertain spans.
