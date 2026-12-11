# paets1673_feb: Adriaan Paets to Grand Pensionary Gaspar Fagel, Madrid, 1–2 February 1673 (catalogue 4332)

**Status:** Read — **287 of 295 cipher words (`0.9729`)** across **100% of all nine pages** of the unglossed `duplicaet` (`scans 0027R–0031R`, 216 cipher runs, 1,532 tokens, 87 distinct tokens). Eight holes remain (the 8 encipherer slips on `0029R–0031R`). Zero untranscribed pages and zero unglossed nomenclator codes remain.

**Archival disclosure (glossed original found):** Follow-up inspection of `NL-HaNA 3.01.18 inv. 385` revealed that **scans `0021R–0027L`**, filed immediately before this `duplicaet`, are the **complete contemporarily glossed original** of this exact 1–2 February 1673 despatch (previously only the closing paragraph on `0027L` had been noticed). Every one of the 20 three-digit nomenclator codes occurring on `0027R–0031R` is attested by contemporary interlinear glosses on `0021R–0027L`. This is recorded transparently in `profile.json` (`documents[0].plaintext.location = ["separate folio"]`, `conditions.prior_solution.exists = "in archive"`, `first_break = false`).

## Document & Provenance

- **Sender:** Adriaan Paets (Dutch extraordinary ambassador in Madrid)
- **Recipient:** Grand Pensionary Gaspar Fagel (The Hague)
- **Date & Place:** Madrid, 1 February 1673 (main despatch) and 2 February 1673 (postscript quoting Queen Regent Mariana's formal reply); docketed `1. Feb: 1673` on `0033L`.
- **Archive:** Nationaal Archief (The Hague), *Raadpensionaris Fagel*, `NL-HaNA 3.01.18 inv. 385`, scans `0027–0032` (unglossed `duplicaet`; glossed original on scans `0021–0027L`).
- **Image conditions of use:** Nationaal Archief digitized archival scans are released under CC0 1.0 (Public Domain), allowing unrestricted reuse and automated analysis. No archive images are committed; linked only:
  - Scan `0027`: <https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0027> (`0027L` = end of glossed original; `0027R` = page 1 of unglossed `duplicaet`, 22 runs transcribed)
  - Scan `0028`: <https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0028> (`0028L` = page 2, 16 runs transcribed; `0028R` = page 3, 36 runs transcribed)
  - Scan `0029`: <https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0029> (`0029L` = page 4, 30 runs transcribed; `0029R` = page 5, 12 runs transcribed)
  - Scan `0030`: <https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0030> (`0030L` = page 6, 39 runs transcribed; `0030R` = page 7, 18 runs transcribed)
  - Scan `0031`: <https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0031> (`0031L` = page 8, 34 runs transcribed; `0031R` = page 9, 9 runs transcribed)
  - Scan `0032`: blank leaves; `0033L`: docket `Missive Heer Amb. Paets uijt Madrid. 1. Feb: 1673` (no cipher).
  - Glossed original (separate folio): scans `0021–0027L` (<https://www.nationaalarchief.nl/onderzoeken/archief/3.01.18/invnr/%40385/file/NL-HaNA_3.01.18_385_0021>).
- **Prior-print check:** Web searches and the catalogue vetting of 6 Dec 2026 returned no published edition or printed decipherment.

## Cipher System & Key Recovery

- **System:** Four monoalphabetic numeric letter tables switched by section via single-digit indicators (no homophones within any section), plus a 3-digit nomenclator:
  - Indicator `6` → Alphabet A (`10=a..32=z` forward, 23 letters without j/k/v; used on `0027R`)
  - Indicator `3` → Alphabet B (`32=a, 10=b..31=z` shifted by 1; used on `0027R–0029L`, now fully attested in `transcription_1673-02-01.txt`)
  - Indicator `5` → Alphabet C (`33=a..55=z` forward; used on `0028R`, `0029L–0030L`)
  - Indicator `9` → Alphabet D (`77=a..56=y` reversed, 22 letters; used on `0030R–0031R`, with explicit indicator `9` at the start of `30R-01`)
- **Nomenclator codes:** All 20 three-digit codes occurring in `0027R–0031R` (`136, 137, 189, 194, 209, 254, 255, 278, 300, 307, 308, 322, 323, 371, 372, 390, 394, 396, 399, 404`) are attested by contemporary interlinear glosses on the original letter (`0021R–0027L`). Unattested letter entries in `key.tsv` are marked `unverified`.
- **Cipher markup (`cipher_markup`):** In `reading_1673-02-01.md`, cipher words are enclosed in `*italics*` (with resolved nomenclator codes in `*{braces}*`, each counted as 1 cipher word) and clear text is unmarked, so `cipher_words = 295`, `holes = 8`, and `read_share = 0.9729` are measured strictly over cipher words.

## Historical Significance

1. **Dispute over Spain's Charleroi reply (`0027R–0028R`):** Paets protests the tepid answer Queen Regent Mariana gave the French and English ambassadors regarding the Count of Monterey's raid on Charleroi, complains to Council of State secretary Don Diego de la Torre (father-in-law of Manuel de Lira), and secures from *Despacho Universal* secretary del Campo a promise of a formal clarifying *interpretatie* and assurance that Monterey will not be disgraced.
2. **Imperial reluctance, Coevorden, and peace prospects (`0028R–0029L`):** Paets reports Spanish assurances that Spain will follow the Emperor even to Paris—while suspecting Madrid doubts the Emperor will move—notes the Imperial ambassador's complaints about Spanish faint-heartedness, dismisses Swedish proposals for a truce (*stilstant van wapenen*), and celebrates the Dutch recapture of Coevorden (*Fama bellum geritur*).
3. **Demolition of Charles II's Aachen-guarantee pretext (`0030L`):** Paets counters the English ambassador's claim that Charles II must enforce the Treaty of Aix-la-Chapelle for Louis XIV against Spanish troops, arguing that the Dutch are co-guarantors and that Charles II cannot interpret the treaty for his wartime partner (*per belli societatem*).
4. **Queen Regent Mariana's secret formal reply of 2 February 1673 (`0030R–0031R`):** Holding back the courier overnight, the Queen declines for now a common war, would not break solemn treaties, criticizes Dutch subsidies to the Emperor and the Elector of Brandenburg, and says that Spain has offered that its banners (*bannieren*) will follow the Emperor's and has already finalized entry terms at Vienna (*Wene*). Paets's own comment, not the Queen's, concludes that she will not rupture without the Emperor (*sonder den Keyser*).

## Transcription doubts

- 136 (30L-23, `de troupen van ...`) - read: `136` (`{Coninck van Spaignen}`); checked: image, decode, transcription; 3x zoom on the glossed original `0025L` settles the earlier `136` vs `156` doubt: the ink is `136`, glossed *Coninck van Spaignen*.
- 45 or 41 (29R-04, fourth sign of `39,37,46,45,48,50`) - read: `45`, `gep[o]rt`; checked: image, decode, transcription; blotted digit on `0029R`; counted as a hole.
- 45 for 54 (29R-06, `43,45,44,51,37,48,50,48,37,35`) - read: `monuertrec` for *m[y]n vertrec*; checked: image, decode, transcription; encipherer slip; counted as a hole.
- 39 for 33 (30L-32, `39,39,48,33,44,36,37,51,48,49`) - read: `ggrandeurs` for *g[a]randeurs*; checked: image, decode, transcription; encipherer slip; counted as a hole.
- 47 for 46 (30L-36, `49,54,44,35,45,43,47,33,39,44,45,44`) - read: `syncomqagnon` for *syn com[p]agnon*; checked: image, decode, transcription; encipherer slip; counted as a hole.
- 49 for 48 (30L-39, `51,37,49,35,42,33,49,41,44`) - read: `uesclasin` for *ve[r]cla[r]in[ge]*; checked: image, decode, transcription; encipherer slips and truncated ending; counted as a hole.
- 77 for 73 (30R-01, `9,69,66,60,77,62,64,62,73,60,77,60,69,73`) - read: `<9>intarpretatie` for *int[e]rpretatie*; checked: image, decode, transcription; leading `9` is now identified as the Alphabet D indicator, while `77` (`a`) for `73` (`e`) remains a slip; counted as a hole.
- 66 for 61 and 68 for 60 (31L-22, `77,61,66,69,61,68,73,62,73,66`) - read: `asnisleren` for *as[s]is[t]eren*; checked: image, decode, transcription; encipherer slips; counted as a hole.
- 65 for 66 (31L-24, `76,77,66,66,69,73,62,65`) - read: `banniero` for *bannier[en]*; checked: image, decode, transcription; encipherer slip; counted as a hole.

## Remaining gaps

- none: all nine pages of the `duplicaet` (`0027R–0031R`) are transcribed in full and all 20 three-digit nomenclator codes are attested by contemporary interlinear glosses on the original letter (`0021R–0027L`). Only the 8 encipherer slips on `0029R–0031R` remain holes (287 of 295 cipher words read as sense, `0.9729`).

## Escalation

- [x] siblings: inspected scans `0001–0060` of `NL-HaNA 3.01.18 inv. 385` and located the complete contemporarily glossed original of this despatch at scans `0021R–0027L`, resolving all 20 three-digit nomenclator codes.
- [x] clear-pages: accounted for every scan (`0027L` end of glossed original, `0027R–0031R` 100% transcribed, `0032` blank, `0033L` docket).
- [x] known-keys: verified all four monoalphabetic tables (`6`, `3`, `5`, `9`) directly against `0027R–0031R`.
- [x] print: no edition or decipherment found (web search and catalogue vetting of 6 Dec 2026).
- [x] key-rebuild: n/a, every letter table and all 20 code values are attested.
- [x] retry: n/a, no gap is open for a retry.
- [ ] human-check: have a human paleographer spot-check the 1,532 transcribed tokens on `0027R–0031R`.

## Maintainer review (8 Dec 2026)

- Counts: recounted from the reading and the decryption: 295 cipher words, 8 holes (the 8 slips), 287 sure, 0.9729. Every run of the decryption appears in the reading except the slips; one spelling (`genoechsaem` for the decrypted `genoegsaem`) was corrected in the reading. `decode.py` reproduces the decryption byte for byte.
- Pages: runs per page match the notes (22, 16, 36, 30, 12, 39, 18, 34, 9 = 216 runs, 1,532 tokens). The archive images were not reachable from the review, so coverage was checked from these counts and the continuity of the reading, not against the pages.
- Key: Alphabets A-D are regular sequences (forward, shifted, forward, reversed) and are not fitted to the sense. 90 of the 295 cipher words are nomenclator codes whose values come from the glossed original of the same letter, so they are read from a contemporary decipherment, not by the key; the 205 letter words are read by the tables.
- Method: key recovered based on adjacent plaintext (a deciphered copy in the same file); the glossed original is a complete earlier reading of this despatch (`prior_solution`: in archive, used).
- Open, not a sign doubt: the 104 runs (821 groups) on `0027R-0029L` were transcribed with the glossed original at hand and show no encipherer slip, against 8 in the 711 groups of `0029R-0031R`. The transcription may have been drawn toward the gloss. Only a blind pass on the images (a person, without the gloss) can settle it; until then these pages are a reading of a transcription checked against the answer, and the page says so. It does not change the read share.
- Statistical test (`validation.tsv`, 1,518 read groups, modern Dutch model because the 1600 corpus has no local copy): pass (reading -3.08 per letter, random keys -5.19, shuffled refit -3.61); verdict accepted.

## Contributor

Transcribed, decoded, and prepared by **minimumnz** (<https://github.com/minimumnz>).
