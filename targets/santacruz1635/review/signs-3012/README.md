# D.156: fourteen signs read by a person, 30 December 2026

Prepared with Claude agents for Brice Dudout, who read the signs. Images: PARES 12878189, frames 3-6, not republished here.
Base: the merged transcription of `../blind-2412/`. The key sheet is unchanged.

## What was asked
Twenty questions, each with one place framed on the image and two to four shapes by the same hand taken elsewhere in the
letter, one per value, plus "other shape" and "illegible". Fourteen places are the sign on which a hole of the reading
hung; six are controls, signs read alike by the copies. Three questions ask where a small sign stands beside the hook
(inside, `be`, or next to it, `n i`) and two how three figures are spaced. No word, value or line was shown or told.

## Rule (written before the answers)
SHA-256 of the rule dbebcd8f72b87199bf7f24e624ee83fb59255c096447c188edbee3da9be7935d, of the answer key 3b2e8c68237ccf82311cdc2a6c4522e96544c28ae8bcb28f690d412ebf1d229f
(both in French, not filed here).
1. Answers count by value, not by drawing. Under 5 controls right of 6, nothing is used.
2. A hole closes only if the value chosen is the one the word needs with the unchanged sheet. Any other answer leaves it.
3. A sign already accepted in a read word is not reopened.

## Result
Controls 6 of 6. All 14 signs came out as the word needs (`answers.tsv`; boxes in pixels of the 1110 x 1562 frames).

| | read | words | share |
|---|---|---|---|
| as filed on 24 December | 560 | 600 | 93.3% |
| 3.22 counted as one word | 559 | 598 | 93.5% |
| with the 14 signs | 573 | 598 | 95.8% |

Count: `python ../../d179/tools/count.py ../../d156_d164/D156_reading_es.md`.

## Limits
- One reader, once. The preparer (Claude Opus) knew the reading, the key and the score, and chose the shapes offered.
- 4.17: the sign is an L with an extra stroke at the top in both blind copies. The plain L was the nearest shape offered.
- 5.02: the hook and the L both stand for n. Only the hook was offered.
- 5.09: the two gaps between the three figures are nearly equal.
- The merged files `D156_transcription_reread.txt` and `D156_decryption_reread.txt` are the output of `merge.py` and are not
  changed; where they differ from the reading at these 14 places, `answers.tsv` gives the sign.
