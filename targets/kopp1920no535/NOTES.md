# SALAMBO 535, catalogue 6892

Status: in progress

A provisional width-29 order gives Viktor Kopp’s account of a military convention involving Petliura and Savinkov. The package records the observed manuscript positions, alternative ink readings and conditional masked layout. The text state is **decoded, not read**. [Projection](decryption.txt) · [Russian](reading-ru.md) · [English](translation.md) · [Article](WRITEUP.md)

## Witness

Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, **I.301.8.660 part 6, ff. 799–800, PDF pp. 99–100**. The Toruń forms bear circled 1 and 2 and blue **133**. The heading gives the repetition of radiogram **535 of 22 November 1920** for Chicherin, Moscow. The receipt date and time are **5 January 1921, 20:46**. SALAMBO **20960** and a clear STOP precede `EMCOM RAEPS`. The cipher ends `OIINV RXQIW` before the separate **20960 — Kopp ar kkk** close. The leading summary and body preserve the sender’s statements about the convention. [Source references and checksum](sources.tsv) · [Service and ink remarks](evidence/marks.tsv)

## Transcription doubts

- The primary transcript has **944 positions in 189 groups**, with nine unknown letters. Its only short group is `SVSP`, p. 100, body row 3. Four `CCC 50/100/150/200 CCC` marks and two crossed or deleted forms stay outside the stream and are retained in the ledger. Corrections above `VUX?X`, `SQMRE`, `RNMAW`, `TRENS` and `LZXAX` have separate notes. [Primary rows](evidence/ink-primary-rows.tsv) · [Group ledger](evidence/groups.tsv) · [Marks](evidence/marks.tsv) · [Primary doubts](evidence/doubts.tsv)
- The cold image pass has **943 positions, 189 groups and seven masks**. Its `CTAK` was collated to `CTALR` at group 127 before the matched-width comparison. The first version and all 47 differing raw groups are retained, with **143 of 189** groups agreeing after the length correction. Applying the same candidate to the 944-position collated cold tape changes **51** projected positions. Keeping only ink agreement masks **53** observed places in the 944-slot source and changes **44** projected positions from the primary fit. The cold and agreement-only comparisons followed the key fit. [Frozen cold rows](evidence/ink-cold-rows.txt) · [Image observations](evidence/ink-cold-notes.md) · [Differences](evidence/ink-comparison.tsv) · [Targeted collation](evidence/ink-adjudication.tsv) · [Variant outputs](evidence/variant-projections.tsv)
- The selected fit masks one slot after `SVSP` and three five-place blocks in the expanded wire, two at padded offset 115 and one at 310. The two sites lie after `XSBRT` and `EIIEY`, respectively, on p. 99. The cold image check found ordinary spaces there. The `CCC` marks follow groups 30, 79, 129 and 179. If the marks are continuous group counts, their relative spacing supports one loss between the 50 and 100 marks. Their unknown origin leaves the two earlier losses conjectural. The suffix of 20960 is consistent with 960 slots. [Key and layout](key.json) · [Recovery](RECOVERY.md)

## Remaining gaps

- **Exact reading, especially names and initials.** The projection and published convention support the parties, several signatories and clauses. The exact source chain and damaged names, initial groups and grammar are open. [Documentary collation](evidence/documentary-collation.tsv)
- **Uncertain glyphs and missing positions.** The four-letter group, differences between transcriptions and invisible gap placements remain recorded. Two narrowly higher alternatives for the last block put it inside `IXTVI`. An additional wire witness would provide independent constraints. [Recovery and alternatives](RECOVERY.md)
- **Covering wire and possible continuation.** Searches localized the surviving repeat and a distinct neighboring no. 534. No matching clear wire or exact continuation was found in the inspected material. The ending `PR?DSLEDX` plausibly signals continuation. [Witness search](evidence/witnesses.tsv) · [Earlier publications](PRIOR_ART.md)

GPT-6.3 Astra (high) ran the ciphertext-only key searches, controls and overlap screen. GPT-6.2 Sol (high) handled the primary and cold image passes, projection-first interpretation and documentary collation in separate runs, and assembled and tested this package. Andrew Beling directed the project. Earlier source and method contributions are listed in [PRIOR_ART.md](PRIOR_ART.md).

## Escalation

- [x] siblings — the neighbouring no. 534 was located and is a distinct dispatch. No covering clear wire or continuation was found (evidence/witnesses.tsv).
- [x] clear-pages — read the headings, wrappers, indicators, closes and service numbers on the leaves; they set the modelled length (see the witness section above).
- [x] known-keys — on 13 December 2026 the 53 column orders known in this traffic (SALAMBO, ROSSIA, VIOLET, Stomoniakov, Voikov, Lejava and the other Warsaw fits) were applied unchanged to the literal tape. None read it (best −0.618 per cell). This order, applied to the other 109 Warsaw tapes, read none of them (best −0.085).
- [x] print — the convention of 18 November 1920 is printed by Margolin (1922) and discussed by Chemakin. The decryption gives the signatories Stempkowski, Mikhailov, Kovalevsky, Zelinsky, Ulianitsky and Odinets and the first article's terms, which a wrong order would not produce. This is a parallel for the key, not for the wording of Kopp's summary (evidence/documentary-collation.tsv).
- [x] key-rebuild — ciphertext-only fit: three separate short-group pads select the same width-29 order and the same offsets (0.920–0.929 per position, 955/960 positions agree), against one or two shuffles per pad (RECOVERY.md).
- [x] retry — two independent image transcriptions, enlarged rereads of the disputed groups, and the fixed order replayed on both transcriptions (see Transcription doubts).
- [ ] independent witness — a second reception, the Soviet outgoing copy (Archive of Foreign Policy of the Russian Federation) or a GC&CS decrypt (The National Archives, HW 12) would test the layout and the key. Not yet available.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Viktor Kopp to Georgy Chicherin, 22 November 1920](https://www.ww1ciphers.com/m/15314) (his count: 189 of 189 (deciphered)). 55% of his words stand without brackets; our key on our transcription gives 54% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Viktor Kopp to Georgy Chicherin, 22 November 1920](https://www.ww1ciphers.com/m/15314). 55% of the words of his text stand without brackets. Our own key on our own transcription gives 54% letter for letter. State kept: too many brackets in his own text to follow it.
