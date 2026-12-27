# Protocol, written before any cipher sign of the two texts was copied or the key applied (27 Dec 2026)

Texts: A = NA 1.05.03 inv. 337, scans 356R-358L (letter of Jan Nepveu, 28 Mar 1769). B = inv. 375, scans 391R-395L (report of L. Spengler, c. 1781).
Key: targets/suriname1743/key_1739.tsv as merged (sha256 9490752ba5bea7a98263f3a9b5b6f195e1a41921b837c57d0d8cf2e2262a74fb). Not changed.

## Not blind (declared)
One AI agent does all the work. It has already read the key table and the reading of the 1768 report, so it is not blind to the key.
It has seen the scans at most as a whole. The copy is made by shape, line by line, with the codes of key_1739.tsv, and is
frozen (sha256) before the key is applied to it by script. No second reader. For B the gloss above the first lines is visible.

## Test 1: is it this key? (per text)
Sample: the first 60 or more cipher words (A) copied and frozen before any decoding. For B, the first 300 or more cipher signs after the glossed lines.
Statistic S: A = share of cipher words of 3+ signs whose key output is in lang/lexicons/nl.json.gz of origin/main (j=i, v=u) or in the word forms
counted in 1768_words.tsv. B (words run together) = share of signs covered by a longest-first cut into such words of 4+ letters.
Controls: the same frozen copy decoded with 200 keys whose values are shuffled among the signs (seed 1739), scored the same way and mixed with the
true key in one list; the script reports only the rank.
Pass: true key ranks 1 of 201 and S(true) is at least twice the best control. Otherwise: "not this key", stop for that text.

## Test 2: reading
A cipher word is "read" only if the key gives a Dutch word sign by sign as copied from the image; merged signs {C/E}, {y/Y}, {&: b/s}, {r/v} only where exactly
one value gives a word (rule of targets/suriname1743). A word wrong by one sign, or fitting two words, is a hole. Sense never fills a hole.
Re-examination of the image after decoding is allowed for words that do not read, but every change is logged in a table and reported;
the share before any change is reported too.
Level: "read" from 95% of cipher words sure, "read in part" below, over the whole document. The clear words are not counted.
