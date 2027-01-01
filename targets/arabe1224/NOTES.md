# BnF Arabe 1224, ff. 142r-241v: words in a sign alphabet in a western Arabic book of prayers and magic

Status: read in part (key recovered; every open piece blocked from outside)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

- Paris, Bibliotheque nationale de France, Arabe 1224 (Thevenot 210; Regius 691.6; Ancien fonds arabe 340), 243 ff., 155 x 110 mm, paper with
  anchor watermarks compared with the end of the 16th century; "Western script, probably of Morisco origin"; pieces "to which a magical value
  is given". The catalogue notice says nothing of a cipher. Gallica btv1b110011247 (from microfilm), one opening per view: the left page of
  view v is f. (v-7)r, the right page f. (v-8)v; checked on the pencil numbers 143, 224 and 241.
- Date and owner (added 23 Dec 2026): Vajda's typed notice (Gallica btv1b8452660d view 740) says 17th century, a Maghribi copy, from the library of G. Gaulmin, old number 234;
  the online notice has the late 16th-century watermark comparison and Thevenot 210. Not reconciled; the date followed here is Vajda's.
- Signs stand inside ordinary sentences for things a user might want kept back: ingredients, incense, victims, sura names, names of spirits, places
  where treasure lies, and the numbers of days and repetitions.

## Files
- `runs.tsv`: 171 runs, 636 signs, 36 shapes on 35 openings, copied by shape by an agent that was not given the readings (openings 140-252 all
  opened, every run seen twice; view 151 repeats 150 and 172 repeats 171). `signs.tsv` describes the shapes.
- `decode.py`, `key.tsv`: the key. `decrypt.txt`: the key's output. `words.txt`: that output cut into words with every correction marked, and
  the English; `words.py` refuses a word list that differs from the key's output, counts, and writes `reading.md`, `translation.md`, `validation.tsv`.
  `control.py` (scorer in `score.py`), `control.txt`: chance test.

## How the key was found (23 Dec 2026)
No key, gloss or decipherment stands in the volume. On views 248-249 the clear word "sura" stands before twelve names. Taken as names of suras they
gave most letters, and the names fall in the order of the Quran: Ya-Sin, al-Waqi'a, al-Hashr, al-Mulk, (Inna anzalnahu) al-Qadr, al-Zalzala,
Quraysh, al-Kafirun, al-Nasr, al-Ikhlas, al-Falaq, al-Nas. The incense list of view 223 and three ingredients on view 247 gave b, d, `ayn and d(ad); t(ah) and th
came from single words elsewhere. One sign stands for one letter; alif, l, y, d(ad) and m have two forms. The group PH I PH is a mark for the name of the person ("so-and-so").

## Result
145 cipher words in 97 passages, without the 16 name marks and the letters under the ingredients of f. 187v. 109 are the key's output as it
stands (75.2%); 21 of these are single letters used as numbers after "day" or "times" (z = 7, k = 20, y = 10). 25 words are corrected, 11 not
understood. 633 of the 636 signs have a value (48 of them make up the name marks).
13 of the 109 are names of spirits or places (Khandash, Jil'awan, Jahmiya'il, Khatantish, Sarus, Tadhqat, Tarumin, Ishbi'an): the key gives them, no dictionary can check them.
Kept as spelled and not counted as corrections: long vowels left out, the article written l- before a word with initial a, double letters written once,
d(ad) for z(ah) in "bones", final t for ta marbuta. "lban" is taken as frankincense (al-luban, double l written once); al-ban, the ben tree, is spelled the same.
The content: "write it on the shoulder-blade of a dog"; "pluck his hair, blacken his luck, crush his bones, split his skin, cut his liver"; against
fleas a stick of tamarisk smeared with hedgehog fat; incense of frankincense, aloes-wood, red sandalwood, sandarac and blue bdellium; treasure
places where a black cat, an owl, a hedgehog, a cow or a white cock is to be slaughtered; the sura list.

## Chance test (`control.txt`)
Values taken only from views 223 and 247-249, scored on the rest (139 runs, 108 once runs that continue on the next line are joined; 424 signs with a
value). 310 letters lie in common words, against a mean of 219 and a maximum of 274 over 2,000 shuffled keys; trigram score -2.752 against a mean of
-3.345 and a best of -2.877. No shuffle reached the key on
either measure. Whoever set the key had seen the other runs: the test shows the key is not chance, it is not a blind or frozen held-out test. All
the runs have now been read, so no untouched passage is left for one.

The repository's general test (`docs/_validate.py`, letter model of Mamluk-period prose) gives **underdetermined**: the reading scores -3.415 a
letter, above all 200 random keys (best -4.196) but just below keys fitted to shuffled text (-3.342). It neither confirms nor refutes; the text is
570 signs of drug names, names of spirits and single letters.

## Prior art (23 Dec 2026)
- DECODE: none of the 10,106 records lists the shelfmark. Repository, catalogue, leads, pull requests: no mention as a cipher.
- Web: nothing on the signs of this manuscript.
- Vajda's typed notice (view 740) read on the image: "signes cabalistiques" (ff. 105v-147v), "charmes et invocations" (ff. 169-243); no key, no reading.
- Not seen: A. Labarta's work on Morisco magic (*Libro de dichos maravillosos*) and on secret alphabets.
  So: no published reading found, not "first".
- No person who reads Arabic has checked the readings.

## Transcription doubts
- last sign of the run on view 150R line 4 - read: d; checked: image, decode; an ornament follows; the word looks like 'anzarut (sarcocolla): left unread
- PH I PH (16 places) - read: the person's name; checked: image, decode; stands where the clear text needs "so-and-so"
- C and W on view 190L line 6 - read: q, r; checked: image, decode; C is inserted below the line, the last letters are ordinary ones
- U (view 181L), Is (177L), SQ (213R) - read: no value given; checked: image, decode; once each, may be marks and not letters
- T with a blot (view 190R line 8) - read: 7; checked: image, decode; overwritten, counted as unread
- 8 (view 190R line 10) - read: 6; checked: image, decode; smeared; stands after "and day"

## Remaining gaps
- 25 words with a sign missing, added or exchanged - blocker: no-key-material; writer's spelling or slips, no second copy known
- 11 words not understood (views 150, 177, 183, 185, 187, 190, 213, 229) - blocker: no-key-material; no parallel text
- signs without a value, each seen once (U, Is, SQ) - blocker: too-short; one place each
- letters under fourteen ingredients of f. 187v (view 195, right page; one has two) - blocker: no-key-material; amounts perhaps, nothing says so

## Escalation
- [x] siblings: openings 140-252 all opened; Arabe 2357 (written up separately, PR #3378) has a different alphabet
- [x] clear-pages: no clear copy of a cipher passage found in the openings
- [x] known-keys: the key of Arabe 2357 is another alphabet; no other key at hand for this hand
- [x] print: web searched; Vajda read, no key or reading; Labarta not seen
- [x] key-rebuild: values for t(ah), th and d(ad) added from single words
- [x] retry: every run decoded again and cut into words
