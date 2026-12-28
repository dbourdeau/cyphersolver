# Princeton, Garrett 330H, ff. 157a and 2a: an owner's date written in dotted digits, 916 H (1510)

Status: read in part (28 Dec 2026). The note on f. 157a is read in full (6 of 6 words); on f. 2a the last letter of the second and last word is lost in a wormhole and the two before it are faint. Not checked by a person who reads Arabic.

Princeton University Library, Islamic Manuscripts, Garrett no. 330H: al-Khabisi's commentary on the *Kafiya* (al-Muwashshah), 159 leaves, copied on a Thursday in Dhu al-Qa'da 855 (25 November to 24 December 1451 by the usual tables; the catalogue has December 1451/January 1452) by Muhammad b. Ahmad al-Faqih al-Hanbali (colophon f. 156b).
Images: figgy ac40bcd3-36a9-4747-af52-6df7122c3a69, canvases counted from 0: f. 2a = 4, f. 157a = 314 (IIIF, full size 4821 x 7370 and 4420 x 7335). Record: <https://catalog.princeton.edu/catalog/9963570283506421>.

## What is there

- **f. 157a**, the leaf after the colophon, otherwise blank: a word in clear, then two lines of digits. The word is probably لكاتبه, "by its writer"; it has no dots.
- **f. 2a**, title page: a similar heading over an owner's note in clear by Ibrahim [...] al-Ansari al-Shafi'i ("في نوبة العبد الفقير الى الله تعالى ... ابراهيم ... الانصاري الشافعي عفا الله عنه ..."), then سنه, "year", and two short lines of digits. The word after Ibrahim is not read (the catalogue has "Ibrahim ibn [?] al-Ansari").
- The digits, the headings and the ink look like one hand on both pages (our judgement by eye). Then the digits are the owner's, 60 years after the copy, and not the copyist's.

## The cipher

Each letter is its abjad number without the zeros; no dot = units, one dot = tens, two dots = hundreds (`key.tsv`). It is the well-known "Indian pen" with dots: in words in BnF Arabe 2595 (`targets/qusuny1700/`), as a table in the text given to Ibn Wahshiyya.
The same notation, with known answers, stands in the Turkish riddles of Garrett 1178H, canvas 51 ("fire", "egg"; `research/garrett_ciphers_2026-12-28/`), pointed out by the parent session after this reading was made.
The dots are mostly right on f. 157a and mostly left out in the second word of f. 2a. A dot usually stands to the right of its digit or under it, sometimes to the left of a 6.

    f. 157a   2 4 1 2: 1. 6: | 6 1 2. 7. 2: | 3. | 2 6. 5. 4: 6. 4: 7. 3.   بتاريخ سابع رجب سنت ستعش
              6 4: 6. 7. 4. 1 1. 5                                          وتسعمايه
    f. 2a     6. 4: 7. 3: 4 6 / 7 4 1. 1. #                                 ستعش تسعماي[ه]

"Dated the seventh of Rajab, year sixteen and nine hundred"; "[year] sixteen, nine hundred". 7 Rajab 916 = 10 October 1510 (tabular calendar, Julian date; it can be a day off).
Spellings: سنت for سنة, تسعمايه for تسعمائة, and ستعش for ست عشر, both times without the r. We take ستعش for the spoken form of sixteen (general knowledge, not from a source).

## How it was read (28 Dec 2026)

1. The parent session noticed f. 157a while looking for tree script and proposed the dotted-abjad rule. The earlier sweep (`research/sweep_2026-11-15_arabic/part_A.md`) had seen ff. 1a-2a, 158b-159b at 1000 px and missed both.
2. The rule taken strictly, with every way of giving a dot to one neighbour or the other, two other letter orders and six orders of the dots, scored with the `ar-mamluk` and `ar-jahiz` models: no words in line 1.
3. Line 2 read as وتسعمايه, "and nine hundred", so the text was a date in words. سنت ستعش followed.
4. f. 2a, opened to look for the same hand, has digits under the clear word "year": 6 4 7 3 4 6 / 7 4 ... = ستعش تسعـ..., the same year.
5. Line 1 then gave سابع رجب and بتاريخ.

## Checks (`check.py`, output in `check_output.txt`)

- f. 157a: the digits of the reading match all 28 signs if the 6th is a 6, 27 if it is a 9. Digits and dots together match 23 of 28; the same dots dealt out at random never reach that in 50,000 tries. The five misses: 2 (t, dots left out), 7 (s, dot left out), 9 (b) and 12 (j), a dot too many (perhaps the letter's own dot; `targets/qusuny1700/NOTES.md` has the same for j), 20 (sh), one dot for two.
- Day and month, digits only, dots left aside: of 544 ways of writing one (32 spellings of the day, 17 of the month; not a full list of days, the 21st is missing), only "7 Rajab" fits the 7 digits without a miss; the next, "4 Rajab", has one wrong. The same 7 digits shuffled 300 times never fit any day and month.
- Year, digits only: of 800-1000, 916, with "sixteen" spelled as on f. 157a, is the only one that fits f. 2a without a miss, on its 8 clear digits alone too.
- f. 2a: the dots prove nothing (5 of 10; chance does as well).
- Two notes, one hand, one year; and the owner's date falls after the copy (855).
- Second copy of the digits, blind (a separate model agent, given only the crops and told not to interpret, 28 Dec 2026): f. 157a 27 of 28 digits equal; it saw the 6th sign as a 9. f. 2a: the 8 clear digits equal, the next two strokes "1, doubtful", then a hole.

## Prior art

Princeton's record: "some verses of poetry in Persian and some secret writing?"; "Signature of Ibrahim ibn [?] al-Ansari and an obliterated seal impression on fol. 2a"; no date for him. Digital Scriptorium DS2587: the same. Three web searches (28 Dec 2026): nothing on the digits.
P. K. Hitti's catalogue of the Garrett collection (1938), no. 380, was not seen (the scan at the Internet Archive is on loan only). Not on DECODE as far as the project's lists show; not a catalogue entry here.

**Fetching:** Princeton's image host is on the project's list of sites that ask bots to stay out (`research/COVERAGE.md`). About 20 single images and two manifests were fetched on 28 Dec 2026 before this was noticed; fetch no more by script without permission.

## Transcription doubts

- 6th sign (f. 157a, line 1) - read: 6; checked: image, decode, transcription; closed, filled head like a 9, and both a blind copy and the first look took it for a 9; it has two dots, and with 600 = kh the word is "dated"; no word comes from 9 (t, s, z emphatic)
- 4th sign (f. 157a, line 1) - read: 2; checked: image, decode, transcription; heavy clogged head, one notch, first taken for a 3; the blind copy has 2; its two dots are joined in a dash
- 18th sign (f. 157a, line 1) - read: 4 with two dots; checked: image, decode, transcription; a third dot at its right goes with the 6 before it
- first digit (f. 2a) - read: 6 with one dot; checked: image, decode, transcription; the dot may be dirt (without it the sign would be w, 6), but the word after "year" is the same "sixteen" as on f. 157a, which begins with s, 60
- 9th and 10th signs (f. 2a) - read: 1 1; checked: image, decode, transcription; faint strokes at two wormholes; the word is given by the clear digits before them and by f. 157a

## Remaining gaps

- the last letter of f. 2a, and the two faint ones before it - blocker: illegible; wormholes; the word is certain from f. 157a

## Escalation

- [x] siblings: ff. 1a, 2a and 156b-159b looked at; f. 2a has the second note
- [x] clear-pages: the owner's note and the colophon used; no decipherment
- [x] known-keys: the dotted abjad rule fits
- [x] print: catalogue records and web searched; Hitti 1938 not seen
- [n/a] key-rebuild: the key is a known table with nothing to rebuild
- [x] retry: every sign looked at again on enlarged images, and a blind second copy made

## Files

`transcription.txt` (with the word gaps), `signs_157a.txt` and `signs_2a.txt` (signs only, for counting), `key.tsv`, `decryption.txt`, `reading.txt`, `translation.txt`, `check.py`, `check_output.txt`, `replay.py`.
