# Pre-1500 Americas: secret writing (scoping pass, 1 Jan 2027)

Status: scoping pass, khipu sequence test and Copan Temple 26 check done; not a full sweep. 0 cipher candidates (`candidates.json` is `[]`).

Question: is there deliberate secret writing from the Americas before 1500 (Maya, Aztec, Inca and others) that this
project could find and read?

Method: web searches, one open-access paper skimmed in part (Mikulska Dabrowska 2010), and a measurement on the Open Khipu
Repository. Everything else below rests on search summaries; the books and papers named were not opened.

## Result

No pre-1500 American cipher (a readable text deliberately turned into another sign system under a key) was found.
This is an absence after a short search, not proof. What exists falls into four groups.

| Group | Examples | Is it secret writing? |
|---|---|---|
| Difficult display writing | Copan Stela J (text woven as a mat), Quirigua Stela H, Yaxchilan Lintel 25 (mirror text), Copan Temple 26 (Maya beside a Teotihuacan-style "font"), full-figure glyphs | Closest match. Cambridge's *The Hidden Language of Graphic Signs* (Bodel and Houston, 2021) puts full-figure glyphs under "Hidden Writing". Matsumoto's study of mirror texts does not explain them as concealment |
| Secret speech | Nahuallatolli (Nahuatl "disguised" language of ritual specialists), "language of Zuyua" (Maya riddles for confirming lords) | Yes, but spoken, and recorded in colonial alphabetic texts. Mikulska Dabrowska argues for a graphic counterpart in the religious codices |
| Undeciphered systems | Non-decimal khipus, Isthmian, Zapotec, Teotihuacan, Cascajal block, tocapu | Unknown to us, not shown to be secret. Tocapu may not be writing |
| Pseudo-glyphs | Copador and other Maya pottery | Disputed whether they carry language. A 2024 UNC study has 194 Copador texts |

## Khipu screen

Data: Open Khipu Repository v2.1.0 (doi 10.5281/zenodo.18025748), 619 khipus, `data/khipu.db`.
Rule: an Inka decimal cord has single knots for the higher places and one long or figure-eight knot, last, for the units.
`khipu_screen.py <khipu.db> <out.tsv>` counts knotted cords that break this; table in `khipu_screen.tsv`.

- 3,360 of 37,082 knotted cords (9.1%) break the rule.
- Of 497 khipus with at least 10 knotted cords, 49 break it on 25% or more of their cords, 26 on half or more.
- `khipu_order_check.py` looks for recording artefacts in the 49: knot positions are almost never out of order, and the
  usual pattern is two or more units knots on one cord, not an upside-down record. UR211 is an exception: its
  "TF" knot code was not checked, so leave it out until it is.
- Best group: UR050, UR054, UR055, UR052, UR051, UR039, where cords carry rows of long knots ("L L L L"). Each is a
  sequence of small numbers, which is what a code would look like, and also what a list of counts would look like.
  The six hold 2,173 long or figure-eight knots, with turn counts bunched in the middle (UR050: 447 of 501 have 5, 6 or 7 turns).

Limits: a cord may simply carry several numbers, so "non-decimal" does not mean "text". None of the 49 has a usable
date in the database, and several have no provenance, so pre-1500 is not established for any of them. The Collata khipus
(Hyland 2017), the best case for phonetic signs, are tied to an 18th-century revolt.

## Sequence test on the six khipus (1 Jan 2027)

Result: no good evidence of language or code. Negative for UR055, mostly negative for UR052, undecided for the rest.

The Khipu Field Guide calls UR039, UR050, UR052, UR054 and UR055
"canuto" khipus (cords bundled with thread; UR051 has no such note). No published sequence analysis was found, but
Clindaniel's 2019 thesis (HTTP 429), Radicati 1990 on the canuto quipu, and Urton 2017 p. 263-264 were not read. No date was found.

Each cord was read as a row of turn counts, and compared with shuffles that keep each cord's total and each position's
values (null M). Spanish (Don Quijote) in the same layout measures power: one sign per letter, or one cord per word.

| Khipu | Repeated cords seen / null M | If each cord were a Spanish word (5-95%) | Neighbour-knot order, p (M) | Power, letters |
|---|---|---|---|---|
| UR050 | 533 / 488, p 0.06 | 487-884 | 0.056 | 0.25 |
| UR054 | 76 / 41, p 0.0005 | 69-207 | 0.010 | 0.35 |
| UR055 | 30 / 18, p 0.01 | 186-369 | 0.60 | 1.00 |
| UR052 | 6 / 6, p 0.50 | 52-137 | 0.030 | 0.85 |
| UR051 | 0 / 0 | not run | 0.13 | 0.00 |
| UR039 | 17 / 17, p 0.59 | not run | 0.29 | 0.10 |

- UR054 is the one strong excess. Half of it is flat rows (5,5,5 nine times): without them 40 against 31, p 0.075. A habit of
  tying neighbouring knots alike explains it as well as a code does. Three pairs of its records share turns and positions
  (cords 18/19, 59/60, 86/87 in the script's numbering); one of each was dropped as a possible copy.
- UR055: letter-by-letter Spanish would have been detected every time and was not. A word-per-cord code would give far more
  repeats, as it would for UR052. One odd item: 7,7,7,7,6 occurs on four cords.
- About 20 p-values were looked at, so 0.01-0.05 on its own means little.
- Identical rows of 4+ knots between khipus: 9, chance 8.0, p 0.40. No shared vocabulary.
- Neighbouring cords have similar totals on five of six (not UR050), which fits sections of a record or a tying habit.

Limits: only turn counts were tested, not colour, fibre, ply or knot direction. Spanish stands in for Quechua. Cord order on
the canuto khipus is uncertain (the Field Guide says cluster information is missing).

Scripts: `khipu_sequence_test.py`, `khipu_strict_null.py`, `khipu_clean_test.py`, `khipu_ur054_patterns.py`; the strict and
clean runs are in `khipu_test_output.txt`.

## Copan Temple 26 inscription (1 Jan 2027)

Result: not secret writing, and not an unread script. Closed as a cipher target. One number conflict is left open.

What it is (Stuart, on Maya Decipherment, citing his 2005 chapter, pp. 387-390, which was not read): a text round an inner
doorway in which each Maya full-figure block has a partner block drawn in a Teotihuacan-looking style. Stuart and Taube
treat the partners as Maya writing in a borrowed "font"; Stuart says the odd glyphs are paired with legible ones so the text
can be read. Helmke and Nielsen (2021) leave it out of their Teotihuacan sign count as a later imitation.

Drawings used: Stuart's opening section (blog, 2010) and Moreno's redrawing of the whole text (page 2 of the FLAAR lecture
PDF of 17 Nov 2026). Neither is copied here; both are other people's work. No photograph was checked.

Numbers on the left edge of the Teotihuacan-style blocks, read here from the drawings (bar = 5, dot = 1). Columns are
counted from the left jamb = 0:

| Block | Drawn | Value | Set against |
|---|---|---|---|
| Row 2, column 0 (Stuart's A2) | 1 bar | 5 | Stuart: 5 Imix. Agrees |
| Row 3, column 0 (A3) | 1 bar, 2 dots, top broken off | 7 or 8 | Stuart: 4 Kayab. **Conflict** |
| Row 2, column 3 | 2 bars, 2 dots | 12 | 12 Muluc 7 Muan (9.13.18.17.9), the stairway date Stuart gives. Fits |
| Row 2, column 4 | 1 bar, 2 dots and a broken middle | 7 or 8 | Same date; Muan is a bird month and the Maya partner shows a bird. Fits if the middle is a filler |
| Row 1, column 1 | 3 bars, 2 dots, middle hidden by a hand | 17 or 18 | not placed |
| Row 1, column 2 | 2 bars, 3 dots | 13 | not placed |
| Row 1, column 3 | 2 dots and a filler | 2 | not placed |
| Row 1, column 5 | 1 bar, 3 dots | 8 | not placed |

- So the partner blocks do carry real numbers, not just decoration. The 12 / 7 Muan match is this session's own
  observation, made after the fact and not checked against Stuart 2005.
- The conflict: Stuart's date is sound arithmetic (`maya_calendar.py`: 9.13.14.0.1 = 5 Imix 4 Kayab), and 8 Kayab cannot go
  with Imix. Both drawings show the bar. Either the edge is not a number there, or the carver's two columns disagree, or the
  published reading was explained in the 2005 chapter. Do not claim an error without the chapter and a photograph.
- About 23 partner blocks survive in whole or part and few signs look repeated, so a statistical test would say nothing.

## Early European ciphers in the Americas

Columbus (1500, the Bobadilla inquiry): three searches found no cipher letter. Varela's 2006 edition was not opened.

## What is left, in order

1. Khipus: sequence test done (above). Read Clindaniel 2019 and Radicati 1990 before any further test; colour and fibre are untested.
2. Read Houston's chapter in Bodel and Houston 2021, and its references, for named objects with unread hidden texts.
3. Copan Temple 26: done (above). Open only for the A3 number: Stuart 2005, pp. 387-390, and a photograph of the block.
4. Copador corpus (UNC 2024): ask whether the sign table is public.
5. Varela 2006 for any cipher in the Bobadilla inquiry.

## Sources

- https://journal.oraltradition.org/wp-content/uploads/files/articles/25ii/05_25.2.pdf
- https://www.cambridge.org/core/books/hidden-language-of-graphic-signs/8F4F39D4D54D1619435D39A8E8FE8DEC
- https://www.cambridge.org/core/books/religion-writing-and-the-shaping-of-the-classic-maya-world/weaving-in-stone/A613B4528CC91F725680E11E2E7E0FBA
- https://elsevier.es/es-revista-estudios-cultura-maya-96-articulo-reflection-as-transformation-mirror-image-structure-S0185257413713789
- https://peabody.harvard.edu/altar-q-and-cop%C3%A1n.md
- https://our.unc.edu/abstract/kisley-a-new-catalog-and-quantitative-analysis-of-copador-glyphs
- https://research-repository.st-andrews.ac.uk/bitstream/handle/10023/12326/Hyland_2017_CA_TwistedCords_AAM.pdf
- https://zenodo.org/records/18025748
- https://mayadecipherment.com/2011/11/09/the-unusual-glyphs-of-calakmuls-stela-52/
- https://mayadecipherment.com/author/kawil/page/24/
- https://www.mesoweb.com/bearc/caa/AA01.pdf
- https://curis.ku.dk/ws/portalfiles/portal/283915060/2021_VL_55_2_029_073.pdf
- https://flaar-mesoamerica.org/wp-content/uploads/2026/11/Teotihuacan-en-Casa-lecture-abstract-for-web-pages-and-social-media-Copan-Teotihuacan-iconography-and-epigraphy-1.pdf
