# Protocol: the printed sources against passages (1)-(4) of R9241 (fixed 24 Dec 2026, before any comparison run)

Honesty first: both printed sources had been located and read when this was written, and the existing decode had been
read. Stevenson's summary and La Ferrière's text are external evidence used to fit, not a held-out test.

Sources: (S) Stevenson, CSP Foreign Eliz. vii (1870) p. 16 no. 47, English summary; (F) La Ferrière, Lettres de
Catherine de Médicis ii (1885) pp. 139-141, letter to de Foix of 15 January 1563 (1564), French, from a Record
Office copy. OCR from archive.org. Decode under test: passage literals at the foot of `texts/R9241_decode.txt`, unchanged.

M1. Are the ciphered passages printed in F? Normalise (lower case, no accents, v=u, j=i, y=i, letters only, bracketed
signs removed). For each passage take 30-letter windows every 10 letters; a window hits if some 30-letter window of
the target has difflib ratio >= 0.65. Score = share of windows that hit. Target: the letter as printed (footnotes left
in, which only adds text). Controls: 20 stretches of the same length drawn (seed 1564) from elsewhere in volume ii.
Positive control: windows of the printed letter itself with 15 % of letters replaced at random must score >= 0.8.
Rule: a passage is "printed in F" if its score is >= 0.5 and above every control.

M2. Which passages does S render? Six calendar entries of volume vii (no. 47 and nos. 30, 36, 44, 45, 70) are shuffled
and given unlabelled to a separate agent that sees neither the decode nor the target's files; it writes for each a list
of French word stems (1563 spelling) that the French original might use. A program counts, per passage, the distinct
stems of 5 letters or more found as substrings of the normalised literal. Rule: a passage is rendered by S if no. 47
scores strictly above all five control entries and at least 3.

Rule for a new sign value (from S or F). Accept only if (a) the source has a specific word or name at the place of the
open sign, inside a passage that M1 or M2 attributes to that source, with at least four decoded letters matching the
source wording on each side; (b) one value fits every occurrence of the sign; (c) the sign occurs twice or more, or the
word is a proper name. Otherwise the sign stays open. Counts of words read are taken on ciphered words only, sure words
only; no word of S or F is written into the decode.
