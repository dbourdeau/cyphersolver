# frankfurt256: dated cipher notes beside a Hebrew cipher table, Ms. hebr. oct. 256, ff. 54v-55r (catalogue 3700)

Status: read. 8 cipher words in three dated notes; 7 read with nothing supplied, 1 not read (short-text floor: 1 hole in 8 words).

## What it is

Frankfurt am Main, Universitätsbibliothek J. C. Senckenberg, Ms. hebr. oct. 256, a small Hebrew miscellany in six parts (Shimush Tehilim, the testament of R. Judah he-Hasid, lots, dream interpretation, arithmetic questions; ff. 54v-55r are among the "unidentified texts"). On f. 54v someone wrote out an eleven-row substitution table; on the facing f. 55r are three short notes, each a date in clear Hebrew followed by words written with overlines, and between them the two classic Hebrew letter swaps (אלבם and אתבש) written out for reference.

The cipher words, read with the f. 54v table and the keyword אליעזר (Eliezer), are a husband's private record of his wife's ritual immersion:

1. 9 Adar I 5320 (February 1560): "my wife was ‹…›" — the second word is not read.
2. Sunday toward evening, Adar I 5320: "she went to the house of immersion" (the mikveh).
3. The night of Thursday, 4 Marcheshvan 5324 (October 1563): "she went to the house of immersion".

Immersion closes the days of separation that Jewish law sets after menstruation, and it takes place after nightfall, which is why the second and third notes are dated to an evening and a night. The writer kept these dates, private family matters, in cipher, and keyed it with the name Eliezer, presumably his own. Who he was is not recorded in the catalogue record.

## The system and the key

The f. 54v table pairs the first eleven letters of the alphabet (א to כ) with the last eleven (ל to ת), in eleven rows, each shifted by a different amount and labelled in the margin by two letters (אב, גד, הו, זח, טי, כל, מנ, סע, פצ, קר, שת). A keyword letter selects the row whose label contains it, and in that row each letter is replaced by its partner, either way round, so the same table enciphers and deciphers (key.md). Final letter forms count as ordinary ones. This is the system Giambattista della Porta printed in Naples in 1563 for the Latin alphabet (eleven pairs of rows labelled AB, CD ...); here it is in Hebrew and in use by February 1560. No claim is made here about who devised it first.

The keyword is אליעזר, six letters, repeated across the words of a note and started afresh at each note. Checked against all 1,771,561 possible six-row keys (control.py): the four checkable cipher words (block1 word 1 and block2's three words; block4 repeats block2) all decode to common Hebrew words for one key only, the name Eliezer; 3 keys give three such words, 2,874 give two.

The two 1560 notes are dated in clear in the same hand; the third, of 1563, repeats the same three cipher words as the second. Weekday checks: 9 Adar I 5320 fell on a Tuesday (16 February 1560 Gregorian), so the weekday letter of note 1 is read ג׳; 4 Marcheshvan 5324 fell on a Thursday (31 October 1563), matching "the night of Thursday".

## Transcription doubts

- block1 word 2, letters 2 and 3 (f. 55r line 2) - read: not read (ש ‹? ?› נ); checked: image, decode, transcription; crossed by the long descender of the final nun of הראשון in the line above; the forms ל/פ/ע and ק/ח are all possible, giving גאדה, גודה or גולה; none is taken.
- block2/block4 word 3, letter 4 (lines 4 and 8) - read: פ; checked: image (2x), decode, transcription; the Ashkenazi curled pe with an inner hook, the same in both notes; a bet there would give "הטברלה", not a word.
- the weekday letter of note 1 - read: ג׳ (Tuesday); checked: image, decode, transcription; calendar; a tall letter with a flag, ג or ד; the calendar settles it.
- the day of the month in note 2 - read: not read; checked: image, decode, transcription; a cluster of letters after "לעת ערב"; Sundays of Adar I 5320 were the 7th, 14th, 21st and 28th.

## Remaining gaps

- block1 word 2 - blocker: illegible; two letters crossed by a descender at the image's resolution (2000 px); a closer look at the leaf could settle them.
- the writer's identity - blocker: no-key-material; the keyword gives the name Eliezer, but the catalogue record names no writer or owner.

## Escalation

- [x] siblings: the f. 54v table and the reference rows on f. 55r read; no other cipher in the volume's other parts was seen in the images checked.
- [x] clear-pages: the clear dates on f. 55r frame each cipher passage and are consistent with the calendar.
- [x] known-keys: the table on f. 54v is the key; the אלבם and אתבש rows on f. 55r do not give the text.
- [x] print: the library record; the printed Röth-Prijs catalogue not seen (PRIOR_ART.md).
- [x] key-rebuild: not needed; every legible letter decodes.
- [x] retry: block1 word 2 retried on the enlarged image; two letters stay open.

## Checks

- `python3 targets/frankfurt256/decode.py` (writes decryption.txt); `python3 docs/_replay.py frankfurt256 --check`
- `python3 targets/frankfurt256/control.py` (needs `pip install wordfreq`; about 10 s)

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) found the table, the keyword and the reading. Anthropic Claude Opus 5.5 checked the table rows and the cipher words on the images, checked the dates against the calendar, ran the exhaustive key control and wrote this folder.
