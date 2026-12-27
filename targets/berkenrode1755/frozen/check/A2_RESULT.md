# A2 test result (8 Aug 1756), 25 Dec 2026

Run by the independent checking agent (Opus 5.5) under `PROTOCOL_A2_test.md` and `PROTOCOL_A2_addendum.md`, with the hashed script and keys. No key, rule or script was changed after the decodes were hashed.

## Result
**Both keys pass on A2 by the written mark.** The mark: on groups 30 to the end, at least 60% of tested groups matched, and more than every one of the 1,000 controls.

| Key | Blind part (groups 30 to end) | Controls (1,000, seed 17560808) | Mark |
|---|---|---|---|
| K_B2B3 (primary claim) | **75 of 87 = 86.2%** | mean 30.9%, max 35 of 87 = 40.2% | **PASS** |
| K_B2_v2 (B2 only) | **37 of 41 = 90.2%** | mean 44.7%, max 23 of 41 = 56.1% | **PASS** |

## Void test: not void
- The source is NL-HaNA 1.01.02 inv. 11787, scan 135 right (fol. 127) to scan 136 left. Heading: "Ambassadeur van Berkenroode, dat 8 Augustus 1756, rec. 16". The copy ends "Compiegne den 8en Augustus 1756, (get.) Lestevenon van Berkenroode". Read on the image.
- It is the same writer, date and place as A2.
- The body is 272 words against A2's 325 groups. Many of A2's groups spell names letter by letter, so this length is expected; the copy is far from half the length.
- The copy follows the cipher in order from the first line to the last.
- One oddity: the finding aid describes inv. 11787 as "1756 januari - juni", but this folio holds letters of 5, 8 and 12 August 1756 in sequence.

## Clear copy
- `transcripts/A2_clear_11787.txt` (body) and `transcripts/A2_clear_11787_closing.txt` (closing formula).
- I read them from the full-size scans, now in `sources/raw/berkenrode_11787_2026-12-25/` with a `SHA256SUMS` file. I did not use the machine text.
- Both files were hashed into `HASHES_A2_test.txt` at 14:51 EST, before anything in `decodes/` was opened.
- Doubtful readings, none of them in a tested group: "Buktin" (or Bukten), "Admiraal" (flourish), "Republieq".

## Reported lines (not judged)
| | K_B2B3 | K_B2_v2 |
|---|---|---|
| Opening, groups 0-29 (not blind) | 10/13 = 76.9% (control max 84.6%) | 4/5 = 80.0% (control max 100%) |
| Whole letter | 84/100 = 84.0% (control max 36.0%) | 40/46 = 87.0% (control max 54.3%) |
| Content words, blind part | 22/23 = 95.7% | 10/10 = 100% |
| Blind part with the closing formula added | 75/87 = 86.2% (control max 40.2%) | 37/41 = 90.2% (control max 58.5%) |

- Adding the closing formula changes no group in either key.
- The opening lines show FAIL only because the controls also do well on so few groups; the opening is not judged.
- Full outputs: `check/A2_compare_K_B2B3.txt`, `check/A2_compare_K_B2_v2.txt`, and the `_closing` versions of both.

## The 12 blind misses with K_B2B3, and why
None of the misses shows a wrong key value. In each case the cipher uses the right value, and the rules decline the match.

1. **A short word used as a syllable.** The rules give no partial match to words of 2-3 letters.
   - 143 1890 *der*, in **der**angeeren
   - 201 3222 *in*, in Bukt**in** (a name spelled out)
   - 245 b846 *op* and 248 n503 *al*, in L'H**op**it**al**
   - 303 1794 *de*, in **de**partement
   - 117 1795 *den*, in wen**den**
   - 56 n504 *alle*, in **alle**gueert (4 letters as written, 3 after rule 2)
2. **Spelling that rule 2 does not cover.**
   - 161 235 *dog*: the copy has "dogh"
   - 265 b117 *naar*: the copy has "nae"
3. **A form the rules do not allow.** 234 v329 *werden* against "werd": rule 2 writes "werd" as "wert", which does not begin with the stem "werd". The same group also missed in the B3 calibration.
4. **Lost in the line-up.** 251 c47 *te* belongs to "te Napels". The best line-up gave "de" to 254 1793 instead, which is itself a syllable (ge-**de**-s-ig-neert). Either way one of the two counts as a miss.

The opening misses (not judged) are of the same kinds:
- 11 c792 *vinden* against "gevonden": a vowel change.
- 13 v337 *werden* against "worden".
- 20 b846 *op*, in **op**bouwen.
- 22 235 *dog* against "dogh".
- 34 2637 *geen* against "geene": 3 letters after rule 2, so only the exact word counts.

The B2-only key misses:
- 14 b155 *naderhand* against "nadere". This is the value that the B2+B3 key corrects to *nader*.
- Five syllable or line-up cases from the list above: 20, 117, 245, 251 and 303.

## Matches worth a second look
- Group 92: 2295 *en* matched the article "een" (rule 2 writes both as "en"). The true "en" stands next to it ("Fregatten, en een Transport"), so the count would be the same either way.
- Group 297: 2670 *gelijk* matched "Mogelyk" (n4 n5 + gelijk, a syllable use, allowed by the "contains" rule).
- Group 182: 1798 *de*, the doubtful B3 reading, matched "De Russische Edelman". This supports the reading 1798.

## Limits
- Only 87 of the 295 blind groups are tested. The others are letters (spelled names and words), groups not in the key, s-groups, or affixes. So the pass shows that the key's word values are right where they occur. It does not show that A2 is read.
- The controls are high for the B2-only key (max 56%), because its tested values are mostly short common words.
- The judged figure counts tested groups only, so it is not the share of A2's text that is read. The full reading of A2, with the letters, is still to do.
