# ACA Diversos, Sástago 193 (Lío B), nº 79/71, DECODE R10176: reported by agp1p7 (issue #2460, 15 Dec 2026)

Status: **not a lead, not promoted.** Already printed in Parisi 2004; a record of what was checked and what is missing.

Reported: Ferdinand II to Joan Ramon Escrivà (Naples), Burgos, 19 January 1497; 2 pages, 55 cipher lines, 1,809 symbol
tokens, 45 distinct symbols, nomenclator groups such as `be`, `ab`, `ba`, `cm`, `bur`. The contributor (agp1p7, named
"Feng-Yi (Hamilton) Wang" in this issue) transcribed it from DECODE's images, recovered a homophonic key by annealing,
then audited all 55 lines and changed 8 low-frequency symbols, "cross-checking historical identifications" against
Parisi. He says himself that he found Parisi's publication after the break and claims no first decipherment.

What we found in the repository, with no image opened:

- **The letter is printed.** `targets/garcilaso1498/lit/parisi2004.txt` (Ivan Parisi, *La correspondencia cifrada entre el
  rey Fernando el Católico y el embajador Joan Escrivà*, Pedralbes 24, 2004, pp. 55-116) has it as **doc. 71**, "19 de Enero
  de 1497, Burgos", original ACA Sástago lío B n. 79 ff. [105-106] "en cifra", back note "19 janer 1497 de Burgos. N. 71",
  with the same text as the contributor's reading (Declarius and Lemoyne, the truce, the League members, Fernán Duque sent
  with the envoys, "En Burgos a XIX de enero de XCVII"). Parisi's footnote 48 says the series of trigrams beginning with b
  stand for League members and for dukes, by assonance with `bur` = duke of Milan, which is the contributor's own
  reading of the same groups.
- So a catalogue entry for it would be "read from existing decipherment" (verdict `read`); the vetting gate
  (`docs/_check_catalogue.py`) takes only leads whose verdict is `open`. There is no lead and no catalogue row for R10176;
  catalogue 349 (R10180, Sástago nº 79/83) is a different letter, and `targets/garcilaso1498/NOTES.md` records R10172-R10179
  as Escrivà letters. `research/cryptoole/candidates.md` lists R10172-R10180 as one DECODE series.
- What is not here and would be needed for any further entry: the sign table of Parisi's appendix II (the glyphs are lost in
  our text extraction), a look at DECODE's images (login), Tomokiyo and Lasry searches, and a decision on how to record an
  independent annealing recovery of a key that is in print. The contributor's transcription defect (manuscript M merged
  into the sign for L, hooked P into the sign for A) means his "P:" lines are not the reading.

Nothing about this item goes to DECODE from here; he says he has sent his version to DECODE himself.
