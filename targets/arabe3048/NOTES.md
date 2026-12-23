# BnF Arabe 3048, ff. 63r and 64r: two passages in tree script in a book of recipes and charms (1785)

Status: attempted, open (known rule applied; 14 of 43 trees give words, too few to read as sentences; the rest is too short to settle without a second copy)

- Paris, Bibliotheque nationale de France, Arabe 3048 (Suppl. ar. 1047; Asselin 580). Gallica btv1b108844973, views 66 (f. 63r) and 67 (f. 64r), two pages a view; second scan btv1b11002670r.
- Vajda's typed notice (Gallica btv1b8470424s, view 549): two pieces; the second, ff. 21-155, a collection of recipes, charms and talismans in another hand, was finished
  on 23 Sha'ban 1199 (1 July 1785) by Ahmad 'Ali al-Kharbuti (name as read here from the notice). No cipher is mentioned. The online notice describes the same collection and mentions none.
- Found 23 Dec 2026 by a detector for branched signs in a sweep of the BnF Arabic manuscripts.
- Both passages stand in a harmful charm (ff. 62r-64r). f. 63r: after "and the incense" and a row of separate letters come 25 trees in three rows with two plain "and" signs; then "then you recite
  the conjuration seven times, the incense burning". f. 64r: after "finished and complete" come 18 trees in three rows with two "and" signs; then "the verse that is written on the potsherd" (Quran 27:48 ff.).

## Files
- `trees.tsv`: branches counted on each tree, with the doubtful ones marked. `key.tsv`: the rule as a table. `decode.py` (stdlib) writes `decoded.txt` and the chance test `control.txt`.
- `transcription.txt`, `decryption.txt`, `reading.md`, `translation.md`: the texts.

## Rule
Branches on the left give the rank (1 units, 2 tens, 3 hundreds), branches on the right the digit 1-9; together the abjad value of the letter. The letters thus fall in nine groups (a y q, b k r, j l sh ...).
- The same principle stands in a note in BnF Arabe 2682 f. 120v, where bars at the foot show the rank.
- Nearly the same nine groups with their numbers stand in this volume itself, in a table for a magic square on f. 86r (view 89): b k r = 2 20 200, t. s. z. = 9 90 900 and so on; the ninth square has y q gh = 10 100 1000 where the trees need a y q. No trees there; seen after the rule was in use.
- It is not the rule of the trees in Penn LJS 51 f. 63v (branches count the word of the abjad mnemonic and the place in it); that rule gives no words here.

## Reading
- f. 63r, trees 10-19: h. s. a l b a n d k r, hasaluban dhakar (dal for dhal), male frankincense. Seven of the ten counts are exact. Trees 10 and 14 have no left branch, and tree 11 has seven branches on the right where s. needs nine.
- f. 63r, trees 22-25: azraq, blue; three exact, tree 23 (z) has six clear branches and a blot counted as the seventh. The usual phrase is muql azraq, blue bdellium. Trees 20-21 before it give s l where m q l is expected: one tree missing, or another word. Not counted.
- "Male frankincense" (luban dhakar) stands in clear in a recipe on f. 59v, and "blue bdellium" on ff. 60v and 61v. Model readings of the page, found after the decipherment.
- Possible, not counted: f. 63r trees 5-9 (across the end of the first underline) sayila "liquid" (as in may'a sayila, liquid storax): trees 5 and 9 have one or two branches too many, and trees 1-4 do not fit may'a.
  f. 64r trees 1 or 2 to 3 zufr "nail" or onycha, trees 13-16 luban "frankincense" with one branch too many, and trees 4-7 ru'af "nosebleed".
- 14 of 43 trees give words: 10 from a clear count, tree 23 from a blotted one, three (10, 11, 14) fixed by the word. A second model counted these 14 trees blind to trees.tsv (claims review, 23 Dec 2026): 13 agree, tree 23 is 1/6 there.

## Chance test (`control.txt`)
Longest cover by terms of an incense list: f. 63r 11 letters (luban dhakar, azraq; not the opening h. s. a), reached by 0 of 4,000 random keys and 0 of 4,000 shuffles of the trees (best 7 and 10).
f. 64r 7 letters (zufr, luban), reached by 10 and 2 of 4,000. The list was written after luban dhakar and azraq had been noticed, so this is not a blind test. hasaluban was on the list before it was seen on the page.
Against a general Arabic word list the rule scores -162.6, the LJS 51 rule -227.9, a grid in alphabetical order -205.8; 12 of 3,000 random keys and 148 of 1,500 shuffles did as well, so that test alone is weak.
(That run and a search with 17,201 drug terms, which found nothing new, used text corpora outside this repository.)

## A second cipher in the same charm, not deciphered
Ingredients on f. 62r are written in separate letters or signs, a few with small plain words above (zift "pitch", asfar "yellow", two not read); a row of the same kind stands on f. 63r before the trees and in a title
on f. 64r. About 35 signs. Atbash, albam, shifts and other common letter exchanges gave nothing better than random keys. No key found on the 18 openings of the volume with the most signs.

## Prior art (23 Dec 2026)
Repository: the shelfmark only in a list of scans. Two web searches: nothing on this manuscript. Vajda and the online notice: no cipher. Tree alphabets themselves are well known in Arabic books (al-qalam al-mushajjar). No person who reads Arabic has checked the reading.

## Transcription doubts
- trees 1 and 4 (f. 63r) - read: 2/5, 2/6; checked: image, decode; the left side is one blot, so the rank is open; unread
- tree 11 (f. 63r) - read: 2/7; checked: image, decode; seven tips seen at full size, s. needs nine; read as s. from the word
- tree 23 (f. 63r) - read: 1/7; checked: image, decode, transcription; six clear tips and a blot at the top, 1/6 in the blind recount; z from the word
- trees 10 and 14 (f. 63r), 9 and 10 (f. 64r) - read: 0/8, 0/2, 0/8, 0/6; checked: image, decode; no left branch on the image
- trees 5 and 9 (f. 63r), 2, 7 and 8 (f. 64r) - read: 2/8, 1/7, 2/8, 2/8, 1/8; checked: image, decode; crowded, one branch more or less possible

## Remaining gaps
- f. 63r, trees 1-9 - blocker: too-short; nine trees in two underlined groups, two of them blotted, no word fits the counts
- f. 63r, trees 20-21 - blocker: too-short; two letters, m q l expected before azraq
- f. 64r, trees 1-18 - blocker: too-short; possible words only, and the trees without a left branch have an open rank

## Escalation
- [x] siblings: every opening with many signs in the volume looked at; no other tree passage. A second copy of the charm in another manuscript has not been looked for
- [x] clear-pages: the plain recipes of ff. 59v-61v give the same incenses, not the same text
- [x] known-keys: the LJS 51 tree rule and a grid in alphabetical order tried; neither gives words
- [x] print: two web searches, Vajda, online notice: nothing
- [n/a] key-rebuild: the rule is complete; nothing in it is left to rebuild
- [x] retry: unread trees run against a general word list and 17,201 drug and animal terms with slips allowed; nothing new
