# Penn LJS 441, al-Jildaki, Kitab al-Misbah: words written in numerals (copied AH 970 / 1562, Aleppo)

Status: read (23 Dec 2026; 97 of 99 coded words: 93 in the digit code, four in the second alphabet; one probable word and one illegible one are holes; no review by an Arabic reader)

Images: OPenn, LJS 441 (public domain, plain curl). PDF page p of the Internet Archive copy is OPenn image p-1.

## The code
- A word is spelled out in Arabic-Indic digits, one digit per letter, by the ordinary letter values (alif 1, ba 2 ... ghayn 1000).
- The power of ten is drawn as loops at the foot of the digit: none = units, one = tens, two = hundreds, three = 1000.
- So 1, 3 with a loop opens most groups: alif, lam, the article.
- The code's 5 is itself drawn like a B; that body is not a loop. (The plain oval 5 is used for ordinary numbers.) The loops of 7 and 8 sit at the ends of the arms.
- Key: `key.tsv`; script: `decode.py`; digits as copied: `groups.tsv`; output: `reading.tsv`; the words in their sentences: `reading.md`, `translation_en.md`.

## Result
- 93 words, 525 digits, 60 different groups, on 27 pages. All decode to Arabic words that fit their sentences (one after a one-loop correction, f. 33v).
- Ff. 32v-33r give nine animal keys with their planets: hair (Saturn), horns and hooves (Jupiter), galls (Mars), feathers (the Sun), blood (Venus), milk (Mercury), brain (the Moon), eggs (Mercury), urine (the Moon).
- Metals and minerals: lead (al-usrub), tin, copper, iron, gold, silver, mercury, natron, sal ammoniac, alum, realgar, orpiment, magnesia, kharsini.
- Cover names stay cover names under the code: the slave and the runaway (mercury), the eagle (sal ammoniac), the scorpion (sulphur).
- Not only substances. F. 33v hides the name Ibn Sab'in; f. 66r "it acts on copper with a good effect" (fi'lan hasanan); f. 85r "it makes gold like wax", "the elixir".
- F. 75v: the juice of the white bryony (roots, fruit and leaves; named in clear on the page) "congeals the runaway, hardens the two leads and cleans them both".

## Checks
- Glosses in the manuscript itself give the plain word beside many groups on ff. 17v-21r, 75v and 85r; they give the same word wherever they were legible; the verb prefix is y- for t- in the note of f. 85r and unclear in that of f. 75v. They were also used while the key was being worked out, so they are not a fully separate test. For that reason the method is `key recovered based on adjacent plaintext` (23 Dec 2026, on Brice Dudout's review; before that `read after matching with key from external sources`).
- Another manuscript, 23 Dec 2026 (`paris2615.tsv`): BnF Arabe 2615 (AH 973 / 1566, ark btv1b100375897, by openapi.bnf.fr) has the same code. Two model readers of this project's Arabic sweep
  copied its signs from all pages without the key and without LJS 441. Matched in order, 86 of our 93 words are there with every letter the same. That hand writes hundreds with a separate sign, not two loops,
  so it also bears on our loop counts: 88 of 90 hundreds letters agree. The slip in "hair" on f. 33v is right in Paris (three hundreds). Not a human check.
- The seven that differ: f. 17v *al-ḍilāf* / Paris *al-aḍlāf*; f. 20v *al-buyūḍ* / *al-bayḍ* (both "eggs"); one mark each in *qiththāʾ* (f. 61r, where the lithograph agrees with us) and *zahra* (f. 74v); a blotted sign in *al-zirnīkh* (f. 86r);
  and two real differences: f. 65v has "scorpion" where Paris has "eagle", f. 86r has "eagle" where Paris has "scorpion". BnF Arabe 6560 (AH 978 / 1570-71, second part only) sides with Paris both times. Our reading gives what LJS 441 writes.
- Paris codes a few words that LJS 441 does not: "their hooves" (LJS 441 f. 18r) and "the scorpion" (f. 80v) are in clear here, and a clause with "galls" is skipped on f. 18r. "Saturn" (Paris view 79) and "the ʿalam or the scorpion" (view 85) were not looked up in LJS 441.
- 52 of the 60 different groups are in a word list from the Mamluk-period corpora in `lang/` and `ar-classical-poetry` (pre-Islamic to 1517); random keys give 3.8 on average, 20 at most (500 keys). The rest include two names and technical words. On the four Mamluk-period texts alone, without the verse: 32 of 60, random keys 1.5 on average, 11 at most (both rerun 23 Dec 2026 with `decode.py <corpus folder>`). No corpus file is in git (`lang/corpora/` is ignored): `python -m lang.corpora <id>` fetches the four, `python -m lang.build_ar_poetry` builds the verse.
- Second copy, 23 Dec 2026 (`second_copy.tsv`): a separate model session copied all 62 coded lines from image strips without seeing `groups.tsv`. It agrees on 515 of the 519 digits visible in its strips (six more were cut off by the strip), once the B-shaped body of the 5 is not counted as a loop. Not a human check. In ten strips the early reader's letters were visible.
- Blind copy by Brice Dudout, 23 Dec 2026 (PR #3326): a separate AI agent copied the red digits of ff. 17v, 33r, 60v, 65r and 86v from 1,500 px images without our files. The figures agree almost everywhere (one 1 fewer in *al-qayimayn*, f. 60v; the end of the "brain" group on f. 33r unclear to it). The number of loops differed on several flat two-loop signs, which it could not separate at that size: the loop counts are not independently confirmed there. He graded the first text B. No Arabist.
- Our own reviewer's finding (AI agent, 23 Dec 2026, grade A; replaced in `profile.json` by Dudout's block): the coded words are single words inside clear Arabic sentences; each fits its sentence in grammar and sense, and the English follows. Three groups on f. 33r compared with the image: they agree. One word needs a one-loop correction (f. 33v), one in a faded note is unread. The two lines in the second alphabet were not read or counted then. No Arabist has checked it.
- Corrections made after the second copy: ff. 17v and 85r, a clear "and" had been copied as a digit 6; f. 18r, the group before "horses" has no article (*shaʿr al-khayl*, "hair of horses").
- `docs/_validate.py`: verdict weak. The key scores -2.534 per letter; random keys -5.453 (4.9 sd, 5 needed for a pass); keys fitted to shuffled digits -3.187, best -3.116. The text is a list of often repeated words, which this test is not made for.

## Prior readings
An early reader glossed part of the groups in the margins (date of the hand not established). Searched 23 Dec 2026, no published account of the code found:
- Opened, nothing on numerals or cipher in this book: Penn's record; S. HamadnAllah, JAIS 25.1 (2025) 109-131, doi 10.5617/jais.12444 (on this book, 37 manuscripts; an earlier note here wrongly gave the author as P. Ferguson); Y. Tayara, "Solving the rumuz", BJHS Themes 10 (2025) 149-169, doi 10.1017/bjt.2025.10028.
- Not opened: N. G. Harris, Arabica 64 (2017) 531-556, which cites LJS 441 f. 29a, and his dissertation; Transformation of Knowledge (2006) pp. 111-112; Moureau and de Callatay, "In Code We Trust" (2021).
- Other copies of the book: BnF Arabe 2615, 2616 and 6560, seen (see Checks and The second alphabet). Not seen: Chester Beatty 4553 and 4995, Suleymaniye Carullah (cited by Tayara); Umm al-Qura University 20.500.12248/101674 (130 ff., AH 1321, server did not answer). gallica.bnf.fr refused access on 23 Dec; openapi.bnf.fr, which Brice Dudout pointed to, serves the same images. Vajda's notices of 2615 and 2616 do not mention a cipher. Internet Archive 20230722_20230722_1612 is the Penn scan again; AAskZad-1154998 is the lithograph of AH 1302.

## The second alphabet
Current state (23 Dec 2026, evening), full account in `second_alphabet.md`:
- **F. 20r line 14 is read: `عشره دراهم درهم عقار`, "(for every) ten dirhams, one dirham of drug".** 17 signs, key in `second_key.tsv`. The X is a letter, h; it had been taken as a word divider. Found from the sentence, which wants a quantity after "for every".
- Eight repeats are required and all are there. One blemish: m is "2" once and "3" once; BnF Arabe 2616 has "2" both times. Checked on the full-size OPenn master (0274_0040.tif) and in BnF Arabe 2615 and 2616.
- Blind copy, 23 Dec 2026: a separate AI agent copied both lines, here and in Arabe 2615, from crops without key or reading: the same 17 and 7 signs with the same repeats.
- Control (`second_alphabet_test.py`, 23 Dec 2026): 31,870,423 stretches of 17 letters in the six Arabic texts of `lang/corpora` (mostly verse): none has these repeats, whether or not 2 and 3 are one letter. **No support for the reading** (Brice Dudout, PR #3458, 24 Dec 2026): with `--decoys 200` none of 200 random orders of the same signs fits either, and 99 of 100 real 17-letter phrases with nine different letters have no second match. Nought is what any such pattern gives here.
- The key comes from this line and the clear words around it alone: no gloss, no table, no copy with a solution. The early reader's letters above the line are a wrong guess.
- **F. 21r line 20: probably *al-kāfūr*, "camphor"; a hole, not counted as read.** Alif in first and fourth place and final r follow from f. 20r. Of the al- words of this length, 19 fit (`second_alphabet_test.py`); camphor is the commonest (174) and the only substance we recognise. It needs l for the "2", which is m in f. 20r.
- Count: five words, four on f. 20r (4, 5, 4 and 4 letters) and one on f. 21r. The old count was also five, but its groups were others: on f. 20r the X was taken as a divider and left 3, 3, 3 and 5 signs. The total stays 99 because the two counts happen to agree.
- The clear "a tenth of its weight of the key" on f. 21r is in the urine recipe, not the hair recipe of the coded line: a parallel, not the same dose (Brice Dudout, 24 Dec 2026).
- The reading was made in the project's sweep of BnF's Arabic manuscripts, on Arabe 2615, and then checked on LJS 441.

### Earlier work on it (22-23 Dec 2026, superseded where it says unread)
- F. 20r line 14: three groups of three signs and one of five, divided by X. F. 21r line 20: seven signs. 21 letter signs in all.
- F. 20r has letters over it in black, read at full resolution as k l s / q sh r / b w l / ʿ ṣ a f r: "calcined shell", "urine", and what may be "sparrows" (ʿaṣāfir). The fifth letter from the end was misread earlier. The letter count matches the signs, 3+3+3+5.
- One-to-one, those letters contradict themselves: the 2-with-loop would be s, sh, l and r, the 8 q and w, the inverted T r and f. So the reader's gloss is recorded, but the alphabet is not reconstructed.
- F. 21r, right to left, has the pattern A B C A D E F, if the plain 2 (second) and the 2-with-loop (seventh) differ. Of 11,925 word types in the period texts and the machine-read text of the print of AH 1302, 18 fit; most are misreadings or phrases. The one that suits "a tenth of ... for cleansing" is al-ṣābūn, "soap". If the two signs are the same, al-ghāsūl (a washing plant) fits instead. Superseded, see the next point.
- **Better proposals (22 Dec, later).** F. 21r: the full sentence is "a tenth of [7 signs] for correction and balancing, suited to correcting the odours",
  after a passage on foul smells. *Al-kāfūr*, "camphor", has the same pattern and suits it; its last letter r is the letter the early reader wrote over
  the same sign at the end of f. 20r, where soap needs n. In the larger word lists used for this check (not the 11,925 above), 515 al- words have the pattern, so the choice rests on sense and that one letter.
- F. 20r: *kils qishr bayḍ ʿaṣāfir*, "calcined shell of sparrows' eggs", if the reader's b-w-l (urine) stands for b-y-ḍ (eggs). It makes one phrase, and
  the verses quoted on f. 21r name eggs and "the calx of our shell" in one line. The glossed letters are b-w-l, so this corrects the reader. An alphabet still does not follow.
- Both are conjectures, not counted as read.
- **Paris has both lines (23 Dec 2026).** BnF Arabe 2615, view 32 left, last line, with view 33 right, line 1, and view 34 left, line 2: the same signs in the same order as LJS 441, 14 and 7. The sign repeats agree, including the plain 2 and the 2-with-loop kept apart
  in the second line, so *al-ghāsūl* is ruled out (it needs them equal) and the copying is confirmed. Paris has no gloss there. Arabe 2616 (AH 1094 / 1683) has both too, with some shapes changed. Still unread. The author says before the second line that he
  used "another script" besides the digits (Paris view 34 left, foot, to 35 right).
- Tried by hand: the digit code with bars in place of loops, and the overwritten letters as a key. Neither gives words in both lines.

## Transcription doubts
- number (f. 40v line 14, before "parts of lead") - read: 365, ordinary number, not code; checked: image, decode, transcription; as code it would give j-w-h, no word; plain digits under an overline; the second copy wrote them right to left as 563. The word after "lead" is written الغبيط, with the dot, and is kept so; العبيط, "fresh, unaltered", is a plausible one-dot slip (Brice Dudout saw the dot on the image too). BnF Arabe 2615 (view 61 right) appears to have the same word; one model reader took it as النفيط. The Paris number was read as 360.
- al-qayimayn bi-l-nafs (f. 60v) - read: "self-subsisting", or "that subsist through the Soul"; checked: image, decode; both senses are given. The first is the usual philosophical phrase, but that is normally بنفسه; with the article, the Soul of the triad body, soul, spirit is also possible (Brice Dudout, 23 Dec 2026). BnF Arabe 2615 has the same letters; the next words are "for their spirituality appears and the density goes".
- al-ʿalam / al-ʿilm (ff. 65r and 86v) - read: العلم, sense not identified; checked: image, decode; it may be a cover name for arsenic, which would suit both passages. Suggested by Brice Dudout, 23 Dec 2026, from memory; not checked in A. Siggel, *Decknamen* (1951). BnF Arabe 2615 has the same letters (views 111, 143). For arsenic: Paris view 85 couples "the ʿalam or the scorpion", and al-Jildaki's *Burhān* (BnF Arabe 1355, view 101) has "the whitened ʿalam". Not established.
- 3 with one loop (f. 33v line 5, third digit of "hair") - read: one loop on the page, two needed; checked: image, decode, transcription; both copies see one loop; the same word stands seven more times with two. A scribe's slip, marked [ ] in the reading.
- 3 and 1 (f. 35r line 9, "sal ammoniac") - read: 3 with two loops, 1 with none; checked: image, decode, transcription; two loops lie side by side under 3 and 1; the second copy gave one to each. The word settles it.
- last digit (f. 20v line 6, "hair") - read: 2 with two loops; checked: image, decode, transcription; the second copy saw a weak second notch (3) and gave 2 as the alternative; the margin has the word in letters.
- last 1 (f. 66r line 14, "good") - read: 1, the final alif of ḥasanan; checked: image, decode, transcription; the second copy took this stroke for part of the next clear word.

In the clear text of f. 33v the title is written البدؤ and taken as Ibn Sabʿin's *Budd*; an identification, not certain.

## Remaining gaps
- F. 21r line 20, second alphabet, one word of seven signs, probably "camphor" - blocker: too-short; three of its letters occur nowhere else, and BnF Arabe 2615 and 2616 have the same signs and no gloss
- F. 18r, left margin: a coded word inside a faded note - blocker: illegible
- F. 17v, right margin: two rows of plain digits in a reader's note (4 3 3? 1 1 8? / 1 3? 9 3 1 2), without loops; not counted as a coded word - blocker: too-short

## Escalation
- [x] siblings: BnF Arabe 2615 compared word by word, 6560 and 2616 in part (23 Dec 2026); all 261 images of the manuscript paged for further code (one reader, reduced images)
- [x] clear-pages: margins and interlinear letters used
- [x] known-keys: ordinary letter values
- [x] print: the lithograph of 1302 AH (Internet Archive AAlexandrina-141956) goes from the preface to the second section, so it lacks the chapter with both lines. It keeps the digit code (e.g. its pp. 37, 40, 49). Its p. 40 has the nine digits of f. 61r ("squirting cucumber", 1" 5" 1 / 1 3' 8 4' 1 2") exactly as ours (checked 23 Dec 2026 on Internet Archive AAskZad-1154998, image 41); its other groups were not compared. Internet Archive 20251023_20251023_0101 has the same 261 pages as this manuscript and looks like the same scan. 20230727_20230727, a commentary that quotes the book in clear (*Khulāṣat al-Miṣbāḥ*), was paged for its first 16 of 131 openings. It covers the same "keys" and quotes the sentence before the 7 signs (a tenth of plain water, a tenth of the *sarayān* matter), but leaves the hidden ingredient out. A manuscript is recorded at Birmingham (Islamic Arabic 629, Fihrist); not seen.
- [x] key-rebuild: second alphabet tried by hand
- [x] retry: the second alphabet tried again after the recheck, with the digit code and the f. 20r letters; nothing further. Tried again on 23 Dec with X as a letter: f. 20r read, f. 21r narrowed to a probable word
