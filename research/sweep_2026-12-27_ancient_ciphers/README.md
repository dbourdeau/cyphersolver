# Ancient ciphers sweep (2026-12-27)

Lane: writing before about 700 AD that is deliberately disguised (letters, numbers or signs put for others), unread or read in part.
Undeciphered scripts and languages, magic signs without a text, and ordinary shorthand were left out.

**Result: one group of unread or partly read cipher texts, the Babylonian omens written in numbers (4 rows).** Nothing of the kind asked for
was found in Egyptian, Greek, Latin, Coptic or Hebrew that is not already in the project or read in print. The search was wide but went mostly through databases and
catalogue wording: a cipher that its editor did not call one would not have been found.

## Finds (`candidates.json`)

| Tablet (British Museum) | What | State |
|---|---|---|
| **BM 30432+** | Astrological omens "with cryptographic use of numbers for signs", and a ruled table of numbers and signs at the foot of the reverse | Unpublished per the Cuneiform Commentaries Project (CCP); no transliteration on eBL; photograph seen |
| BM 92685, BM 92684, BM 41523 | Series of conjunction omens, the condition only in numbers (`3 5 2 1 12 4 30 1`) | Published (Gadd 1967, Hunger 1969); partly read: the planet numbers are known, 5, 1 and 4 30 1 were not found explained |
| BM 54288+54737 | Listed by CCP with this group; the reverse has lines beginning with numerals | Unpublished per CCP; may be plain astronomy |
| BM 40475 | Listed by CCP with this group; mostly ordinary writing, with colophon | Unpublished per CCP; cipher groups not located |

- The help available: BM 30336 (CCP 3.1.u7, edited by Pearce and Jiménez) is a commentary that explains such numbers: 3.20 = king, 27 = Amurru, 10 = death or enemy, 2 = strong, 3.3 = sailor.
- **Not transliterated here.** The photographs are good, but reading Late Babylonian signs from them is beyond what I can do reliably. The rows need a cuneiform reader.
- **Not opened, and could change "unread"**: L. Pearce, *Cuneiform Cryptography* (thesis, Yale 1982), which discusses BM 30432; her article on number-syllabaries (1983); Gadd, JCS 21 (1967); Hunger, AOAT 1 (1969);
  Ossendrijver, *Conceptions of Cyclicity* (2025, open access, but the host refused). What is said of Hunger and Ossendrijver comes from search extracts.
- BM 41523 numerals were read from the photograph only where clear (`7 5 N 1 P 4 30 1`); BM 92684 only for its layout.
- Statistics cannot settle 5, 1 and 4 30 1: they stand in every line, so nothing varies with them.

## What was searched

| Area | Route | Outcome |
|---|---|---|
| Cuneiform | CDLI transliterations (135,254 texts, runs of bare numbers); ORACC cams-gkab, ccpo, blms, hbtin, glass, dcclt (words for cipher; number runs in the first four); eBL records and 6 photographs | The group above. The rest are tables, areas, dates |
| Papyri and ostraca | papyri.info data of 26 Dec 2026: HGV, APIS and DCLP in full for words for cipher or undeciphered writing in several languages; DDbDP (67,981 files) for a shorter list of such words | Items below |
| Britain | RIB Online: all 130 Bath tablets and 11 full-text searches | No unread cipher |
| Egypt | Web search, Polis and Seyr 2023, Milizia 2025 | Enigmatic hieroglyphs are sign-play, not substitution; the London-Leiden demotic cipher alphabet is known |
| Hebrew, Aramaic, Syriac | Web search, existing leads 3852 and 3864-3889 | Nothing new |
| Greek and Latin inscriptions, curse tablets | Web search only | Nothing new before 700 |

## Doubtful, not made rows

- **O.Mich. III 1102** (inv. 9372, 3rd-2nd century BC): 3 lines Demotic and 2 lines perhaps Greek, "Cryptogram(?)" in the catalogue. The image host refused, so it was not seen. Short.
- Fathy and Magdi, p. 153 no. 7 (Coptic graffito, CIEN 11 no. 27): "may be cryptographic"; short, not seen.
- BKT 10, 28 (P. Berlin 18024, 6th century): "cryptogram, perhaps isopsephism". Printed text is `χμγ ἐλέου βιβλίου` and nine pairs, only κ α, τ β, θ α. Too little text.
- PSI 16 1629 verso, two undeciphered lines: not seen.

## Excluded

- **Bath 14 and Piddington (Brit. 53.35)**, "not Latin": 92 simple systems tried (23 shifts, with and without reversed alphabet, both directions; `scripts/shift_test.py`).
  The best scores are the texts as written or read backwards, above shuffled letters and below real Latin. The control, Latin of the same length and gaps, was recovered 200 times in 200.
  This agrees with the editors' suggestion of Celtic names or language, and rules out only these systems. Bath 18 has a Celtic name (Vindiorix) and was not tested.
- Bath 4, 8, 44, 61, 62, 98, 99: reversed writing, read. Bath 101: garbled copy. 112-116: imitation writing. 123-130: illegible. RIB 706: magic signs.
- P.Duk.inv. 311 V and 673 V, "cryptograph or tachygraph(?)": images seen, Greek shorthand.
- PGM LVII and LXXII (P.Mich. and P.Oslo III 75), PSI 16 1643, I. Memnon 102, Saqqara 141 and 331, P.Mon.Epiph. 616, O.Bachit 21: read.
- O.Frange 140, 484, 654, 798 (Coptic, 8th century, so also past the limit), checked in the DDbDP text: 140 is printed with its solution; 484 is an alphabet exercise;
  the odd line of 654 is the clear phrase before it written backwards (ⲁⲕϫⲁⲩ ⲟⲩⲙⲁϫⲉ ...); ⲋⲑⲭⲉϥⲋ in 798 is ⲇⲁⲩⲉⲓⲇ, the name beside it, in the ordinary numeral cipher.
- P.Oxy. I 90: already a target here (`oxyrhynchus90`).
- TCL 6, 51 colophon (names in numbers): explained in print.
- 4Q363a "Cryptic C": Perrot and Puech, RevQ 35 (2023) 161-173 read it as ordinary palaeo-Hebrew.
- Aramaic bowls in imitation script: no text.

For an earlier lane: **P.Ryl.Copt. 379 verso** was re-edited in *Chronique d'Égypte* 87 (2012) 175-176; its "sense open" should be checked against that.

## Blocked hosts

uplopen.com 403; quod.lib.umich.edu 403; degruyterbrill.com 405; papyri.info bot check (its data were taken from GitHub instead); in-scription.edel.univ-poitiers.fr no answer; cdli.earth search timed out.
The TheDefix curse-tablet database (Hamburg) opens but needs a browser that runs scripts; not searched.

## What is left

1. Pearce 1982 on BM 30432, 40475 and 54288; then ask an Assyriologist about the table on BM 30432+.
2. Ossendrijver 2025 and Hunger 1969 in full, for 5, 1 and 4 30 1.
3. TheDefix, PHI and SEG for Greek and Latin inscriptions; Hunger's *Kolophone* for cuneiform colophons in cipher. None was searched.
4. The image of O.Mich. III 1102.

## Scripts

`build_candidates.py` writes the rows; `cdli_number_runs.py`, `oracc_lines.py`, `idp_scan.py`, `rib_scan.py` search the downloaded data; `shift_test.py` is the test above. No downloads or images are kept here.
