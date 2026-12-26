# vatgr308: an owner's note in invented signs (Vat. gr. 308 pt. 2, f. 361r)

Status: finished (key recovered from the signs alone; read in part; write-up `docs/vatgr308.html`)

Vatican Library, Vat. gr. 308 pt. 2, 14th century, commentaries on church hymns ([f. 361r, image 373](https://digi.vatlib.it/view/MSS_Vat.gr.308.pt.2/0373)). Under the end of the text stand three lines of invented signs between crosses. Another
hand then wrote, on the same line, a recipe in ordinary Greek for finding out which of a couple will die first (our reading of its opening words; the Vatican record calls it "textus magicus (alia manus)").

Mercati and Franchi de' Cavalieri (Codices Vaticani Graeci I, 1923, no. 308): "361r subscriptio signis arcanis, quae legere nescio".

Found on 26 Dec 2026 in the sweep `research/sweep_2026-12-26_vatican_early/`.

## Result

40 signs of 15 kinds, one sign for each letter, spelled by sound (γεοργιου):

```
L1 a b a c d e f g d h f b d r q g h        βιβλοσ γεοργιου μερ-
L2 p d r h b d r p c g b k l m d r p d r    κουριου κλει??? ου κου-
L3 n l c b                                  ??λι
```

**Βίβλος Γεωργίου Μερκουρίου Κλει[δᾶ] [τ]οῦ Κου[..]λη**: "Book of George Merkourios Klei[das, son of] Kou[..]les".

- The first three words hold together with one key, and all their repeats fit. 35 of the 40 signs have a value that rests on them (11 values).
- From the sense only: four kinds of sign (k, l, m, n; five places) stand only in the last twelve places. With k = δ, l = α, m = τ the signs between Κλει- and -ου give Κλειδᾶ τοῦ. Kleidas is a known Byzantine family
  name: George Kleidas was metropolitan of Cyzicus in the 1250s and Gregory Kleidas a judge under Andronikos III (Wikipedia articles, not checked in PLP). Our George has not been found.
- The last name is Κου?αλη if l = α. κουναλη and κουφαλη would fit; nothing decides between them.

Counted by words, 3 of 6 are read without a supplied letter.

## How it was read

- Hypothesis: a note between crosses at the end of a book often begins with βίβλος. The first five signs have the pattern a b a c d, with the ι and the ο returning where γεοργιου needs them; μερκουριου then came out with
  only μ and κ new.
- Solver (`control.py`; Greek of the New Testament and of the catalogues, respelled by sound): in 2 of 4 runs the best solution begins βιβλοσγεοργιο. Best score -1.91 a letter; the best of four shuffled texts -2.05, the others -2.12
  to -2.35. The three-word opening is not given to the solver. In the other two runs it settles on nonsense at -1.98 to -1.99. The margin is small, and the whole reading with its names scores only -2.38, below the best
  solution of every shuffle. The solver gives some support to the opening and none to the whole. The New Testament in the model begins Βίβλος γενέσεως, which may favour the opening.
- An earlier transcription of ours split the sign for μ in two and gave "(A)merkourios" with 41 signs. The second transcriber, too, saw one joined sign (about 70% sure).

**Second transcription**: a separate AI agent of the same model family got only the images and sorted the signs by shape, without reading them. Its sequence has the same 40 signs, 15 kinds and the same repeats in every place.

## Earlier work

The 1923 catalogue could not read it. DECODE keyword search, `known.py` and web searches of 26 Dec 2026: no reading. Not seen: PLP, RGK, Manfredi and Potenza 2022 on the Greek books of Nicholas V.

## Remaining gaps

- signs k, l, m, n (five of 40, in Κλει[δᾶ], [τ]οῦ and Κου[..]λη) - blocker: too-short; k, m and n stand once and l twice, and no other text in these signs is known.

## Transcription doubts

- q (L1, before ερ-) - read: one sign, μ; checked: image, decode, transcription; a ring with a long bar and two strokes under it; as two signs it would be the ring sign l and a second sign.
- m (L2) - read: one sign; checked: image, decode, transcription; two equal hooks; the decode cannot settle it, because the sign has no value; the second transcriber was undecided between one and two.
- l (L2 and L3) - read: the same sign; checked: image, decode, transcription; larger on L3, with a longer flag; the decode cannot settle it, because the sign has no value.
- r (after every d but two) - read: a sign of its own, υ; checked: image, decode, transcription; it always follows d and makes ου.

## Escalation

- [x] siblings: only f. 361r of this volume was seen at full size; no other cipher is reported in the catalogue.
- [x] clear-pages: the plain text after the signs is another text in another hand.
- [x] known-keys: not the usual numeral cipher (the signs are not letters); not the keys of BnF Coislin 126 or Supplément grec 223.
- [x] print: see Earlier work.
- [x] key-rebuild: solver runs with and without phonetic spelling; the four open signs tried against names.
- [x] retry: read again at full size with the one-sign μ, which removed the odd "A-" before Merkourios.
