# duben1764: rule for outcome.fraction_read

Written 27 Dec 2026 before the count was run; SHA-256 in RULE.sha256. **Not blind**: the per-document shares already filed in
profile.json, and the files counted, had been read before this rule was written, so the approximate result was foreseeable.
The hash shows only that the rule was not changed after the count; the order rests on our own record.

Repository rule applied (README, 19 Nov 2026): a word is read when the key gives it, or the plain text of the time beside it does,
with nothing supplied. Probable, supplied and unresolved words are holes. Only words written in cipher count.
Words are runs of letters (`[^\W\d_]+`), so an elision makes two words; figures are not words.
The result is truncated, not rounded, to three decimals. It is filed whatever it is.

Scope: the eleven entries of `documents[]`, pooled over words. Letter 96 (used to build key_c01) is not in `documents[]` and is not counted.

1. Letters with a decipherment of the time: words of its transcription; struck words out, insertions in; a word marked `[?]` is a hole.
   6 Mar 1764 (`tx/p1764-03-06.txt`, both parts, so 101R-102L and 104R-105L together); 15/4 May; 15 June; 20/31 Aug; 5 Oct; 31 Dec 1764.
   5 Oct: the date line 120.00 is out. The closing formula that only the cipher carries (119R.04-05, "le tres humble et tres obeissant
   serviteur et fidele sujet") is added as 10 holes. 31 Dec: 127.00 (archive note) is out; `equelala` is a hole.
2. 15 Nov 1765: rows of `sysA_1616/close1616/strict_1765-11-15.tsv` are gloss words, all read; the stretch at 125R.13 that nothing reads
   is one more word, a hole.
3. 90R-93L (no decipherment of the time): `count_words.py` on the strict reading; only unmarked words are read.
4. 87-89: rows of `cvg_87-89/counts/k259.tsv`; only `class` = sure is read.
5. Printed 1771 fragments (decoded, not read): 13 words, all holes.

What it does not say: most of these words are read through the decipherment of the time, not by the rebuilt keys alone.
