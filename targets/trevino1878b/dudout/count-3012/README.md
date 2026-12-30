# Count with the decipherments of the time, 30 December 2026

A word that stands in a clear copy of the same message counts as read (Daniel Bourdeau, issue #4889, 29 December 2026). The Ministry's decipherments of 1878 stand in the same file as
the cipher telegrams. The count of 23 December left 15 words open; here each is compared with those texts.

| Text | Cipher words | Key alone | Key or clear of the time | Share | Bar (95 %) |
|---|---|---|---|---|---|
| A, 31 May, sent again 3 June (9922-54, with 9922-51) | 104 | 96 | 102 | 98.1 % | 99 |
| B, 3 June (9922-61) | 49 | 42 | 46 | 93.9 % | 47 |
| both | 153 | 138 | 148 | 96.7 % | |

The first sending, 9922-51, is the same text as A and is not counted a second time. "Key alone" uses both sendings of A, as before. *San Luis* is one number and two words, as before.

- **Rule.** [RULE.txt](RULE.txt) lists the holes and the criterion. It was written and hashed before the clear texts were opened for this count
  (SHA-256 `714a178d25d1707184a8dc855eb6bfb138b9e222072b5c06d2f31f8d7ce62e3b`; the hash was kept locally). The count is not blind: NOTES.md and key.tsv already gave the clerk's word at several holes.
- **Decisions.** [holes.tsv](holes.tsv): 10 words counted, 5 still open (*Guerrero*, *setenta*, *Garza*, *algunos*, *auxilios*).
- **Images.** An AI agent that knew the text looked at the clear pages (PDF p. 50, 53, 60) for these 15 places. They agree with `texts/contemporary_*.txt`. On p. 50 there is also a gap after
  "Naranjo que", where p. 53 has *salió*; the transcription does not mark it.
- **auxilios.** The clerk wrote *auxilio*, without the *s* that the cipher has. We did not count it. With it, text B would be at 47 of 49, just on the bar.

**Control.** Twenty words read by the key, drawn at random (Python `random.Random(3012).sample`, 137 words in the order of the readings, *San Luis* taken as one): in 19 the clear text has the same word at the
same place. The twentieth, *Ayala*, stands there only as letters, in *oprsahayala*. This tests the alignment, not the key, because the key was taken from the same clear texts.

**Sure words where a clear text differs.** *quien*: gap on p. 53, given on p. 50. *aquel*: p. 53 has *el*, p. 50 *aquel*. *no* (*no da muestra*): both have *ni*, the cipher has 132 *no*.
*ningún*: gap on p. 50, given on p. 53. *permitiendo*: p. 50 has *permite*, p. 53 *permitiendo*. The key gives all five, so they stay counted.

No person has checked this.
