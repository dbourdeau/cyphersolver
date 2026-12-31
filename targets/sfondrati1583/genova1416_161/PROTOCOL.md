# PROTOCOL genes-1416-160-161 (31 Dec 2026, written and hashed before any sign or word was copied, decoded or compared)

## Pieces
AGS EST,LEG,1416,160 (PARES 3578849): Pedro Gonzalez de Mendoza to Philip II, Genoa, 1 Dec 1582: ordinary writing, with short cipher passages struck out and their plaintext written above them.
AGS EST,LEG,1416,161 (PARES 6713921): duplicate of the same letter, three paragraphs in cipher, the rest in clear.
Images private (PARES), about 995 x 1425 px, never published.

## Known beforehand (declared)
The author of this protocol opened the six written images at reading size, knew the published key Cg.12 and its look, and saw that no. 160 (ordinary words + words above the struck cipher) looks like the clear text of what no. 161 has in cipher, paragraph by paragraph. No line was copied, decoded or compared.

## Parts, fixed by the layout of the pages
- Q1 = 161 image 1, 17 cipher lines <-> 160 image 1, first paragraph.
- Q2 = 161 image 2, 26 lines, and image 3, first 2 lines <-> 160 image 2, whole page.
- Q3 = 161 image 3, second cipher paragraph, 8 lines <-> 160 image 3, first paragraph.
- R = the short struck cipher passages of 160 (images 1, 2, 3).
**Learning part: Q1, Q3 and R (images 1 and 3). Reserved part: Q2** (and the passage R of image 2). Q2 is neither decoded nor compared with the clear before the key is frozen.

## Copies
Two blind copyists (AI models) per piece, independent, from enlarged strips cut at different heights, with SIGNS.md: shapes only, no key, no name, no language, no purpose. A third blind copyist settles each difference on the image. The copyists of 161 do not see 160. The copyists of the passages R of 160 cannot be kept from seeing traces of the words written above; declared.
Clear text of 160: two other independent copyists, who do not see 161; a third settles the differences. A word that stays doubtful carries [?] and is a hole.
All final copies are hashed before decoding and never changed.
Written form: a base y or j without right mark is the figure 7 (as for no. 153).

## Keys
- K0 = published Cg.12 (targets/sfondrati1583/key.tsv + addendum), unchanged.
- K1 = K0 + published rules and values: next-letter rule (Tomokiyo; genova1418), dot below = m, 25 = cl, 28 = fl, and the code words published from other letters (depot/CODES-153.tsv; status C words of olivares1585/key.tsv; genova1418/no15 twin values). List frozen in depot/K1-codes.tsv.
- K2 = K1 + values learnt on the learning part only. A value is added if the clear gives the same value in at least 2 places, or in 1 place where the signs on both sides give the neighbouring words exactly (marked "1 place"). K2 is hashed before Q2 is decoded.

## One measure, on Q2, with K2
Clear and decoded text are normalised in the same way: lower case, accents dropped, v=u, j=y=i, z=c, double letters as single, no spaces. A sign without value gives nothing (it counts against the key).
Agreement = 1 - (edit distance) / (length of the longer text), whole paragraph.
Controls: 200 keys (seed 20261231) made from K2 by shuffling among themselves the consonant values (numbers and letters), the five vowels, and the code-word values.
**PASS if agreement >= 0.85 AND agreement >= best control + 0.30.** Anything else is a FAIL, said as such. One run, no second measure, no softer rule. K0 and K1 on Q2, and a consonants-only control family, are descriptive.

## Comparison of the two pieces
Each passage R is set beside the signs of 161 for the same words: same signs, homophones, or other words. Descriptive.

## Count (rule #4889 and strict)
Words = words of the clear text of 160 that stand in cipher in 161 (Q1-Q3), and, for 160, words in the passages R.
- #4889: a word counts as read if the clear copy of the same message (or the words above the cipher) gives it without [?] and at least one sign of 161 is aligned with it without giving another word. A word the clear copyists mark [?], a word of 160 with no sign in 161, and signs of 161 with no word in 160 are holes or variants, listed one by one.
- Strict: the aligned signs give the word exactly (after the normalisation above) with K1 alone, that is with nothing learnt from these two letters; code words are given apart.
- Grades: sure = #4889 and exact with the final key; probable = #4889, with a difference of spelling or of one sign; restored = given by the clear only, signs without value; unresolved = the rest.
Threshold 95 % (#4889) for "read"; under it "read in part"; under 60 % "decoded, not read". Never "solved", "new", "first", "unpublished".

## Limits known now
All copyists are AI models, no person has checked. Hashes stay on this machine, without outside time stamp.
