# ELLA dispatch 6993 to Viktor Kopp

Status: in progress

Georgy Chicherin’s dispatch is dated **27 October 1920** at the signed close. Its relay header gives `Kopp-Berlin`, `moscou 29.10.`, radio **269**, and **ELLA**. The spoken digits in the header and the numeric footer both give **40734**. The Warsaw Central Military Archive of the Military Historical Bureau copy is in Polish High Command Division II, **I.301.8.660 part 6**, folios **830–831**, PDF pp. **130–131 upper**. The rule below the signature divides off SALAMBO 6912. [Opening leaf](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=130) · [Closing leaf](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=131) · [Catalogue 6701](https://cyphersolver.com/solve/6701.html)

The body comprises **689 observed letters** in 138 groups. It starts `OTLNE OILDI UBUMI EVUGE`, crosses the consecutive leaves at `HIMTI | ASECP` after position **420**, and ends `ARIN`. The first sheet has 420 letters in 84 groups. The upper part of the second has 269 letters in 54 groups. The four-letter last group stays as written. The body includes no masked ink glyph. [Transcription](ciphertext.txt) · [Ink groups](evidence/frozen/ink/6701.groups.tsv) · [Boundaries](evidence/frozen/ink/6701.boundaries.tsv) · [Source hash](sources.tsv)

## Transcription doubts

- `VIIIX` and `NZEEA` (p. 130, row 2, groups 1 and 3) - read: `VIIIX`, `NZEEA`; checked: enlarged ink. Three I dots stand between V and X. The rounded first stroke of `NZEEA` is consistent with N.
- `OIVVV` (p. 130, row 17, group 3) - read: `OIVVV`; checked: enlarged ink. Three distinct V strokes follow I.
- The arrow toward II and crossed pencil figure following `HIMTI` are outside the body. The canceled digits may be 708.
- The pale 831 after `UKIDT` on p. 131 is the pencil folio number.
- `IIIUA` (p. 131, row 4, group 5) - read: `IIIUA`; checked: enlarged ink. Three I dots precede U and A.
- `QROKT` (p. 131, row 11, group 1) - read: `QROKT`; checked: enlarged ink. Q has a closed head and descending shaft like Q elsewhere.
- `ARIN` (p. 131, row 11, group 5) - read: `ARIN`; checked: enlargement and footer placement. Four letters are visible before the blank and clear footer.

[Original doubt ledger](evidence/frozen/ink/6701.doubts.tsv)

## Recovery and lexical record

The unpadded screen did not produce a coherent projection. A second model treats the suffix 734 of the service figure as a possible original length and inserts 45 unknown cells. A width-26 candidate at the page seam came first in the five-cell search. With that order held fixed, offset 419 scores slightly higher than the seam and changes two projected positions. The page division is visible. No physical loss of precisely 45 positions or exact placement is established. The shared portions of the projection survive the highest-scoring local alternatives. [Recovery and controls](RECOVERY.md) · [Range of affected spans](evidence/VARIANT_SPANS.tsv)

The frozen reading reports a diplomatic protest about Batum, Georgia and Baku, with a proposed demand addressed to Curzon. Readings of the opening identity, events at the roadstead and political assertions depend on the fitted projection and marked repairs. Of the 117 proposed lexical spans, **67 are exact**, **48 restored** and **two open**. Here exact means supported under the frozen projection’s segmentation and transliteration. The 734-cell denominator includes 45 hypothetical positions. The counted spans establish no reading share of the original telegram. The recorded state remains **decoded, not read**. [Literal projection](decryption.txt) · [Full positional trace](evidence/POSITION_TRACE.tsv) · [Russian](reading-ru.md) · [English](translation.md)

## Remaining gaps

- The function of service figure 40734, the 734-cell hypothesis and the gap’s actual length and location remain open.
- `PRO?KON` remains unidentified. The Curzon reference and the other bracketed readings require editorial restoration.
- A duplicate wire or period clear text for dispatch 6993 would support an independent check. The catalogue’s Soviet diplomatic volumes and related-wire searches have yet to yield one. Reuse of the order on an independent ELLA dispatch remains untested.

## Attribution

The Warsaw collection preserves the Polish intercept copy. Daniel Bourdeau’s catalogue already identified and vetted the Warsaw witness. GPT-6.2 Sol (high) made the manuscript transcription, froze the projection-only bilingual reading, inspected the image bounds and independently replayed the dossier. GPT-6.3 Astra (high) coordinated the work and ran the column searches and original shuffled controls. Andrew Beling directed the work with AI agents. The corpus and comparative methods derive from the separately credited work below. [Prior work and scope](PRIOR_ART.md)

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Chicherin, Moscow, to Kopp, Berlin, 27 October 1920](https://www.ww1ciphers.com/m/2753) (his count: 138 of 138 (deciphered)). 58% of his words stand without brackets; our key on our transcription gives 56% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Chicherin, Moscow, to Kopp, Berlin, 27 October 1920](https://www.ww1ciphers.com/m/2753). 58% of the words of his text stand without brackets. Our own key on our own transcription gives 56% letter for letter. State kept: no more sure words than ours.
