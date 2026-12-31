# Armenian sweep (31 Dec 2026)

Aim: Armenian writing hidden by cipher that nobody has read, best before 1400. Work by Claude Code.
Eight rows are in `candidates.json`. No manuscript was seen: "seen" means the page of a printed colophon volume.

## Texts read here

**Yerevan, Matenadaran 1028, Mashtots, 1296, line 1** (Matevosyan no. 626, p. 786, editor: "could not be read").
Cut the line in two halves and take a letter from each in turn:

- printed: `իխնակւդդրսնաևդուիա | շասրաաջիքըկլզրղյշյ` (18 letters and 18)
- read: `Իշխան սարկաւա[գ] [զգ]իրքս ընկալ և զ[գ]րող[ս] յիշա`, "Deacon Ishkhan, receive this book and remember the scribe"
- The print has դ, ջ and ւ where the sense needs գ, զ and ս (five letters). The open colophon names the patron as the deacon Ishkhan.
- Control: 200,000 shuffles, read the same way, never gave `իշխանսարկաւա`; `իշխան` alone came 12 to 18 times.
- **Line 2, partly.** The same order gives `իղխանզդիրսաեսնկարդաթեկդրսապդոիսէ`: `Ի[շ]խան, զ[գ]իրս` ("Ishkhan, the book"), then `կարդա`
  ("read"). The letters between may be `վասն`, "for reading": the closest phrase in the corpus is `զսա վասն կարդալոյ կամ
  աւրինակելոյ`. That is a guess. The last 13 letters, `թեկդրսապդոիսէ`, are unread.
- Control for line 2: windows of 8, 10, 12 and 16 letters were compared with the colophon volumes, with and without look-alike
  letters. The real text beat all 40 shuffles each time. It also beat five other reading orders and the unchanged text.
- A plain letter model does not support line 2 (597 of 20,000 shuffles do as well), so the print probably has errors in it.
- Data, key and control: `yerevan1028_1296.json`, `scripts/check_1028.py`, `scripts/phrase_1028.py`.

**New Julfa 478, Commentary on the Liturgy, 1295** (Matevosyan no. 608, p. 763, printed without comment).
Swap units with tens and hundreds with thousands (a table in Abrahamyan 1959):

- `ի զ չ շ ի լ շ բ լ ց շ ց վ հ լ ք շ մ ժ վ մ բ զ լ ս չ ի` gives `բկւրբ գրիգորոյ է գջրս այս իկգմւբ`
- With three look-alike letters corrected: `սուրբ Գրիգորոյ է գիրս այս ...`, "this book is Saint Gregory's". The last six letters are unread.
- The open colophon says the book was written in the monastery called Saint Gregory.
- Control: in 200,000 shuffles, any of the eight tables gave `գրիգոր` 7 times. By the letter model 91 of 20,000 shuffles score as
  well as the uncorrected reading. The three corrections are ours.
- `գիրս այս`, "this book", is an ordinary phrase: 8 times in the colophon volumes.
- The last six letters give `իկգմւբ`. All tables, look-alike letters and sums were tried; nothing beats its control. `այսիկ. ամէն` would
  need three changed letters out of four, so it is only a guess.

**Smaller steps.** Yerevan 8956 line 2 is the sum cipher and ends the scribe's name Martiros. The first group at Zile
(1465) gives "Grigir" by neighbour pairs. Yerevan 6862 (1485) is letter value times dots and gives "Abr[a]ham" but for
two letters; the editor had read most of it, so it has no row.

Was there an earlier reading? None in known.py, DECODE, Abrahamyan 1959 (cipher chapter read in full) or web searches by shelfmark
and scribe for all eight rows. Two places remain: Abrahamyan's 1978 book, and a 2025 article, "Two new-found cryptograms",
in the Bulletin of the Matenadaran. Neither was available.

## Tried without result

Systems: three rank swaps, neighbour pairs, letter or neighbour, any rank swap letter by letter, two reversals, sums.
Orders: forward, backward, two halves (three ways), odd then even. Each text has 54 trials, scored by a letter model of the
colophons, and 300 shuffles put through the same trials (`scripts/search.py`, `scripts/sums.py`).

| Text | Letters | Shuffles as good as the best trial |
|---|---|---|
| Yerevan 6201, last line | 15 | 233 of 300 |
| Yerevan 6201, last line with the bracketed letters | 19 | 208 of 300 |
| Yerevan 6201, rods turned into letters | 15 | 296 of 300 |
| Yerevan 470, f. 85a | 19 | 187 of 300 |
| Yerevan 470, f. 95b | 8 | 69 of 300 |
| Yerevan 470, f. 116a | 10 | 8 of 300, but no sense |
| Yerevan 6208, end | 7 | 60 of 300 |
| Zile, last group | 9 | 35 of 300 |
| New Julfa 478, end | 6 | 107 of 300 |
| Gospel of 945 | 13 | 252 of 300 |

The long phrase search was run on MS 1028 only: the other texts gave no candidate reading to test. No sum cipher shows in any
of them. These texts are too short, or too badly printed, to settle without images.

## Abrahamyan 1959, chapter IX, read in full (from the scan text)

He reads every example he prints. One reading is provisional. Shelfmarks are of the Yerevan Matenadaran unless named.

| Kind | Examples | Read by |
|---|---|---|
| Rods and dots | 763 (1408), 2939, 2000, 6273, Galatia 30 | Khachikyan (763), Abrahamyan |
| | Shatakh Gospel (1339), left by Lalayan and partly by Khachikyan | Abrahamyan |
| | Treasure note of Bishop Trdat Palian, two keys | Abrahamyan; also Mesrop Grigoryan |
| Letters with dots | Grigor Tuteordi (1154), 193, 6644 | Alishan, Abrahamyan |
| | Venice 234 and 5198, both left unread before | Abrahamyan |
| Rings, fractions, staves, claws, numerals | 8716, 2001, 2370, 3404, 7104, Etchmiadzin 47, Galatia 249, Brosset's texts | Abrahamyan and earlier |
| Rank swap | Avan inscription (7th c.), Vienna 7 (1439), 1548, 6644 (1532), 817 (1414), 4107 (1420) | Ghafadaryan (Avan), Abrahamyan |
| | 8587 (1373), left by Adjarian and Khachikyan: "this book is Hakob's" | Abrahamyan |
| | **Ankara 164: `Ter Paghtesar, of Tokat`; he says it needs review** | Abrahamyan, provisional |
| Neighbour letter | Pirghalemian's note (1313), Galatia 265, Sargisian's word, 6644 (1527) | Khachikyan, Abrahamyan |
| Sums | 1866 key, Surmeyan's and Conybeare's texts, Tashian p. 997, 193, letter of 1727 | Abrahamyan |
| Sums with rank swap | 1424 (1620) | Abrahamyan |
| Triads | Oxford, Bodleian (two texts), "Surb Mesrop" | Abrahamyan, Adjarian |
| Medical signs | Berlin Or. 805, 6644, 6731, Cyprus 16, Ankara 138 | Baramian, Abrahamyan |
| Mirror, syllable, square, Greek letters | Sevan (1448), Haghpat, Anania's problems, 1242, Jerusalem 1297 (1163), Zmmar 2 (1178) | Ter-Mkrtchian, Abrahamyan |
| Date and name riddles, acrostics | 3507, 1864, 2311, 545, 8636, 4163, 2190, 2370, 3082, Jerusalem 371, Vienna 321 | Abrahamyan |

## Printed volumes searched (scan text, for the Armenian cipher words in old and new spelling)

- With finds: Matevosyan 5th-12th c. and 13th c. (3 parts); Khachikyan 15th c. (3 volumes in 6 parts); Abrahamyan 1959.
- Cipher notes, all read by the editors: Tabriz (Adjarian), Conybeare's British Museum catalogue (no. 77; no. 98 is held already).
- Nothing unread: Khachikyan 14th c. (2 parts), Caesarea, Gagean, Vrastani, Gherla, Armenopolis, two United States lists,
  Kostaneants' inscriptions, Joannissiany, Brosset's Ejmiatsin list, Kurdian, Chester Beatty, Paris, Bodleian.
- Harutyunyan 2023 on inscriptions, searched by keyword: every inscription it cites is read.
- Abrahamyan 1959, chapter IX: read in full, see above.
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
2. Print to consult: Abrahamyan 1978; Ter-Avetisyan 1970, pp. 744-746, for the letters of Julfa 478; the 2025 article.
3. From here: nothing more without new images or those books. www.matenadaran.am is not allowed by our network.
