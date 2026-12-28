# rosamonde1915: rule for outcome.fraction_read

Written 27 Dec 2026 before the count was run; SHA-256 in RULE.sha256. **Not blind**: the per-document shares already filed in
profile.json, and the files counted, had been read before this rule was written, so the approximate result was foreseeable.
The hash shows only that the rule was not changed after the count; the order rests on our own record.

Repository rule applied (README, 19 Nov 2026): a word is read when the key gives it, or the plain text of the time beside it does,
with nothing supplied. Probable, supplied and unresolved words are holes. Only words written in cipher count.
Words are runs of letters (`[^\W\d_]+`), so an elision makes two words; figures are not words.
The result is truncated, not rounded, to three decimals. It is filed whatever it is.

Scope: the four entries of `documents[]`: the 22 telegrams of `texts/readings_dudout.md` and telegram 00304, sheets 2-3 (`dudout/00304/reading.md`).

1. English words of the readings; notes in parentheses and signatures in clear out. The words that NOTES lists as staying in clear (happy,
   Inuzuka, iron, trunk, know, own, Rosamonde, Porthos) and HATA are out everywhere, although some may be in cipher.
2. A word with a bracket or brace, or inside braces, is a hole. An unread mark is one hole, except the one of 9 Mar 1915 (group 8,
   ten letters), which is 3.
3. Where an unedited decode is committed (20 Feb, 26 Feb, 9 Mar and 7 Jul 1915, the seven telegrams of May 1916, 00304), an unmarked word is read
   only if the decode gives every one of its letters. This is stricter than the marks: letters settled later on plates do not count.
4. For the other eleven telegrams of 1915 no transcription is committed, so the marks alone decide. The count by marks alone is printed beside the result.
