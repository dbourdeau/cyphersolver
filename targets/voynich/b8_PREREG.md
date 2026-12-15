# b8 pre-registration: does the cipher's lead in b7 come from the plaintext meaning anything?

Written 13 Dec 2026, after b7 was scored (results/b7.md) and before any b8 corpus was generated or scored.
`b8_score.py` records the SHA-256 of this file.

## Question

In b7 the cipher of Pliny's Latin (C7) reached 19 of 21 fit items and 16 of 26 held-out items; the generator with no
plaintext (T7) reached 12 and 14. That lead counts for a meaningful text only if it depends on the plaintext being a
text. b8 keeps C7's machinery and its frozen parameters (`b7_params_C.json`, no re-tuning, nothing fitted) and
replaces the plaintext by two sources with no meaning.

## Sources

- **S1, shuffled.** C7 exactly as scored in b7 (same table, same nomenclator), but the words of each of the four
  Pliny streams are shuffled once (`random.Random(seed * 13 + 5)`) before generation. Vocabulary and word frequencies
  of Latin are kept; word order, syntax and topic are gone.
- **S2, invented words.** No Latin words. For each stream, a sequence of the same length as the Pliny stream is made
  by a Simon process: with probability alpha a new word is invented, otherwise a uniformly chosen earlier token of the
  stream is repeated. alpha = types / tokens of that Pliny stream. A new word is spelled by a letter-trigram chain
  (start and end marks) trained on the Pliny tokens, length 1 to 15, and must not have been invented before in that
  stream. `random.Random(seed * 31 + 8)`. The whole cipher (bigram list, nomenclator of the most frequent words, table)
  is then built from these streams by C6's own build code with C7's frozen parameters.

S2 reads Pliny only for letter statistics and for two numbers per stream (length, alpha). Neither source reads
Voynich word types or frequencies. The parameters were tuned for Latin plaintext, which favours C7 over S1 and S2.

## Scoring

Seeds 1-5 each. The same 21 fit and 26 held-out items as b7, the real values and tolerances taken from
`results/b7.json` unchanged (H6 and H7 at 25% of the real value, with b7's absolute floors). An item is reached when
matched in at least 3 of 5 seeds. C7's own counts are those of b7 (19 fit, 16 held-out); it is not re-run.

## Readings fixed in advance

- **N (no separation).** A source reaches at least 15 held-out items and at least 18 fit items (within one item of
  C7 on both). Then the battery does not see whether the plaintext is a text, for that source: b7's lead belongs to
  the word-building machinery (units strung together from a table with many alternatives), not to meaning. If S2 gives
  N, a meaningless account using that machinery is level with the cipher on everything measured, and b7 stops counting
  against the meaningless hypothesis. If only S1 gives N, word order and topic are invisible but a real vocabulary
  still matters.
- **M (meaning shows).** A source falls two or more held-out items below C7 (14 or fewer). The items C7 reaches and
  the source does not are where the plaintext shows, and they count for a meaningful text to the extent that they are
  held-out items. They are listed by name.
- **Fit-only loss.** Held-out within one item but fit 17 or fewer: reported as a loss on tuned items, weaker than M,
  because the parameters were tuned with Latin in place.
- A source that reaches more held-out items than C7 is reported as such; it is not evidence for no meaning beyond N.

Expected before running (stated so it can be wrong): S1 loses the long-range and page items that need topic (MZ peak
R, adjacent-page overlap) and gives M; S2 gives M or a fit-only loss through the hapax and vocabulary items.

## Limits

One cipher design, one Latin author, parameters tuned for the meaningful source. N would not show the manuscript is
meaningless; it would show that this battery cannot tell, which removes b7 as evidence either way.
