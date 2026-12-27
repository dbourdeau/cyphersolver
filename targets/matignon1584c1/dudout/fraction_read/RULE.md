# matignon1584c1: rule for outcome.fraction_read

Written 27 Dec 2026 before the count was run; SHA-256 in RULE.sha256. **Not blind**: the per-document shares already filed in
profile.json, and the files counted, had been read before this rule was written, so the approximate result was foreseeable.
The hash shows only that the rule was not changed after the count; the order rests on our own record.

Repository rule applied (README, 19 Nov 2026): a word is read when the key gives it, or the plain text of the time beside it does,
with nothing supplied. Probable, supplied and unresolved words are holes. Only words written in cipher count.
Words are runs of letters (`[^\W\d_]+`), so an elision makes two words; figures are not words.
The result is truncated, not rounded, to three decimals. It is filed whatever it is.

Scope: the four entries of `documents[]`, pooled over words, one reading per leaf.

1. ff. 151r-152r: `texts/reading_marked.txt`, whole space-separated words as in NOTES (27 Nov 2026); a word with any mark is a hole.
2. f. 24r: `contributor_tydverk/f24_word_alignment.tsv`; read = given by the key or by the clear paragraph of the time under the cipher;
   `hole_unwitnessed` = hole.
3. f. 54r: `siblings/lecture/E1_reading_marked.txt` (ll. 3-12), same marks. Lines 13-14, transcribed in pass 1 only, are holes; their number of
   words is their number of signs divided by the signs per word of ff. 151-152, rounded up.
4. f. 85r (transcribed, no word reading): all holes; number of words estimated in the same way from the 456 signs of the arbitrated portion.

The sizes in 3 (ll. 13-14) and 4 are estimates, used only in the denominator. The same total with the signs per word of f. 54 is printed beside it.
Any cipher on f. 54r above line 3 is not transcribed, is not known in words and is not counted.
