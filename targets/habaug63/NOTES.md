# habaug63: words in cipher in a book of magic and alchemy, Wolfenbüttel, Cod. Guelf. 63 Aug. 8°

Status: read. The 24 cipher words in the magnet and girdle recipes are read with the table written in the volume. The name on f. 32r (catalogue 3808) uses other signs and is not read; a proposal is given below.

## The volume

A small paper book in one neat hand, in Latin, German and Italian. All 160 scans of the Herzog August Bibliothek were viewed for this folder. It cites a Theophrastus (Paracelsus) printed in 1584, so it was written after that. It holds:

- *De Magnete Constellato*, thirty notes on the magnet, headed as from Doctor Heinrich Wolff to Doctor Andreas Musmann (?) of Ansbach (ff. 1-8);
- a secret water that makes the old young, with the epitaph of a dean of Breslau who is said to have grown new teeth (ff. 9-16);
- *De Cingulo Salomonis*, how to make the Girdle of Solomon (ff. 17-22);
- Gio. Francesco Scalglion's prayers against gout, written for the Emperor, with the name in cipher at the end (ff. 23-32);
- alchemical processes (ff. 33-71). The table of signs is on the last leaf (scan 158).

## What was hidden

Only the risky words are in cipher. In the magnet notes they are the ones about a wife's adultery, the bed, and stealing. In the girdle recipe they are the ones that tell you how to make it: calfskin parchment, how broad, cut to a strap, round you, in May. A reader without the table learns that a secret exists but cannot use it.

## The cipher

One sign for each letter. Many signs are Greek or turned Latin letters: epsilon for t, phi for o, omega for g, a reversed c for c, the same with a dot for s, 7 for i, a z shape for a. A `sch` has its own sign. Word division is kept.

19 of the signs in the text were met on the table as it stands, and `sch` too. The table's signs for k, q, w, y, z and ch are not used in the text.

## How it was read

The table was copied from scan 158 and applied without a change (`decode.py`). All 24 words are exactly what the table gives (`docs/_replay.py`). No value was fitted. `docs/_validate.py` (la-letters): pass; its solver, started from a random key without the table, came to the same key.

Two checks do not depend on the table:

1. The words complete the clear sentences they stand in ("Qui voluerit scire utrum ... fuerit ... an non?").
2. The Aberdeen Bestiary (f. 102v) has the same two magnet recipes in clear: the stone laid under the head of a sleeping wife, and the thief who burns lodestone powder on coals so that the household flees, thinking that the house is falling.

## Transcription doubts

- two words, one above the other (scan 15, item XI) - read: sancti above, sathane below; checked: image, decode; a tall sign crosses both words. The same tall sign is the h of dich and gehe on scan 50, so it belongs to sathane. Which of the two words the writer wanted is not certain
- first sign of casta (scan 15) - read: c; checked: image, decode; it looks as if it has a dot, which would make it s
- blot in dich (scan 50) - read: c; checked: image, decode; a blotted sign with a small reversed c written above it
- last sign of Maien (scan 50) - read: n; checked: image, decode; it has a flourish and could be taken for a b
- tall bar inside casta est (scan 15) - read: a dividing stroke; checked: image, decode; it stands between the two words, which are written close together

## The name on f. 32r: a proposal, not a reading

The line runs "à D(omi)no [signs] qui habet à Dox Pharmacopoeo Halensi in Inthal ad Oenum": from Master So-and-so, who has it from Dox, apothecary at Hall in the Inn valley.

The signs are not those of the table (Dudout's test). They look like Hebrew letters in a cursive hand, to be read from right to left:

- the left-hand group has seven signs. From the right, the second looks like kaf (k), the fourth like lamed (l), the fifth like yod (i), and the last like final nun (n);
- the right-hand group ends, from the right, in signs like alef (a), nun (n), a dot for yod (i), samekh (s), one unclear sign, alef (a) and vav (o).

The tract is headed "Gio: Fran:sco Scalglion". "Scalion" has seven letters with k, l, i, n in just those places, and "Fran(c)isco" would fit the other group. So the name may simply be the author's own, in Hebrew letters. Several signs are not explained, and the guess was made with the heading in view. It needs a reader of Hebrew cursive.

## Remaining gaps

- The name on f. 32r (catalogue 3808): needs someone who reads Hebrew cursive of about 1600.
- The dose sign after "hydropem curat" (scan 16) is a Greek word and an apothecary's sign, not cipher; not worked on.
- One reader, not blind. In the review of PR #4480 (27 Dec 2026) a second AI agent compared scans 14, 15, 49 and 50 and the table on scan 158 with the transcription and found no difference; scan 18 was not opened. No person has compared the transcription with the scans yet.
