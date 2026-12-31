# Three letters of 1673: count with the register copies (31 December 2026)

| letter | cipher words | key alone | with the register | bar |
|---|---|---|---|---|
| 31 October 1673, scan 0155 | 46 | 40 (86.9%) | **44 (95.6%)** | 44 |
| 4 November 1673, scan 0159 | 22 | 17 (77.2%) | **19 (86.3%)** | 20 |
| 9 December 1673, scan 0173 | 14 | 11 (78.5%) | **14 (100%)** | 12 |

By the answer to #4889 a word counts as read when it stands in a clear copy of the same message. The bar is 95%, or two holes under 40 words. `RULE.md` was written before the script was run, but with the words known. `count_words.py` takes the words from `decryption.txt` and writes `words.tsv`.

**Same message.** We looked at scans 0154-0155, 0158-0159 and 0173 beside inv. 11671 scans 0571, 0580 and 0670. The clear sentences before and after the numbers are the same, and so is the end of the letter of 31 October with its double date. The register has small changes ("van dit Hoff" for "van dit ryck") and leaves out "op een ander voet".

**31 October.** Filled: *Coninck van Denemarcken* (first 182), *hare Ho: Mo:* (137), *sonder*, *contentement*. Open:
- *sodbnig*, three letters from *soodanich*;
- the second 182: the register has only "Denemarcken" there. If the value from the first 182 is accepted, the count is 45.

The count is exactly on the bar: no word to spare. So the numbers of scan 0155 were copied once more from the public scan by new AI agents that had seen neither our copy nor the text. Every two-figure number is the same as in `transcription.txt` (one line was cut in the first set of images and was copied again whole). The blotted code is read "157 or 137"; we keep 137. The clear words have two earlier copies (`verification/`).

**4 November.** Filled: 182 and 126 (*Wolffenbuttel*). Open:
- **137, a word that our transcription leaves out:** scan 0159, line 13, "tot effective actie tegens 137 sal treeden". The register has a number there as well, "105." (scan 0580). So the letter has 22 cipher words, not 21. The sense fits *Haer Ho: Mo:*, the value of 137 on 31 October.
- 265: the register names one king, of Denmark, where the letter has two codes. Its value *Coningh van Vranckrijck* comes from the letter of 9 December. If it is accepted, the count is 20 of 22, on the bar.
- 123: the register has "Hertogh van Cöln"; *Cel* is our correction.

**9 December.** Filled: *minister*, 265, 221. "van Engelandt" is now seen on inv. 11671 scan 0670; before, we had it from a machine transcription only.

**Every page of the three letters** was looked at for more numbers (scans 0153-0155, 0157-0159, 0172-0173, some at reduced size): only the 137 above. `transcription.txt` is not changed.

**Limits.** AI readers only; no person has checked this. The letters of February 1673 and of 1674 are not counted again.
