# paets1674_oct24: Adriaan Paets to Grand Pensionary Gaspar Fagel, Madrid, 24 October 1674 (with 25 October Addendum; catalogue 4337)

**Status:** Read. **350 of 351 cipher words (0.9972)** across all nine pages (0124R–0128R, 89 runs, 1,818 groups, 80 distinct). Only the slip in *[h]et* remains open.

In [#2055](https://github.com/dbourdeau/cyphersolver/issues/2055), CraigVG proposed two corrections. After checking the full scans, minimumnz withdrew the sixth alphabet and preferred *Paus* for 336. The [original transcription](transcription_1674-10-24.txt) is unchanged.

## Document & Provenance

- **Sender:** Adriaan Paets (Dutch extraordinary ambassador in Madrid)
- **Recipient:** Grand Pensionary Gaspar Fagel (The Hague)
- **Date & Place:** Madrid, 24 October 1674 (signed `Madrid den 24 October 1674`, `A. Paets` on `0128L`), followed on `0128R` by an addendum written the next day (`Madrid den 25 Octob: 1674`, `A. Paets`) when the Queen Regent held up the post; docketed `24 Oct. 1674` on `0132L` (scans `0129–0131` are plain-text enclosures).
- **Archive:** Nationaal Archief (The Hague), *Raadpensionaris Fagel*, `NL-HaNA 3.01.18 inv. 385`, scans `0124–0128`
- **Image conditions of use:** Nationaal Archief digitized archival scans are released under CC0 1.0 (Public Domain), allowing unrestricted reuse and automated analysis. No archive images are committed; linked only:
  - Scan `0124`: <https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0124> (`0124L` = docket of previous 10 Oct 1674 letter, no cipher; `0124R` = page 1, 9 runs transcribed)
  - Scan `0125`: <https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0125> (`0125L` = page 2, 19 runs transcribed; `0125R` = page 3, 16 runs transcribed including table E under indicator `4`)
  - Scan `0126`: <https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0126> (`0126L` = page 4, 6 runs transcribed; `0126R` = page 5, 12 runs transcribed)
  - Scan `0127`: <https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0127> (`0127L` = page 6, 8 runs transcribed; `0127R` = page 7, 10 runs transcribed)
  - Scan `0128`: <https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0128> (`0128L` = page 8 + signature `24 October 1674`, 6 runs transcribed; `0128R` = addendum `25 Octob: 1674`, 3 runs transcribed)
- **Prior-print check:** Web searches and the catalogue vetting of 6 Dec 2026 found no published edition or deciphered transcript of this despatch, and no glossed duplicate exists in `inv. 385`.

## Cipher System & Key Recovery

- **System:** Four monoalphabetic numeric letter tables switched by section via single-digit indicators (no homophones within any section), with period-separated cipher words, plus a 3-digit nomenclator:
  - Indicator `6` → Alphabet A (`10=a..32=z` forward, 23 letters without j/k/v)
  - Indicator `3` → Alphabet B (`32=a, 10=b..31=z` shifted by 1)
  - Indicator `5` → Alphabet C (`33=a..55=z` forward)
  - Indicator `4` → **Table E** (`78=a..100=z`), as in [the March key](../paets1673_mar/key.tsv). Only on `25R-06` through `25R-14`, the decoder reads the original `1` as `4`, `70` as `78` and `100–109` as `80–89`. A genuine E `100` means *z*. The old F rows in `key.tsv` remain for comparison only.
  - All letter entries in `key.tsv` absent after this correction are marked `unverified`.
- **Sibling contemporary glosses:** All 14 three-digit nomenclator codes occurring in this despatch are attested by contemporary interlinear glosses on sibling 1673–1675 Paets letters in `inv. 385` (all 176 scans `0001–0176` inspected): `137` (*de Coninginne Regente*, `0017L`/`0027L`/`0071L`), `160` (*den Ambassadeur van Engelandt*, `0055R`), `255` (*Haer Ho: Mo:*, `0017L`/`0027L`/`0054L`), `263` (*syne Hoogheyt den Heere Prince van Orange*, `0094R`/`0164R`), `308` (*den Coningh van Engelandt*, `0025L`/`0055L`/`0056L`), `312` (*in't Parlement*, `0056L`), `323` (*den Coninck van Vranckryck*, `0025L`/`0054L`/`0160R`), `336` (*Paus*, `0138L–R`), `364` (*Coninck Sicilien*, `0159L`), `366` (*Messina*, `0158R`/`0160R`/`0162L`/`0164L`/`0166L`), `390` (*Tractaet*, `0016L`/`0023R`/`0025L`), `397` (*Vreede*, `0054L`/`0162R`/`0172R`), `401` (*voors.*, `0044R–0045L`/`0095R`), and `404` (*gemelte*, `0016L`/`0017L`/`0025L`/`0044L`).
- **Cipher markup (`cipher_markup`):** In `reading_1674-10-24.md`, cipher words are enclosed in `*italics*` (with resolved nomenclator codes in `*{braces}*`, each counted as 1 cipher word) and clear text is unmarked, so `cipher_words = 351`, `holes = 1`, and `read_share = 0.9972` are measured strictly over cipher words.

## Historical Significance

1. **English mediation, Franche-Comté, & Parliament (`0124R–0125R`):** The Imperial Ambassador tells Paets that Louis XIV is now more *"puffed up"* (*geenfleert*) after a poor Allied campaign and that peace on the terms of the Treaty of the Pyrenees (`390`) is impossible, though peace might be had with the restitution of the County of Burgundy (Franche-Comté) alone. Paets replies that cultivating Charles II (`308`) and Parliament (`312`) earlier would have won both King and Nation.
2. **Bribery & Spanish judicial corruption (`0126L–0126R`):** Reporting the confiscation of the English ship *de Nathan* (laden by Amsterdam merchants for Bayonne) at San Sebastián, Paets complains that Spanish officials treat the *"administration of justice as a favour"* (*voor gunst*), notes extortion (*cnevelarye*) by the Governor of Galicia and the personal stake of the Governor of Guipúzcoa, and observes that *"simple reasonings do not help, and arguments ab utili [bribes], which alone are current here, cannot be used by me."*
3. **Tromp's fleet withdrawal & the siege of Oudenaarde (`0127L–0128R`):** Paets defends Lt.-Admiral Tromp and Count van Hornes's abrupt withdrawal from Catalonia (blaming Spanish delays of Don Bernardo de Salinas and lack of provisions at Cadiz and Barcelona), reports Madrid's reactions to the lifting of the siege of Oudenaarde (blamed on the German commander rather than William III, whose *sincere en cordate conduite* is praised), and adds a 25 October postscript written when the Queen Regent held up the post to send her formal complaints over the fleet's departure.

## Transcription doubts

- Switch and hooked digits (25R-06–14) - read: 4, table E; checked: image, decode, transcription; minimumnz compared the diagonal and low crossbar with the 4 in 43 on 0125R and the switch before *schepen* on 0143R. The hooked 8s recur there. Both interpretations give the same 156 letters (19 values, 28 alphabetic words). The handwriting distinguishes them.
- 336 (25L-13) - read: *Paus* (the Pope); checked: image, decode, transcription; the three glosses on [0138](https://service.archief.nl/api/file/v1/default/544114fa-fcff-494d-bba2-f508c3ebeddf) sit left of the figures. The descending initial, mark above the *u* and looped ending favor *Paus* over *Staat*, clearest on the left. The mediation passage on the right and the expected reply by the Italian post on 0146R support it. In *die van [den] Paus* the article is editorial.
- 13 for 17 (28L-01, `13,14,27. 17,22,22,15,27`) - read: `det hooft` for *[h]et hooft*; checked: image, decode; 2x zoom confirms `13` (`d`) written in ink where `17` (`h`) is expected; counted as a hole.

## Reading notes

Observations on the reading that are not doubtful signs (moved from "Transcription doubts" by the maintainer review, round 23, 8 Dec 2026; each line says what it was checked against):

- doubled article (25L-03 `en den 308`, 25R-07 `het 312`) - read: `den {den Coningh van Engelandt}`, `het {in't Parlement}`; checked: decode, transcription; the sibling glosses carry their own article/preposition, so the preceding clear word is redundant; counted as read, values unaffected.

## Remaining gaps

- [h]et (28L-01) - blocker: no-key-material. The written 13 gives *d*. No glossed duplicate settles the slip.

## Escalation

- [x] siblings: inspected all 176 scans (`0001–0176`) of `NL-HaNA 3.01.18 inv. 385`, attesting all 14 three-digit codes (`137`, `160`, `255`, `263`, `308`, `312`, `323`, `336`, `364`, `366`, `390`, `397`, `401`, `404`).
- [x] clear-pages: accounted for every scan (`0124L` docket of 10 Oct, `0124R–0128L` 24 Oct despatch 100% transcribed, `0128R` 25 Oct addendum 100% transcribed).
- [x] known-keys: applied tables A, B, C and E. The comparison in #2055 gives the same Dutch under both sets of labels.
- [x] print: no published edition or decipherment found (web search and catalogue vetting of 6 Dec 2026).
- [x] key-rebuild: compared the clerk’s glosses on 0138L–R and the 5 December passage on 0146R for 336.
- [x] retry: applied the corrected key to all 89 runs. Only 25L-13 gains a word.
- [ ] human-check: have a human paleographer spot-check the 1,818 transcribed tokens on `0124R–0128R`.

## Maintainer review, round 23 (8 Dec 2026)

This review records the original submission. The corrections above supersede its description of F, its open code and its count.

- Counts: 351 cipher words, 2 holes (1 code, 1 slip), 349 sure, 0.9943, recounted from the reading; the reading-audit counter gives 393 words read and 2 holes (393 of 395), 0.995. decode.py reproduces the decryption (89 runs, 1,818 groups, 80 distinct).
- Sweep: The inv. 385 scans could not be opened from the review (the session's network refuses nationaalarchief.nl and service.archief.nl), so the statement that all 176 scans were inspected, and the gloss locations, rest on the contributor's record and were not checked against the images. What was checked: the 29 nomenclator values used across the seven Paets folders agree with each other wherever a code recurs, and no code held open in one folder is valued in another.
- Codes: Alphabet F (indicator 1) is new here and rests on one passage of 32 cipher words on 0125R. It is not fitted to the sense: c-n run 100-109 and o-y run 90-99 in alphabetical order, and the decode builds the sentence the clear words around it begin (vriendschap van den selven coning ... gemenageert). 70 = a sits outside both runs and b, q, x, z are unattested, so F is not a complete table. Like Alphabet E in paets1673_mar it has no held-out test. 336 lies in the 33x block (context: the Pope) and stays a hole.
- Class: Read, method read with known key (A, B, C unchanged and 13 code values from sibling glosses; F, about 9% of the cipher words, recovered here from the ciphertext). first_break removed and 'contemporary decipherment' taken off the verification list. The retry line was missing and is added.
- No person has checked the digits against the images; the second passes are AI passes with the key known.

## Contributor

Transcribed, decoded, and prepared by **minimumnz** (<https://github.com/minimumnz>). CraigVG used OpenAI Codex to apply the two corrections and rerun minimumnz’s comparison in #2055.
