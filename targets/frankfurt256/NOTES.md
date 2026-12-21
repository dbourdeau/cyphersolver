# frankfurt256: dated cipher notes beside a Hebrew cipher table, Ms. hebr. oct. 256, ff. 54v-55r (catalogue 3700)

Status: read. 8 cipher words in three dated notes; 7 read with nothing supplied, 1 not read (short-text floor: 1 hole in 8 words).

## What it is

Frankfurt am Main, Universitätsbibliothek J. C. Senckenberg, Ms. hebr. oct. 256, a small Hebrew miscellany in six parts (Shimush Tehilim, the testament of R. Judah he-Hasid, lots, dream interpretation, arithmetic questions; ff. 54v-55r are among the "unidentified texts"). On f. 54v someone wrote out an eleven-row substitution table; on the facing f. 55r are three short notes, each a date in clear Hebrew followed by words written with overlines, and between them the two classic Hebrew letter swaps (אלבם and אתבש) written out for reference.

The cipher words, read with the f. 54v table and the keyword אליעזר (Eliezer), are a husband's private record of his wife's ritual immersion:

1. Tuesday 9 Adar I 5320 (6 February 1560, Julian): "my wife was ‹…›" — the second word is not read.
2. Sunday toward evening, that is the night of Monday, 2[8 or 9] Adar I 5320 (25 or 26 February 1560, Julian): "she went to the house of immersion" (the mikveh).
3. The night of Thursday, 4 Marcheshvan 5324 (21 October 1563, Julian): "she went to the house of immersion".

Dates are given in the Julian calendar, the one in use in German lands before 1582; the proleptic Gregorian dates are ten days later (16 February 1560, 6 or 7 March 1560, 31 October 1563).

Immersion closes the days of separation that Jewish law sets after menstruation, and it takes place after nightfall, which is why the second and third notes are dated to an evening and a night. The writer kept these dates, private family matters, in cipher, and keyed it with the name Eliezer. The first paragraph on the facing page, f. 55v, looks like the same hand. It mentions Worms (ווירמיישא), carries a date in Tammuz [5]319 (summer 1559, eight months before the first note) and is signed "הקטן אליעזר בן שמואל ז״ל", "the humble Eliezer son of Samuel, of blessed memory" (i.e. son of the late Samuel). So the writer was very probably Eliezer ben Samuel, and the keyword is his own name. D. Bourdeau pointed to this line in his review of this PR; we checked it on the 2000 px image at full size. Lucia Raspe (Journal of Jewish Studies 67, 2016, p. 236 n. 45) cites ff. 55v-57r of this volume in an article on Worms local tradition; we have not seen the note (PRIOR_ART.md), so we say nothing here about what those leaves copy.

## The system and the key

The f. 54v table pairs the first eleven letters of the alphabet (א to כ) with the last eleven (ל to ת), in eleven rows, each shifted by a different amount and labelled in the margin by two letters (אב, גד, הו, זח, טי, כל, מנ, סע, פצ, קר, שת). A keyword letter selects the row whose label contains it, and in that row each letter is replaced by its partner, either way round, so the same table enciphers and deciphers (key.md). Final letter forms count as ordinary ones. This is the system Giambattista della Porta printed in Naples in 1563 for the Latin alphabet (eleven pairs of rows labelled AB, CD ...); here it is in Hebrew and in use by February 1560. No claim is made here about who devised it first.

The keyword is אליעזר, six letters, repeated across the words of a note and started afresh at each note. Checked against all 1,771,561 possible six-row keys (control.py): the four checkable cipher words (block1 word 1 and block2's three words; block4 repeats block2) all decode to common Hebrew words for one key only, the name Eliezer; 3 keys give three such words, 2,874 give two.

The two 1560 notes are dated in clear in the same hand; the third, of 1563, repeats the same three cipher words as the second. Weekday checks: 9 Adar I 5320 fell on a Tuesday (6 February 1560 Julian, 16 February proleptic Gregorian), so the weekday letter of note 1 is read ג׳; 28 Adar I 5320 was a Sunday (25 February 1560 Julian), and the night after it, which Jewish reckoning counts as Monday 29 Adar I, matches note 2's "Sunday toward evening, that is the night of Monday"; 4 Marcheshvan 5324 fell on a Thursday (21 October 1563 Julian, 31 October Gregorian), matching "the night of Thursday".

## Transcription doubts

- block1 word 2, letters 2 and 3 (f. 55r line 2) - read: not read (ש ‹? ?› נ); checked: image, decode, transcription; crossed by the long descender of the final nun of הראשון in the line above; the forms ל/פ/ע and ק/ח are all possible, giving גאדה, גודה or גולה; none is taken.
- block2/block4 word 3, letter 4 (lines 4 and 8) - read: פ; checked: image (2x), decode, transcription; the Ashkenazi curled pe with an inner hook, the same in both notes; a bet there would give "הטברלה", not a word.
- the weekday letter of note 1 - read: ג׳ (Tuesday); checked: image, decode, transcription; calendar; a tall letter with a flag, ג or ד; the calendar settles it.
- the day of the month in note 2 (f. 55r line 3) - read: דהיינו ליל ב׳ כ״‹ח/ט› ("that is, the night of Monday, 2[8/9]"); checked: image (full size), decode (clear text, nothing to decode), calendar; the numeral starts with כ; its second letter is ח or ט and is not settled at 2000 px; ליל is read with less certainty than the rest; 28 Adar I was the only Sunday that fits, and the night after it is 29 Adar I, so both readings fit the calendar. D. Bourdeau suggested כ״ח in review.
- the signature on f. 55v, paragraph 1, last line - read: הקטן אליעזר בן שמואל ז״ל; checked: image (full size), decode (clear text, nothing to decode); pointer: D. Bourdeau's review. The date in that paragraph is read as Tammuz [5]319; its day and weekday letters are not settled.

## Remaining gaps

- block1 word 2 - blocker: illegible; two letters crossed by a descender at the image's resolution (2000 px); a closer look at the leaf could settle them.

## Escalation

- [x] siblings: the f. 54v table and the reference rows on f. 55r read; no other cipher in the volume's other parts was seen in the images checked.
- [x] clear-pages: the clear dates on f. 55r frame each cipher passage and are consistent with the calendar.
- [x] known-keys: the table on f. 54v is the key; the אלבם and אתבש rows on f. 55r do not give the text.
- [x] print: the library record and its literature list (Raspe 2016 and 2006); the Raspe studies and the printed Röth-Prijs catalogue not seen (PRIOR_ART.md).
- [x] key-rebuild: not needed; every legible letter decodes.
- [x] retry: block1 word 2 retried on the enlarged image; two letters stay open.

## Checks

- `python3 targets/frankfurt256/decode.py` (writes decryption.txt); `python3 docs/_replay.py frankfurt256 --check`
- `python3 targets/frankfurt256/control.py` (needs `pip install wordfreq`; about 10 s)

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) found the table, the keyword and the reading. Anthropic Claude Opus 5.5 checked the table rows and the cipher words on the images, checked the dates against the calendar, ran the exhaustive key control and wrote this folder. Daniel Bourdeau (review of this PR, 21 December 2026) pointed to the Raspe literature, the signature on f. 55v, the Julian dates and the day of note 2.
