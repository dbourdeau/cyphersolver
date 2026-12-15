# Addition of 6 Dec 2026: the edge groups, the day word, the keyword

By Brandon Murphy - zoomequipd, with Claude (Anthropic). Nothing filed by
Larry Beck or the maintainers is changed; this folder stands beside it.

The two open gaps of this target are the three letters at each end of the
message and the day of the month. Neither is closed here. What is added is
evidence: the letters were read on the images, their place in the message
was fixed, the sources and one neighbouring file were searched, the
candidates for the day word and the keyword were counted, and one outside
source was found that holds the fire to the 9th or the 10th of May.

## Files

- `edges.py`: the checks, standard library only. It reads
  `../transcription.tsv` as filed and writes nothing.
  Run from the repository root:
  `python3 targets/gowna1920/addition_2026-12-06/edges.py WORDLIST`
- `results.txt`: its output, with an English word list of 234,454 words (letters
  only) as WORDLIST. Any large list will do.
- `edge_readings.tsv`: the edge letters, the day group and the heading of the
  damaged sheet as read on the images, beside what is filed.

## What the checks show

1. Both complete copies come to 190 places as filed, 38 groups of five. The first group
   holds three edge letters and the first two letters of the text; the last
   group holds the last two letters of the text and three edge letters.
2. The damaged sheet is written in groups of five, six to a line. Every one of
   its 31 surviving pieces fits best on the line that a 38-group message
   gives it, 26 of them nowhere else. Its last line holds two groups, and
   the second begins W K and two strokes of a letter that can be Y (the
   image allows X, V, W or U as well). So the third copy had
   the same length and, as far as it survives, the same ending.
3. OENTH is one letter from TENTH, two from NINTH, three or more from every
   other ordinal up to twelfth. TENTH needs cipher X where both forms have a
   clear B; in Morse X is `-..-` and B is `-...`. The Volunteers'
   own list of operations (MA/MSPC/A/69, p. 31) dates the fire "9th.or10th./5/'20";
   the 9th was a Sunday, the 10th a Monday, and the telegram is of Wednesday
   the 12th.
4. Of 234,454 words, INTERVAL is the only one without a repeated letter that
   gives the filed table. If repeated letters are dropped, six more do:
   INTERVALE and five rare words.

## What was not done

- No image is reproduced here. The Military Archives say on their site that
  their material "may be reproduced, with permission from the officer in
  charge"; the pages were looked at and are linked, not copied.
- No held-out test: nothing here is a key or a reading that could be scored.
- `reading.md` and `profile.json` are not edited; the day keeps its mark.
- `transcription.tsv` is not edited. Two readings differ from it (Granard
  closing `YSO` for `Y?O`; damaged line 7 `WK` and a third letter for `W??`);
  they are in NOTES under "Transcription doubts" for the maintainers.
- Other files of the Collins Papers were searched only as NOTES says: four
  files, at small size.
