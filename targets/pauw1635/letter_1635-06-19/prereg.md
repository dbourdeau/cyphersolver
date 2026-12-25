# Protocol, letter of the States General to the Prince of Orange, 19 June 1635 (NL-HaNA 1.01.02 inv. 4563, scans 0355-0357)

Written 24 December 2026, before any transcription file, script or score exists.

## Known beforehand
- The letter is in clear in the register; the ciphered passages are underlined, their numbers stand in the margin or between the lines. Nothing here is a first reading.
- The three scans were seen in reduced size by the agent who writes this. On scan 0355 it checked by eye that 85.20.triangle.19.38476977x fits "vanden heere de Knuyt" and that x, m, r, a, s inside words look like letter homophones. So the test is not blind for the agent; the copies of the cipher are made by agents who have no key.

## Material
- Training part: scan 0355 (right page). Held-out part: scans 0356 (left and right) and 0357 (left). Chosen by page number.
- Two copies of the cipher by two agents without key and without the clear text as a guide; differences settled on the image, listed. Two copies of the clear text, by two agents separately; differences settled on the image, listed.

## Key
- Numbers 10-78 inside words: rule of targets/pauw1635/key.tsv, unchanged: letter floor((n-10)/3) in a b c d e f g h i k l m n o p q r s t u w x y.
- Numbers standing alone and signs: values of targets/pauw1635/key.tsv, unchanged.
- Single letters used as signs inside words, and new word or name codes: read off the training part only, then frozen (SHA-256) before the held-out part is scored.

## Measure (one run)
Unit: ciphered word of the held-out part, paired by hand with the underlined clear word(s), pairing frozen before the score. Letter signs (numbers 10-78 and single letters inside words) are decoded and compared with the clear word by longest common subsequence: accuracy = matched letters / max(decoded length, clear length), summed.
Normalisation of both sides: lower case, v = u, j = i, ij = y; nothing else. "Spelling differs" is reported, not corrected.
1. Letter accuracy, numeric rule of pauw1635 only (letter signs without value count as errors).
2. Letter accuracy with the letter signs from the training part.
Controls: 200 keys with the letters shuffled (blocks of three kept, single letters shuffled among themselves and the alphabet), seed 1635; and the same with seed 24121.
Validated if measure 2 is >= 0.85 and >= best control + 0.30, with both seeds.
3. Words: share of held-out ciphered words given exactly by the frozen key; two counts, name codes as holes, and name codes left out.
Labels: 95 % or more of words = "read"; 60 % to 95 % = "read in part"; below = "decoded, not read". In every case "already known in clear".
After the score the clear text may be used to give values to the remaining codes; these are marked as attested once and are not part of the score.
