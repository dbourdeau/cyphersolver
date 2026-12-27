# Karlsruhe 340, p. 110: two red lines in a mixed alphabet, early 9th century

Status: in progress (the red lines read, 8 of 8 words, short text; earlier printed reading not yet excluded: Bischoff 1952, pp. 52 f., must be opened before any claim of novelty)

Karlsruhe, Badische Landesbibliothek, Hs. Karlsruhe 340, p. 110 (last page). Homilies of Caesarius of Arles, first quarter of the 9th century,
Main region, written mainly by the deacon Reginmaar for a community of women "ad lapidum fluminis" (Karlburg has been proposed).
Image: https://digital.blb-karlsruhe.de/id/8145503 (free, no login). Found and read on 26 Dec 2026 by Claude (Claude Code) in
`research/sweep_2026-12-26_stgallen_bern_karlsruhe/`.

## What is on the page

1. End of Reginmaar's note in red uncials, in clear.
2. Two red lines in a mixed alphabet: 34 signs, with red dots.
3. A red square of nine capitals: V D H / L E X / C I R, with thin red lines from the E to the corners.
4. In brown ink, `pxfrnbtxsfstnpbk(s)` with neumes running on up and down the page.
5. Later pen trials (*fra sapi. fabrice mundi*, *Gloria patri* with neumes).

BStK Online no. 322 lists the page as "Federproben; Alphabet; Schrift".

## Reading

*Multus est labor, sed maior e(st) premiu(m) et(er)num.* "Great is the labour, but greater is the eternal reward." See `reading.md`.

## How the alphabet was found

Bischoff (1954, no. 28) says that Vienna, ÖNB, Cod. 2223, ff. 20r, 20v, 21r, 56r, 72r uses the same mixture of foreign alphabets, with up to
three signs for a letter, and that both books probably come from one scriptorium. He prints no text there. In the Vienna book the signs
stand for the first words of sections whose text goes on in ordinary letters, so the plain words are known:

| leaf | words in signs | next words in clear |
|---|---|---|
| 56r | D\|omino eximio | et in Christi caritate plurimum (Fulgentius, letter 8) |
| 72r | F\|irmissime tene et nullatenus du | bites (Fulgentius, De fide ad Petrum) |
| 20r | Q\|ui | manducat carnem inmundam |
| 21r | D\|uodecim | triduanis (heading: De duodecim triduanis) |
| 20v | S\|idie (si die) | sacrificii quis vomitum fecerit (least sure) |

On f. 56r the same sign stands three times where the text has i, twice for m, and the sign at the beginning and end is the same o. On f. 72r
all 25 signs fit. Sign lists: `cribs.txt`; alphabet with grades: `key.tsv`; `python decode.py` rebuilds and applies it.

## Evidence

- 14 of the 34 signs on p. 110 have a value fixed by the Vienna text, without looking at the Karlsruhe words:
  `m . . . . . e . t l a . o . . . . m a i . . e . r . . i . e . n . .`
  Two more (the e and m of *premium*) match signs in the less sure Vienna places, f. 20v and the rubbed end of f. 21r.
- The other values come from the context. Three of them are tested by repetition: Z = u three times, sigma = s three times, rho = r twice.
- The red dots were not used to find the words. They fall between syllables everywhere: mul·tus·est la·bor·sed, ma·ior·e(st)·pre·mi·u(m)·e·t(er)·num.
- The bar over the lone e (= est) and over t (= ter) is ordinary Latin abbreviation.
- Shape against value is not perfectly regular: one sigma-like sign stands for t in *multus*, the plain theta is e in *sed* while the tailed
  theta is t. The scribe drew letters from several alphabets, so this is expected, but these two values rest on context only.

## The red square (proposal)

Read along the four lines that pass through the central E: H-E-C, L-E-X, D-E-I, V-E-R, "haec lex Dei ver(a)". The thin red strokes join
the E with the corners V, H and R (the fourth, towards C, is very faint), which is how the diagonals are to be read. The order of the words
and the ending of *ver* are guesses.

## Prior art

- Bischoff, MIÖG 62 (1954), no. 28: names the page and the system, no text. He refers to B. Bischoff in *Libri Sancti Kyliani* (Würzburg 1952)
  52 f. **Not opened.** His count of signs per letter suggests that he had read at least part of it.
- *Die Karlsruher Handschriften* I (Brambach's catalogue), pp. 36 f.: prints Reginmaar's note, not the signs. BStK Online no. 322: no reading.
- `research/clm6411/NOTES.md` (this repository) saw the page and noted that the signs have no glosses.
- Web search for the Latin words, the scribe and the shelfmark, 26 Dec 2026: no reading found. DECODE: no Karlsruhe record.
- H. Hoffmann, Deutsches Archiv 2010, and F. Lifshitz, *Religious Women in Early Carolingian Francia* (2014), discuss Reginmaar: not opened.

## Transcription doubts

- last sign of line 1 (DC) - read: d; faded, a round sign open at the top; from context only
- last mark of line 2 (FM) - two dots and a stroke; m of *eternum*, or only an end mark
- Vienna images are only about 900 by 1,300 pixels (the largest the library serves)

## Remaining gaps

None in the two red lines. Bischoff 1952 not seen (print only, not found online).

## Escalation

- siblings: Vienna 2223, five places, used. Clm 6411, f. 1r, placed near this alphabet by Bischoff, was tried on 26 Dec 2026 and does not
  read with it (`research/clm6411/NOTES.md`). Paris lat. 12048 (Gellone), f. 264r, was compared the
  same day: only omega agrees for certain, so it is not the same alphabet (sweep README).
- next: open *Libri Sancti Kyliani* 52 f.
