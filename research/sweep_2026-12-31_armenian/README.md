# Armenian sweep (31 Dec 2026)

Aim: Armenian writing hidden by cipher that nobody has read, best before 1400. Work by Claude Code.
Eight rows are in `candidates.json`. No manuscript was seen: "seen" means the page of a printed colophon volume.

## Texts read here

**Yerevan, Matenadaran 1028, Mashtots, 1296, line 1** (Matevosyan no. 626, p. 786, editor: "could not be read").
Cut the line in two halves and take a letter from each in turn:

- printed: `իխնակւդդրսնաևդուի | աշասրաաջիքըկլզրղյշյ` (the cut falls at letter 18 of 36)
- read: `Իշխան սարկաւա[գ] [զգ]իրքս ընկալ և զ[գ]րող[ս] յիշա`, "Deacon Ishkhan, receive this book and remember the scribe"
- The print has դ or ջ where the sense needs գ or զ. The open colophon names the patron as the deacon Ishkhan.
- Control: 200,000 shuffles, read the same way, never gave `իշխանսարկաւա`; `իշխան` alone came 12 times.
- A letter model of the colophons agrees for line 1 (0 of 20,000 shuffles score as well) but not for line 2 (597 of 20,000,
  and worse than the unread text), so line 2 is only partly right.
- Line 2 starts `ի[շ]խան զ[գ]իրս ... կարդա...` ("Ishkhan, this book ... read ..."). The rest is not understood.

**New Julfa 478, Commentary on the Liturgy, 1295** (Matevosyan no. 608, p. 763, printed without comment).
Swap units with tens and hundreds with thousands (a table in Abrahamyan 1959):

- `ի զ չ շ ի լ շ բ լ ց շ ց վ հ լ ք շ մ ժ վ մ բ զ լ ս չ ի` gives `բկւրբ գրիգորոյ է գջրս այս իկգմւբ`
- With three look-alike letters corrected: `սուրբ Գրիգորոյ է գիրս այս ...`, "this book is Saint Gregory's". The last six letters are unread.
- The open colophon says the book was written in the monastery called Saint Gregory.
- Control: in 200,000 shuffles, any of the eight tables gave `գրիգոր` 7 times. By the letter model 91 of 20,000 shuffles score as
  well as the uncorrected reading. The three corrections are ours.

**Smaller steps.** Yerevan 8956 line 2 is the sum cipher and ends the scribe's name Martiros. The first group at Zile
(1465) gives "Grigir" by neighbour pairs. Yerevan 6862 (1485) is letter value times dots and gives "Abr[a]ham" but for
two letters; the editor had read most of it, so it has no row.

Was there an earlier reading? None in known.py, DECODE, Abrahamyan 1959 (by keyword) or three web searches (for 1028,
Julfa 478 and Yerevan 6201). The others had no web search. Abrahamyan's 1978 book is the place to check first.

## Tried without result

`scripts/arm_tables.py` applies three rank swaps, neighbour pairs, next and previous letter, two reversals, the two-line
reading and letter values. Yerevan 470 (ff. 85a, 116a), 6201, 6208 and the rest of Zile gave no sense.
`scripts/control.py` and `scripts/control_words.py` are the controls.

## Printed volumes searched (scan text, for the Armenian cipher words in old and new spelling)

- With finds: Matevosyan 5th-12th c. and 13th c. (3 parts); Khachikyan 15th c. (3 volumes in 6 parts); Abrahamyan 1959.
- Cipher notes, all read by the editors: Tabriz (Adjarian), Conybeare's British Museum catalogue (no. 77; no. 98 is held already).
- Nothing unread: Khachikyan 14th c. (2 parts), Caesarea, Gagean, Vrastani, Gherla, Armenopolis, two United States lists,
  Kostaneants' inscriptions, Joannissiany, Brosset's Ejmiatsin list, Kurdian, Chester Beatty, Paris, Bodleian.
- Harutyunyan 2023 on inscriptions, searched by keyword: every inscription it cites is read.
- Abrahamyan 1959, chapter IX, searched by keyword and not line by line: the examples others left unread are read there.
  One reading he marks as needing review: Ankara 164.
- Scan text useless for Armenian, so not searched: Vienna, Munich, Berlin, Erzurum. Hovhannisyan 1880 on the Ani and
  Horomos colophons is also badly scanned; it explains date and name riddles.

## Excluded or doubtful

- Gospel of 945 (Matevosyan 5th-12th c., no. 68, p. 54): after the scribe's prayer stand the letters
  `յ. թ. կ. լ. ծ.ծ. կծ. ծծ. յ. կթ.`. The tables give nothing. They may be numbers or abbreviations. Worth a look by a reader.
- Yerevan 6333 (1460, Khachikyan no. 590): `յՔ ցր ց չվ`, seven letters, too short.
- Read by their editors: Yerevan 8587, 4077, 6300, 5223, Zmmar 198.

## Not available

Abrahamyan 1978 (not found online). On archive.org as loans only: Macler, the Cyprus list, two others.
iiif.archive.org closed with a 403 late in the work, so MS 6208's number could not be checked on the image.

## Left

1. Images of Yerevan 1028, 6201, 5554 (f. 7a), 470, 8956, 6208 from the Matenadaran, and of New Julfa 478.
2. From here: line 2 of MS 1028 and the last six letters of Julfa 478; Abrahamyan's chapter line by line.
