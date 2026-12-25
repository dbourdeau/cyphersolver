# Penn Ms. Codex 545: the three cipher pages, broken from the ciphertext alone (second reader, 23 Dec 2026)

Status: key recovered from ciphertext-only; read in large part, not finished. No person has checked it.

- **System.** 2 is a null (single figure), 4 a single-figure letter (i), every other unit two figures; the signs `w` ("cs") and `a` count as figures or
  code signs. Homophones for the letters, plus syllables and short words (56 la, 60 il, 91 con, 69 del, 96 che, 66 et). About 80 units in all.
- **One key for all three pages.** The 1691 page and the 1695 pages decode with the same values (`codex545_decode.txt`): per-character score -1.9 (1691),
  -2.1 and -2.5 (1695), against -2.7, -2.75 and -2.9 for the best of 500 shuffled keys on the same pages. They also share four runs of four units
  (2 2 03 16; 71 17 53 2; 4 97 10 39; 81 06 2 2).
- **Control.** The same solver on invented messages of the same length and unit count, enciphered from Italian of the Relazioni with syllables and nulls, came back 97-99 per cent right
  in two of three trials; on the real units in shuffled order it finds nothing (-3.84 a unit against -3.38 before refinement). The control text is in no model training set for the
  it-cinquecento model (it-relazioni is a different corpus), but is earlier Italian.
- **Coverage** (share of units with a value): see `codex545_decode.txt`. A value is not a proof: the rarer units rest on one or two places.

## What it says (word divisions and the readings after "=" are mine; [..] unread or uncertain)

**6 January 1691.** "Stimandosi poco sicura la contra[..]se commune rinouata [..] delle [..] sei cento nonanta, per [..] in mano di [..] che hanno finito le loro cariche, si è pensato
di leuare essa [..] et ... l'annesso, che a tal effetto se le inuia ... con[..] seruire il resto della detta contra[..] ... e doue si dice di fuora 'della detta contra[..] rinouata ...
delle ... cento nonanta', si faccia 'rinouata ... delle ... cento nouanta'."
The subject is a common paper, renewed in 1690, thought unsafe because it is in the hands of men who have left office, and changed for the enclosed one. A cipher (contracifra) would suit the sense; the group 81 is not proved.

**22 October 1695.** "Delle amarezze fra il [..] et il [..] del Re Cat[tolico, ..] di V.S.(?) con la sua [..], si è sentito con dispiacere il successo ... si riconosce, et il suo attento zelo; et
la sua [..] io lo significo a [..] nella ... continuarne l'uso ... in ogni altra ne ritragga ... se compiaci[..] et la lo[de] che le comparte assai copiosa."

**10 December 1695.** "... la maniera ... intorno a [..] piccoli dissapori, in ma[..] cagione di [..] prigi[on]ieri(?) di Liuorno, fra il [..] et il suo figlio primogenito, et fra ... altri
seruigi che ella rende costì alla [..], uiene ascriuendo[..] a merito; [..] io lo significo a [..] ... al il uso."

## Open
81, 80, 83, 79, 55, 12, 72, a, w4, 0a, 14, 86, 98 and the units seen once or twice. Next: more crib work on the formula "[12] io lo significo a [83] di [80]"
(both 1695 letters), and the clear letters of the same weeks.

Files: `codex545_second.py` (second transcription), `codex545_solve.py` (letters only; does not solve it), `codex545_syll.py` (the solver that broke it),
`codex545_refine.py`, `codex545_check.py` (key, decode, shuffled-key control), `codex545_keytest.py` (comparison with held keys).
The solver takes the it-cinquecento 5-gram table from the main checkout's `lang/cache`.
