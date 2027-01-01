# BnF Arabe 2828, ff. 80v and 82v: the riding secret in digits, in al-Aqsara'i's war manual

Status: read in part (42 of 50 cipher words, 84%, are given by the table; the other 8 are slips of the scribe, corrected and marked, and count as holes). No word is left without a reading. Not checked by a reader of Arabic.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

A second cipher in the same volume, made of signs, has its own folder: `targets/arabe2828signs/` (one key, one entry).

## What it is

- Paris, Bibliotheque nationale de France, Arabe 2828 (Gallica btv1b11001776g, 176 views, one opening each, from microfilm). 15th century per the BnF catalogue.
- The BnF gives the title Nihayat al-sul wa-l-umniyya fi ta'allum a'mal al-furusiyya and says the author "est resté inconnu" (notice cc30744f, read in the Gallica manifest, 24 Dec 2026). 177 leaves; the first is missing. The text was
  identified here by comparison with three British Library copies of the work of Muhammad b. 'Isa al-Aqsara'i al-Hanafi, who died about 1349 (Qatar Digital Library).
- The digits stand in two answers on how to pick something up from the ground at the gallop: f. 82v (view 83, right-hand page, pencil foliation) and f. 80v (view 81, right-hand page).
- The author says why (f. 82v, in clear): "قد رمزته حتى لا يعلمه الا كل من عنده علم", I have put it in cipher so that only those who have knowledge will know it, against
  "the ignorant soldiers of our time". Lower on the page he says it again, and quotes a saying of the Prophet on not keeping knowledge from those who deserve it.
- All 176 openings were looked at on contact sheets: digits as cipher only on these two pages.

## The cipher

Each letter is written as its abjad number with the zeros dropped: 1 = ا ي ق غ, 2 = ب ك ر, 3 = ج ل ش, 4 = د م ت, 5 = ه ن ث, 6 = و س خ, 7 = ز ع ذ, 8 = ح ف ض, 9 = ط ص ظ (`key.tsv`).
So a digit leaves two to four letters open. On f. 82v a 9 also closes a word (29 of the 31 words); on f. 80v it does so three times (after مغرز, على and موخر). The copy of 1371 has the same 9 after مغرز.
The same undotted table stands on a page of BnF Arabe 2702 (`targets/qusuny1700/`), and the abjad values are common knowledge; nothing was recovered. On f. 80v the 5 is written with a loop like a small ه.

**The dots (corrected 25 Dec 2026).** Until 25 Dec 2026 these notes called the dots on some digits of f. 82v too irregular to use. They follow a rule: one dot = tens, two dots = hundreds, none = units or dot left out
(3 with a dot = 30 = ل, 6 with a dot = 60 = س, 2 with two dots = 200 = ر). The rule shows best in the copy of 1366 and is the one already seen in the sign cipher of the same book. `copy_1366.tsv` has the dots of both copies,
`check_1366.py` tests them (`counts_1366.txt`): 30 of 35 clear dots agree with the letter read in the copy of 1366, 16 of 21 in 2828; dealt out at random they agree 11.7 and 7.5 times on average, 22 and 16 at best in 10,000 (so in 2828 alone chance reaches the same score, rarely).
The dots were copied by the model that made the reading, knowing the rule; a second model copied them again without seeing the file (25 Dec 2026) and agreed on every clear dot.
One doubtful mark, on the 6 of ارجوحه in 1366, would count against the rule if it is a dot (30 of 36). They say which letter was meant where they stand; سخل has none in either copy.

## How it was found and read (24 Dec 2026)

- View 83 was flagged by the page screen of the BnF Arabic sweep. The abjad values with the zeros dropped were tried because other volumes of the sweep use them; words came at once.
- First reading made before any other copy was opened. Then compared with BL Or 3631 (15th c.) and Add MS 23487 (copied 20 Sha'ban 785 = 18 Oct 1383), and, while writing this up, with Add MS 18866
  (copied 10 Muharram 773 = 1371) and the edition of 2009.
- **Correction from Add MS 18866:** the first reading had "topped by a saddle" (واعلاها سرج). The digits are 6 1 7 3 1 ? 1 5 1 / 6 6 3 = ويعلق فيها سخل, "and hang in it a kid", which is what the 1371 copy has
  in letters. "Saddle" would be 6 2 3. A saddle fits the sense better (a practice horse), so a slip older than 1371 is possible; the reading keeps what is written.

## The other copies

| Word or phrase | Add MS 18866 (1371) | Add MS 23487 (1383) | Or 3631 (15th c.) | Edition 2009 |
|---|---|---|---|---|
| "a swing" (f. 82v) | blank in the line, digits 1 2 3 6 1 8 5 in the margin | digits | digits | [...] p. 288 |
| rest of the swing passage | in letters | in letters | in letters | in letters, p. 288 |
| "a loop" (f. 80v) | digits 4 1 2 7 9 | digits 4 1 2 7 | digits 4 1 2 7 | the figure 9731, p. 290 |
| "the loop" (f. 80v) | الاكد | الاكد | الاكد | الأكد p. 290 |
| "something heavy on his left until" (f. 80v) | digits | digits | digits | dots, p. 290 |
| "the swing" (f. 80v) | digits 1 3 1 2 3 1 2 3 6 8 5 | digits | digits | dots, p. 291 |

So the clear text of most of it was already in three medieval copies and in print. New here, as far as we know: the key set out, and the two swings, the loop (twice) and the weight read. At least one earlier reader of the copy of 1366 knew some of the values (next section).
Add MS 18866: digital images 0316 (swing) and 0319 (loop, weight; pencil folio 156). The edition was seen only as search extracts on Google Books.
"The loop" (الغرز, 1 3 1 2 7) stands in 2828 and in the copy of 1366; the three London copies have الاكد ("the firmer"), which would be 1 3 1 2 4, one digit different, so probably a misreading of the digits.
"And let him make" and "and mount" (ويعمل, ويركب) follow the 1371 copy since 25 Dec 2026; the first reading had واعمل and واركب, the same digits.
"And takes" (واخذ, 6 1 6 7) fits the digits; the other copies have واتسع, which would be 6 1 4 6 7, one digit longer.
Order: f. 80v speaks of the chapter on the swing as "above", but in 2828 the swing stands two leaves later (f. 82v); in the 1371 copy and the edition it comes first. The cause was not looked into.
Images of the other copies: Add MS 23487 0205 (swing) and 0207 (loop, weight).

## The copy of 1366 (added 25 Dec 2026)

Dublin, Chester Beatty Library, Ar 5655, 767 H / 1366, scribe 'Umar b. 'Abdallah b. 'Umar al-Shafi'i, probably Damascus (library record). Brice Dudout compared the digits and signs with it and reported on PR #3817 (25 Dec 2026, with Claude agents,
from 900-pixel images, no Arabist); the points below were then checked here on the library's full-size images 367-368 (swing) and 370-371 (loop, weight).

- It has the whole of both passages in digits, as 2828 does. 49 of the 50 words can be compared: 39 have the key's digits for our reading exactly. In five words it has 2 where 6 is needed (ويعلق, او, يقوم, ويعمل, ويركب) and in one 6 for 2 (سرجه).
- Four of the eight words corrected here are right there: فيها (the blot), the second فيها (its 5 badly formed), شخصا and اصل. A fifth, سرجه after موخر, is wrong in both copies in different ways: only its last digit in 2828, 6 6 3 5 there.
- **Common ancestor, probably.** The other three slips are in both copies: 4 5 1 for منها, 9 for the ض of الارض, 1 2 3 twice in "the swing" (the 1371 copy has that one too). In the swing passage 13 of its 14 dotted digits have the same dots in 2828, two of them
  wrong in the same way (باربع has its two dots on the wrong 2, اربع has one dot on the ر where two are needed). The two copies probably go back to one model, so the agreement is not independent evidence. It does show that the slips are older than 1366.
- سخل or سرج: 6 6 3 there too, without dots. But that copyist writes 6 6 3 5 for سرجه on image 370, and 2 for 6 five times, so 6 2 3, "saddle", stays possible for the original.
- واخذ or واتسع: not settled, the word is missing there.
- In clear, that copy has the right foot at the second place on f. 80v (اليمنى في ركابه), as the 1371 copy has.
- **Earlier readers.** Undated notes in other hands: letters ع ل ى over 7 3 1 (image 370), which is right; a small ا and ن over the 1 5 of فيها just before, values the digits can have but not the word;
  perhaps faint د and ه over the 4 5 of من (image 371); and in the margin of image 370, beside 8 1 1 9 3 4 6 6 6 2 3 5, what looks like في اصل دوس سرجه, which is right but for one word. Beside the swing (image 367) a note
  reads, it seems, هذه الحروف مقلوبه وغير منقوطه / وعلى ما وضع لا تقرا فانه ليس لها معنى: these letters are turned round and without dots, and as they are set down they are not to be read, for they have no meaning. So its writer took
  them for disguised writing. Whether the notes are by one hand or several was not looked into. Read by a model; not checked by an Arabist.

## Tests (`counts.txt`, `replay.tsv`)

- 195 digits, not counting the 32 closing 9s. 42 of 50 words are the key's output with nothing changed; 8 are corrected: a digit left out in شخصا, الارض, منها, اصل, a 9 for a 5 in فيها, a 9 for an 8 in الارض, 6 2 3 left out of "his saddle"
  after "the back" (f. 80v, line 2), a blotted digit in the first فيها, and 1 2 3 written twice in "the swing" (the 1371 copy has it twice as well).
- Outside check: 42 of the 50 words stand in letters in the 1371 copy, in the same place (`copy_1371.md`, column `c1371` of `words.tsv`). Its letters, put into digits with the key, match 2828 exactly in 33;
  of the other nine, seven are the slips marked above and two are other words (واتسع, الاكد). Until 25 Dec 2026 this line said 31 of 38: our own reading was compared there, and two words were wrongly counted as other wording. With the letters handed out to the nine digits at random, 10,000 times,
  the average is 0.11 words and the best is 6. The reading was corrected in one place with that copy, so the check is not blind for سخل and ويعلق; ويعمل and ويركب were taken from it too, but their digits are the same either way.
- The n-gram test (docs/_validate.py) does not apply: a digit stands for up to four letters, and the table is a known one.

## Reviews

- 24 Dec 2026, Claude (the model that made the reading): grade A for both passages; not independent.
- 25 Dec 2026, Brice Dudout, second maintainer, assisted by Claude (PR #3817; a model review, no Arabist): counts recomputed (50 words, 42 exact, 8 marked, 196 digits as the page was then divided); no approval and no grade. Asked for the wording of the 1371 copy (now `copy_1371.md`),
  for "left leg" to be kept in the translation of f. 80v (done), and for the second maintainer's review to be recorded (this line; no grade given).
- 25 Dec 2026, Brice Dudout again, with Claude agents (PR #3817, a model review, no Arabist): compared both ciphers with the copy of 1366. Checked here on larger images and taken into these notes; the rule of the dots and the note beside the swing were found in that check.
- 25 Dec 2026, a separate AI agent (claims review of both pages, with its own copy of the digits and dots of 1366): no difference in the digits. It found that the sign after 4 6 6 2 on f. 80v is a closing 9, not a 3; corrected
  here after looking at both copies again (the count of corrected words stays at eight).
- No person who reads Arabic has checked the reading.

## Already published?

Searched 24 Dec 2026: web searches in English and Arabic for the title with cipher, abjad and swing; Google Books search inside the edition (Dar Kanan, Damascus 2009, ed. Khalid Ahmad al-Mulla al-Suwaydi): the coded words are left
as dots or figures. BL, BnF and QDL descriptions say nothing of a cipher. Not on DECODE. Not seen: A. S. M. Lutful-Huq's edition and translation (thesis, London 1955), 'Abd al-'Aziz's edition (Cairo thesis, 1972; named by B. Dudout), Debbie Cox's notice (2002).

## Transcription doubts

- 5th digit of ويعلق فيها, a blot (f. 82v, digit line 2) - read: 8; checked: image, decode, transcription; overwritten, a stroke with a dark mass to its left; the sense and the 1371 copy want ف, and the 1366 copy has 8
- pale 7 at the end of digit line 3 (f. 82v) - read: cancelled; checked: image, decode; wiped, and the next line starts with 8 7 5
- last digits of الارض (f. 82v) - read: 9 9; checked: image, decode, transcription; ض should be 8, so a slip or the spelling with ظ; the 1366 copy has 9 9 too
- third digit of واخذ (f. 82v) - read: 6; checked: image, decode; open loop, a dot and specks above it (خ is 600, two dots); the London copies have واتسع, the 1366 copy leaves the word out
- the 2 of الغرز (f. 80v) - read: 2; checked: image, decode, transcription; written over an erasure, with a tail; the 1366 copy has 2
- the sign after 4 6 6 2 in line 2 of f. 80v - read: a closing 9; checked: image, decode, transcription; closed head, unlike the 3s on the page, and the 1366 copy has its closing 9 there; read as a 3 until 25 Dec 2026
- first digit of مغرز (f. 80v) - read: 4; checked: image, decode, transcription; the same digit in four other copies

## Remaining gaps

- the 8 words with a digit missing, wrong, blotted or written twice - blocker: no-key-material; slips of the scribe on the page, corrected and marked; seven of the words stand in letters in the copy of 1371

## Escalation

- [x] siblings: BL Add MS 18866, Add MS 23487 and Or 3631, and Chester Beatty Ar 5655 (1366) compared
- [x] clear-pages: the whole volume looked at; no key page
- [x] known-keys: the abjad table with the zeros dropped fits
- [x] print: the edition of 2009 searched; Lutful-Huq 1955 not seen
- [n/a] key-rebuild: the key is a known table with nothing to rebuild
- [x] retry: a second copy of all 227 digits was made blind by a separate AI agent on 24 Dec 2026: no real difference; every digit looked at again on the full-size image on 24 Dec 2026; one reading corrected

## Files

`words.tsv` (one row per word: digits, reading, what the 1371 copy has), `copy_1371.md` (the wording of the 1371 copy), `copy_1366.tsv` (the digits and dots of the 1366 copy beside those of 2828), `check_1366.py` (writes `counts_1366.txt`), `key.tsv`, `build.py` (writes `transcription.txt`, `decryption.txt`, `counts.txt`), `reading_82v.md`, `reading_80v.md`, `translation_82v.md`, `translation_80v.md`, `replay.py`.
