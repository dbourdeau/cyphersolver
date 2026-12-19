# frankfurt1560 — cipher notes facing substitution alphabets, Frankfurt UB Ms. hebr. oct. 256, ff. 54v-55r

Status: in progress (attempted, open; not read 18 Dec 2026; next: letter-form sheet from the scribe's clear hand, re-transcribe, rerun keys.py)

Catalogue entry 3700. Scribe and owner of the volume: Eliezer ben Samuel Braunschweig of Worms (Roth-Prijs
inventory no. 264, pp. 175-181; parts dated 5313/1553 to 5327/1567; ff. 55v-57r, the Worms synagogue inscriptions,
copied Thursday 9 Tammuz 5319/1559). Ktiv note (record "פשטים (פרשת אלה הדברים)", Frank UB Oct. 256, read
18 Dec 2026 in Chrome): "בדף 54ב-55א: לוח לכתב סתר (א"ת ב"ש ועוד) ורשימות בכתב סתר מהשנים ש"ך ושכ"ד". No
reading is given there or in the Roth-Prijs inventory (which does not describe 55r at all).

## Images
- f. 54v: https://sammlungen.ub.uni-frankfurt.de/download/webcache/2000/1881812 (native IIIF 1640 px wide,
  `https://sammlungen.ub.uni-frankfurt.de/i3f/v20/1881812/full/full/0/default.jpg`)
- f. 55r: .../webcache/2000/1881813
- Crops in img/ (b1-b4 = the four blocks of 55r, c54_a/b = the tables).

## Log
- 18 Dec: fetched 54v and 55r (curl, no bot check). 54v transcribed (KEY.tsv): 11 tables, each pairing the fixed
  row א-כ with a rotation of ל-ת (the "albam" family: row 1 is albam proper, א=ל). Every rotation appears once.
  Margin labels read אב גד הו זח טי כל מנ סע פצ קר שת (letter pairs in order, i.e. the rows are numbered 1-11;
  rows 1, 6, 7 uncertain). The Ktiv "atbash" is loose: no row is atbash.
- 55r first transcription by a Sonnet subagent (transcription_raw.txt), checked against crops b2L, b3R, b4L.
- Dates: 9 Adar I 5320 = Tuesday 6 Feb 1560 Jul. (text "ביום ג׳ ט׳ אדר הראשון ש״ך" agrees); 22 Adar I 5320 =
  Monday 19 Feb 1560 Jul. (text "ביום א׳ ... ערב ... כ״ב אדר הראשון": Sunday evening, i.e. night of Monday);
  Rosh Hodesh Marheshvan 5324 = Sun 30 Tishri / Mon 1 Marheshvan = 17/18 Oct 1563 Jul. (text "בליל ?׳ ר״ח
  מרחשון שנת שכ״ד"; the day letter should be ב, Sonnet read ה).
- Ktiv read in Chrome (scripts get 403): note quoted above; no reading. Roth-Prijs inventory PDF (download/pdf/1551297,
  pp. 175-181) read: f. 55r not described.

## Key (f. 54v)
KEY.tsv. Eleven involutory tables: א ב ג ד ה ו ז ח ט י כ over ל מ נ ס ע פ צ ק ר ש ת rotated; the letter under א is,
row by row, ל צ ת פ ש ע ר ס נ ק מ (all 11 rotations). Row 1 is albam. No row is atbash despite Ktiv's "א"ת ב"ש".

## Text (f. 55r)
transcription.txt. Four blocks between brown dividers. Mostly plain Hebrew date notes:
- B1 "ביום ג׳ ט׳ אדר הראשון ש״ך לפ״ק ... היתה" + a grey line that does not read.
- B2 "וביום א׳ לעת ערב ... כ״ב אדר הראשון ש״ך לפ״ק" + two grey words [ע/ש]חרק [ו/ז]רשו: + one brown word.
- B3 two grey lines, none of it reads (perhaps opens with אדר שני; unconfirmed).
- B4 "בליל ב׳(?) ר״ח מרחשון שנת שכ״ד לפ״ק" + the same two grey words + the same brown word as B2.
All the dates agree with their weekdays (convertdate). The probable cipher material is about 61 letters
(ciphertext.txt, measured).

## Tests (all failed)
keys.py, tests.txt. Every table row; atbash, atbah, achas-beta both ways, aiq-bekar both ways, pair swap (the
labels), all Caesar shifts, each on reversed words too; progressive row use (110 start/step pairs); cribs (נולד,
בן, בת, אשתי, טבלה, נדה, נפטר, ונקבר, בשעה טובה, מזל טוב, common names) encrypted under every row; lexicon and
bigram scoring with letter alternatives expanded (random hits only). The only real word that turned up, row 2
giving מגדל for זרשו, does not go with its neighbour (row 2 gives ינגב for עחרק) and counts as chance.

## Reading
None. 0% of the cipher tokens read. The clear dates are read.
Reading the brown word as Yiddish געבאר[ן] ("born") would make B2 and B4 birth notices (Sunday night 22 Adar I
5320 = 18/19 Feb 1560; Sunday/Monday night, new moon of Marheshvan 5324 = 17/18 Oct 1563), with the two grey
words as the cipher. If so, the same two words in both could be a child's name given twice (after a death) or a
formula. This is a hypothesis only. The second Sonnet pass read the brown word differently.

## Remaining gaps
- All cipher words (B1 line 2, the B2/B4 pair, B3). Blocker: the cursive transcription is too uncertain to test
  against (ש/ע, ח/ה/ת, ד/ר, ו/ז/ן, נ/ג at most positions), and the two Sonnet passes disagree with each other and
  with the crops. Needs a reader of 16th-century Ashkenazi cursive, or the native-resolution image studied by
  someone who knows this scribe's letter forms (his book hand is on ff. 3-78 of the same volume).
- Brown word at the end of B2 and B4: געבאר[ן]? unconfirmed.
- The faint lower half of 55r (offset or ghost writing): not legible in the scan.

## Escalation
- Done: all 11 rows of the facing table, the classical Hebrew substitutions, progressive use, cribs, scoring.
- Not done (cheap, next): build a letter-form sheet from this scribe's own clear text on 55r and 55v-57r (the
  Worms inscriptions, copied by him in 1559) and re-transcribe the grey words letter by letter against it; then rerun
  keys.py. Check ff. 54r and 55v for further cipher lines (not fetched). Check the Brüll copy noted by Epstein
  (Worms community archive), which may not include 55r. Literature: Epstein, MGWJ 40 (1896) and Gedenkbuch
  Kaufmann (1900) p. 298 cite the volume; neither was checked for 55r.
- Assumption to revisit: that the cipher words use the facing table at all. Ktiv says "א"ת ב"ש ועוד"; the "ועוד"
  may cover a system not drawn on 54v.
