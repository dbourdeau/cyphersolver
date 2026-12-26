# The Musayyar: a court code credited to al-Qadi al-Fadil, BnF Arabe 2676, ff. 73r-74r

Status: explained. Not an unread message: a guide to a code, with a sample letter, a word list, an alphabet and dummy signs. The rule for the short forms was worked out here. 12 of 30 written groups in the sample letter, and its drawn signs, stay unexplained. No reader of Arabic has checked the readings.

## Source

Bibliotheque nationale de France, Arabe 2676, ff. 73r-74r (Gallica btv1b52517570v, views 163-165). Seen at 1500 px wide, with doubtful groups enlarged.
Vajda's typed notice (btv1b84701114, view 671): 17th c., 126 ff., an enlarged version of the book in Arabe 2675 part 1, Egyptian copy, an owner's mark dated 1062/1652. It does not mention the code.
Found by the project's sweep of BnF Arabic manuscripts, 24 December 2026.

## What the three pages hold

1. End of the previous section, then the red heading: "A script known as al-m-s-y-r and its tarjama. It is the one arranged by al-Qadi al-Fadil, God Most High have mercy on him." The vowels of the name are not sure: al-Musayyar or al-Masir.
2. A sample letter (ff. 73r-73v): clear words with groups of code after, under or between them.
3. "Another section, belonging to the Musayyar" (f. 73v): a word list, each word with its short form or drawing below. It runs on to the head of f. 74r, where the short forms were copied in line with the words.
4. A framed table (f. 74r): "Extras between the words, as you see" (dummy signs), then a sign for each letter.

## How it works

- A word is cut to two or three of its own letters: first + last (خلص > خص), the last two (الفرنج > نج) or the first two (العرب > عر). The article usually goes. A few forms take three letters (صحب, معه), change the order (فخه) or keep a letter of the article (لر).
- City, castle, wall and gates are drawn.
- In the sample letter the short forms mostly follow the clear words in the same order: العسكر جميعه > سر عه; وينهبوا مالهم وبايع > هب مهم بع; ليستنجد عليهم > نجسد علم; الكريم واحسانه > كمر سنه.
- The words keep their order; inside a group letters can be rearranged (نجسد, وع, كمر). Two counted matches stand out of word order: قل (second, though قال comes first) and مر (before سر).
- One form can fit several words (هر for هرب and for الظاهر), so it works as a shorthand between people who know the subject, not as a code that can always be undone.
- No word of the sample letter was seen in the table's alphabet.

Test (`chance.py`, `chance.log`): letters compared without dots.
Word list: 19 of 21 written short forms are made of letters of their word (20 if the undotted form under خوارج is خو, not حى); shuffled pairs give 2.2 on average, 10 at most in 20,000 shuffles.
Sample letter: 18 of 30 groups fit a clear word in the same stretch (16 with the second reading's shapes, so 12 or 14 unexplained); shuffled 8.4 on average, 16 at most (7.8 and 15). The stretches (`stretches.py`) hold every clear word of the letter once; both tests use them.
With no choice of stretches, only the group's own line and the lines before and after: again 18 (16); shuffled 9.7 on average, 17 at most (9.0 and 16; 16 or more in 6 of 20,000). There حد fits احد and صا fits nothing.
صا counts through الارض, though it stands under الله: probably a chance fit.
Corrected 25 Dec 2026 after B. Dudout's review of PR #3647: the first count (17) left out the clear words of f. 73r lines 10-11 and بعد تقبيل الارض, الى المكان الفلاني وهو.
The 30 count the half-drawn لكن group and leave out رب, which may be a clear word.
Limits: the stretches were set by place on the page, but after the readings were made; the test shows that the rule is real, not that each pair is right.

## The 12 unexplained groups, second attempt (24 Dec 2026, rerun 25 Dec; no result)

Groups: لايد سعد طعس لكن حد طهم صهر عاكع بسم قاسد لعل هى. `unexplained.py`, `unexplained.log`: with strict shapes none fits its own stretch (that is how they were picked); with shapes merged that a copyist confuses, 3 of 12 do (random deals 3.1 on average). Chance level.
Looked at again on crops about 1.2 times sharper (the image server gives half of the full size at most): no reading changed. حد and صهر seem to begin with the same tailed loop. لايد could be the clear words لا بد ("must"), as the struck start of the next line may be; not counted.
The book around the code: views 160-162 and 166-168 hold other scripts. Views 240-245 (ff. 111v-114r) are a chapter on breaking ciphers by letter counts that cites al-Kindi; no mention of this code on those pages (read quickly at small size).
Guess, not shown: some groups encode words that the page does not give in clear, such as the sultan's speech.

The clear miss in the list is al-Khwarazmiyya with "the Tatars" under it: a code name, or an entry whose short form was lost. The form سد on f. 74r has no word.

## Date and author

The page names al-Qadi al-Fadil (1135-1200, dates from the BSB catalogue), Saladin's secretary. The list names Khwarazmians and Tatars, enemies of the 1220s and after, so at least that part looks later than him. "Our lord the sultan al-Malik al-Zahir" may be Baybars (reigned 658-676 AH, 1260-77; Casanova 1921, pp. 38-41, for the same title in a related book) or al-Zahir Ghazi of Aleppo (d. 1216), Saladin's son. Not settled. The historical background was not checked against a source beyond these.

## Prior publication: not found in what was checked (24 Dec 2026)

- P. Casanova, "Alphabets magiques arabes", Journal asiatique 1921, pp. 37-55, read whole: uses this manuscript for ff. 1v, 3r, 4r, 5v, 6r-v, 30v and 92r; nothing on ff. 73-74 or al-Qadi al-Fadil. Second article, 1922, pp. 250-262: half read, the rest searched in machine text; nothing.
- Vajda's notice and the BnF record: no mention.
- M. Mrayati and others, on Arabic cryptology: vol. 1 names al-Qadi al-Fadil only in a table of secretaries (p. 80) and says (p. 197) that they found no code cipher in the scholars they studied; vol. 2 searched in machine text, only palindromes.
- Al-Qalqashandi, Subh al-a'sha, whole text searched (OpenITI): no such list, no code of al-Qadi al-Fadil.
- About ten web searches in English, French and Arabic.
- Not seen: later volumes of Mrayati; Bosworth 1963; al-Kadi 1992; two articles by A. D'Ottone (2020, 2025); Ullmann 1972; other catalogues.

Other copies of the book: Arabe 2675 (1596), views 26-49 looked at on contact sheets, no code list; Princeton Garrett 52B (18th c.) breaks off before the place where it would stand.

## Transcription doubts

- مل/قل (f. 73r line 9) - read: قل for قال; checked: image, decode; undotted loop, the second reader saw مل. Kept as doubtful; the test is given both ways.
- هر/هد (f. 73v, under هرب) - read: هر; checked: image, decode; f. 74r has هب for the same word.
- قتل/قبل, شبك/مسك, كابر/كاسر, قيد (f. 73v, words of the list) - read: as in key_words.tsv; checked: image; undotted or with one tooth too many, left as M.
- مت (f. 74r, for مات) - read: مت; checked: image, decode; written مب with one dot below, dots ignored in the test.
- حى (f. 73v, under خوارج) - read: حى, first read خو; checked: image; undotted. Enlarged 25 Dec 2026: the tail curls up at the end like the final ya of صى and سى on the same page, the waw of خوارج goes straight down. The second reading and B. Dudout (PR #3647) also lean to حى. Counted both ways; for a reader of Arabic.
- كمر (f. 73v line 8) - read: كمر for الكريم; checked: image; the last letter could be a final nun, left as doubtful.
- تال (f. 73v line 6) - read: تال for تعالى; checked: image; the second reader saw two teeth.
- لتجد (f. 73r line 1), الاول (line 11) - read: so; checked: image; sense only.
- لعل, سعد, طعس, طهم, صهر, عاكع, بسم, قاسد, هى, حد, لايد, لكن (half drawn), and رب (perhaps a clear word) - read: shapes only; checked: image; no word fits.

## Remaining gaps

- 12 written groups and the drawn signs of the sample letter - blocker: no-key-material; they are not in the word list, and no second copy with the code is known
- the name of the script, al-Musayyar or al-Masir - blocker: no-key-material; vowels not written clearly

## Escalation

- [x] siblings: Arabe 2675 (views 26-49 only, contact sheets) and Princeton Garrett 52B (breaks off before the place), code not found
- [x] clear-pages: the clear words stand on the same pages
- [x] known-keys: the word list and alphabet on the page; the alphabet compared with al-Jildaki's cipher signs in the sweep, no fit
- [x] print: see Prior publication
- [n/a] key-rebuild: the key is on the page
- [x] retry: every group of the letter compared with the words of its stretch (chance.log); the 12 left over tried again with looser shapes (unexplained.log)

## Files

`transcription.txt`, `translation.md`, `key_words.tsv`, `key_letters.tsv`, `codes_letter.txt` (the 30 written groups), `stretches.py` (the clear words, for both tests), `chance.py` and `chance.log`, `reader1.md` (first reading, saved before the comparison), `unexplained.py` and its log, `reader2.md` (second, separate reading by the same model, Claude Opus 5.6).
