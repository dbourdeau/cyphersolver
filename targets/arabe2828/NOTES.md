# BnF Arabe 2828, ff. 80v and 82v: the riding secret in digits, in al-Aqsara'i's war manual

Status: read in part (42 of 50 cipher words, 84%, are given by the table; the other 8 are slips of the scribe, corrected and marked, and count as holes). No word is left without a reading. Not checked by a reader of Arabic.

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
So a digit leaves two to four letters open. On f. 82v a 9 also closes a word (29 of the 31 words); on f. 80v it does so twice (after مغرز and على). The copy of 1371 has the same 9 after مغرز.
The same undotted table stands on a page of BnF Arabe 2702 (`targets/qusuny1700/`), and the abjad values are common knowledge; nothing was recovered. On f. 82v some digits carry dots, too
irregularly to use (the ف of جهه-type words has none, a 2 for ب has two); they are not copied. On f. 80v the 5 is written with a loop like a small ه.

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

So the clear text of most of it was already in three medieval copies and in print. New here: the key named, the two swings, the loop (twice) and the weight read, and the reading of 2828.
Add MS 18866: digital images 0316 (swing) and 0319 (loop, weight; pencil folio 156). The edition was seen only as search extracts on Google Books.
"The loop" (الغرز, 1 3 1 2 7) stands only in 2828; the other copies have الاكد ("the firmer"), which would be 1 3 1 2 4, one digit different, so one of the two is probably a misreading of the other.
"And let him make" and "and mount" (ويعمل, ويركب) follow the 1371 copy since 25 Dec 2026; the first reading had واعمل and واركب, the same digits.
"And takes" (واخذ, 6 1 6 7) fits the digits; the other copies have واتسع, which would be 6 1 4 6 7, one digit longer.
Order: f. 80v speaks of the chapter on the swing as "above", but in 2828 the swing stands two leaves later (f. 82v); in the 1371 copy and the edition it comes first. The cause was not looked into.
Images of the other copies: Add MS 23487 0205 (swing) and 0207 (loop, weight).

## Tests (`counts.txt`, `replay.tsv`)

- 196 digits, not counting the 31 closing 9s. 42 of 50 words are the key's output with nothing changed; 8 are corrected: a digit left out in شخصا, الارض, منها, اصل, a 9 for a 5 in فيها, a 9 for an 8 in الارض, one 6 2 written once for
  "back" and "saddle", a blotted digit in the first فيها, and 1 2 3 written twice in "the swing" (the 1371 copy has it twice as well).
- Outside check: 42 of the 50 words stand in letters in the 1371 copy, in the same place (`copy_1371.md`, column `c1371` of `words.tsv`). Its letters, put into digits with the key, match 2828 exactly in 33;
  of the other nine, seven are the slips marked above and two are other words (واتسع, الاكد). Until 25 Dec 2026 this line said 31 of 38: our own reading was compared there, and two words were wrongly counted as other wording. With the letters handed out to the nine digits at random, 10,000 times,
  the average is 0.11 words and the best is 6. The reading was corrected in one place with that copy, so the check is not blind for سخل and ويعلق; ويعمل and ويركب were taken from it too, but their digits are the same either way.
- The n-gram test (docs/_validate.py) does not apply: a digit stands for up to four letters, and the table is a known one.

## Reviews

- 24 Dec 2026, Claude (the model that made the reading): grade A for both passages; not independent.
- 25 Dec 2026, Brice Dudout, second maintainer, assisted by Claude (PR #3817; a model review, no Arabist): counts recomputed (50 words, 42 exact, 8 marked, 196 digits); no approval and no grade. Asked for the wording of the 1371 copy (now `copy_1371.md`),
  for "left leg" to be kept in the translation of f. 80v (done), and for the second maintainer's review to be recorded (this line; he gave no grade).
- No person who reads Arabic has checked the reading.

## Already published?

Searched 24 Dec 2026: web searches in English and Arabic for the title with cipher, abjad and swing; Google Books search inside the edition (Dar Kanan, Damascus 2009, ed. Khalid Ahmad al-Mulla al-Suwaydi): the coded words are left
as dots or figures. BL, BnF and QDL descriptions say nothing of a cipher. Not on DECODE. Not seen: A. S. M. Lutful-Huq's edition and translation (thesis, London 1955), Debbie Cox's study, the Chester Beatty copy (Ar 5655, dated 1366).

## Transcription doubts

- 5th digit of ويعلق فيها, a blot (f. 82v, digit line 2) - read: 8; checked: image, decode, transcription; overwritten, a stroke with a dark mass to its left; the sense and the 1371 copy want ف
- pale 7 at the end of digit line 3 (f. 82v) - read: cancelled; checked: image, decode; wiped, and the next line starts with 8 7 5
- last digits of الارض (f. 82v) - read: 9 9; checked: image, decode, transcription; ض should be 8, so a slip or the spelling with ظ
- third digit of واخذ (f. 82v) - read: 6; checked: image, decode; open loop, specks above it; the other copies have واتسع
- the 2 of الغرز (f. 80v) - read: 2; checked: image, decode, transcription; written over an erasure, with a tail
- the 3 of the first سرجه after موخر (f. 80v) - read: 3; checked: image, decode, transcription; closed head, unlike the other 3s
- first digit of مغرز (f. 80v) - read: 4; checked: image, decode, transcription; the same digit in three other copies

## Remaining gaps

- the 8 words with a digit missing, wrong, blotted or written twice - blocker: no-key-material; slips of the scribe on the page, corrected and marked; seven of the words stand in letters in the copy of 1371

## Escalation

- [x] siblings: BL Add MS 18866, Add MS 23487 and Or 3631 compared; the Chester Beatty copy not opened
- [x] clear-pages: the whole volume looked at; no key page
- [x] known-keys: the abjad table with the zeros dropped fits
- [x] print: the edition of 2009 searched; Lutful-Huq 1955 not seen
- [n/a] key-rebuild: the key is a known table with nothing to rebuild
- [x] retry: a second copy of all 227 digits was made blind by a separate AI agent on 24 Dec 2026: no real difference; every digit looked at again on the full-size image on 24 Dec 2026; one reading corrected

## Files

`words.tsv` (one row per word: digits, reading, what the 1371 copy has), `copy_1371.md` (the wording of the 1371 copy), `key.tsv`, `build.py` (writes `transcription.txt`, `decryption.txt`, `counts.txt`), `reading_82v.md`, `reading_80v.md`, `translation_82v.md`, `translation_80v.md`, `replay.py`.
