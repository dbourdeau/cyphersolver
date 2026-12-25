# ors1964: the Persian cipher scroll of the Topkapı Palace (Örs, Belleten 28/109, 1964, plate 2)

Status: read in part. All 587 signs that can be named on the plate are read; 115 of 156 words are complete and sure; 33 have a letter lost, supplied or changed, most of them at the torn edge (seven are gaps of unknown length, counted as one word each), and 8 more hold a doubtful sign. Model reading of 24 December 2026; no reader of Persian has checked it.

## The document

- H. Örs, "Topkapı Sarayı Arşivinde Bulunan Şifreli İki Vesika", Belleten 28/109 (January 1964) 85-87, with plates. He was director of the museum. Two scrolls on very thin paper without watermark, long kept rolled up; no. 1 Turkish, 13 x 66.5 cm, no. 2 Persian, 13 x 55 cm. The Turkish one is the one that survived whole. No shelfmark printed.
- Örs broke the cipher by counting signs, printed the key (plate 3) and the text of no. 1, an inspector's report to the sultan about false registers of the harac tax, and left no. 2 to the reader: "Farsça vesikanın okunmasını, merak edenlerin kendilerine bırakıyorum". He says that it holds only prayers and praise, and that the word "Beyit" (couplet) is written in one place.
- Image used: DergiPark, article-file 2798268, page image of the plate, 1918 x 2817 px. The journal page gives the licence CC BY-NC 4.0.
- Date: none in the text but the month, Dhu'l-Qa'da. Örs only asked whether the sultan of the Turkish report was Mustafa III (1757-74). SDÜ Sosyal Bilimler Dergisi 56 (2022) p. 114 and Humanitas 10/20 (2022) p. 73 write "18th century". Nothing in the Persian text supports or excludes a century.

## The cipher

- One sign for one letter, 27 signs, written from right to left (`key.tsv`; Örs's key, his plate turned upright). p, ch and g are written with the signs of b, j and k.
- **Dots at the foot of the line join letters that are joined in ordinary writing** (seen here, not in Örs's text): no dot after a, d, r, z, w or at the end of a word, so they help to divide the words. A reviewer's count on the blind copy: 211 of 243 joined letters have a dot; 71 of 73 letters that could be joined but end a word have none.
- Three dots (∴) mark a pause, a dash above a sign the long a or a doubled letter.
- Several signs are signs of the zodiac: Aries = d, Taurus = h, Gemini = s, Cancer = m, Libra = ṣ, Virgo = ḍ, Aquarius = f; the crescent = th. Our comparison of shapes; Örs does not mention it.

## How it was read

1. 2-20 December 2026 (`earlier_passes.md`): classifiers and letter models, 64% of the signs in words by that count. Two errors held it back: ن and ل were taken for one sign, and the foot dots were not understood.
2. 24 December 2026, without knowledge of the earlier passes: lines enlarged 4 to 7 times and read by eye with the key turned upright (`first_copy.txt`).
3. Two other model readers, one for each half, copied lines 1-40 from a numbered chart without letters, in shuffled order. They were told neither language nor content. The first copy agrees with theirs in 552 of 570 signs (96.8%); the present one in 555 of 574 (`check.py`, `check.log`).
4. Changes made after that comparison: the last alif of line 31 (seen by the blind reader), the ه above line 1, محرز in line 5, س as written in line 25, and the three dots after line 10.

## Proof

- **The couplet in lines 7-10 is in print.** It is by Mujir al-Din Baylaqani, a Persian poet of the 12th century, ode 83 in Ganjoor: فلک سیر ملک سیرت که بر درگاه او زیبد / ملک را آستان بوسی فلک را بنده فرمانی. From که on the scroll has 43 signs and all of them stand in the print in the same order; the print has one letter more (the n of فرمانی). The first half-line is changed in the scroll: ملک سیر ملک صورت. The poem was found after the lines had been read (`couplet.py`, `couplet.log`). A Ganjoor search of 20 December (`earlier_passes.md`) had already matched او زیبد ملک را and فلک را بنده to verse without naming the poem; the reading of 24 December was made without knowledge of it. It also fits Örs's remark that "Beyit" is written in one place, though that word was not found on the plate.
- The Turkish scroll, in Örs's print, has the same Arabic prayer ("zeyyen Allahü taalâ serir-i azze bi vücudehu ve efad-ı alel âlemin asar-i adlehu") and the same last words ("âmin ya Rab-el ibad") as lines 13-15 and 40.
- Chance test: 395 of the 587 signs fall into Persian words of four letters or more with the printed key; with 1,000 shuffled keys 32 on average, 130 at best. Rerun 25 Dec 2026, same figures. The word list is not in the repository; `check.py` names the exact file.
- Key replay: the key gives 139 of 154 words of the reading as they stand; the other 15 differ inside [ ] (`replay.tsv`).

## What it says

A petition of praise and prayer to a sultan who is not named in what is left. Heading "to the threshold high as heaven"; titles; the couplet; "[...] of the world and the faith, glory of Islam and of the Muslims"; the Arabic prayer; the writer, "the least of the slaves", offers prayer and praise, asks for the lasting of the rule and for the honour of kissing the dust of the presence; submitted at the end of Dhu'l-Qa'da at the seat of the sultan; all is so well ordered that partridge and falcon rest; the enemies in the lasso, mercy until the end of the world, amen. Whether it goes with the Turkish report is not known; the shared prayer and closing suggest one writer or one office.

## Already published?

No Persian text found: Örs 1964; two studies of 2022 (SDÜ 56; Humanitas 10/20), which cite him for the Turkish text and the keys; web searches in Turkish, English and Persian (2, 20 and 24 December 2026). Not seen: Bingöl's book of 2025 (TTK), except a sample that prints Örs's key.

## Remaining gaps

- the torn right edge of the scroll: 13 traces of signs, and the letters lost at the start of most lines (the words with [ ] in reading.md) - blocker: illegible; the paper is gone or faded on the only plate, and no other image is online
- the title before "of the world and the faith" (start of line 11), which could name the sultan - blocker: illegible; lost with the edge

## Escalation

- [x] siblings: the Turkish scroll no. 1, same key; gives the prayer of lines 13-15 and the closing words
- [x] clear-pages: none known; Örs mentions none
- [x] known-keys: Örs's printed key, applied to every line
- [x] print: Örs 1964 and the studies above; the couplet found in Ganjoor
- [n/a] key-rebuild: the key is printed and gives every sign
- [x] retry: every doubtful sign looked at again at 4 to 12 times after the blind copies

## Transcription doubts

- 19 (line 32, second sign) - read: ع; checked: image, decode, transcription; the shape fits f as well as ʿayn, the blind reader wrote f; معروض گشت "was submitted" is the usual phrase, مفروض "made a duty" is possible
- 11 (line 25, tenth sign after the dots) - read: د; checked: image, decode, transcription; clearly drawn as s, but no joining dot follows it, which fits d; خداوندگاری needs d; a slip of the writer
- 18 (line 31, first sign) - read: ذ; checked: image, decode, transcription; the sign is that of gh, as in داغ (line 17); Örs's key has no sign for dh; the ی of ذی is not written either
- 23 06 (line 5, first two signs) - read: محرز; checked: image, decode, transcription; both broken; the blind reader has m and ẓ, a sign close to ḥ
- 26 (line 2, last sign) - read: ه; checked: image, decode, transcription; a blot with a stem above, perhaps the next alif written over it
- 26 (line 1, last sign) - read: ه; checked: image, decode; stands above the end of the line, not copied by the blind reader
- 04 (line 15, tenth sign) - read: ث; checked: image, decode, transcription; faint crescent, the blind reader has b; the Turkish scroll has the same phrase
- 11 (line B, first sign) - read: س; checked: image, decode; at the torn edge of the frame; آسمان‌قدر
- 02 (line 18, first sign) - read: ب; checked: image, decode, transcription; only the foot is left
- 21 (line 17, first sign) - read: ك; checked: image, decode, transcription; only the foot is left
- 14 (line 32, eleventh sign) and 24 (line 33, second sign) - read: ض and ن; checked: image, decode, transcription; both clear. The first is the sign of ض in معروض on the same line, nothing like the sign of ص in line 33 (looked at again side by side, 25 Dec 2026); so عرصه would be a slip of the writer, not another reading of the sign. For a reader of Persian. The sentence would be easier with عرصه "realm" for عرضه "petition": as it stands, "all" has to be supplied as the subject of "is so well ordered"
- 01 24 (line 16, last two signs) - read: ان; checked: image, decode, transcription; run together in a blot; بندگان
- 01 (line 1, first sign) - read: ا; checked: image, decode, transcription; the end of a lost word, which is not supplied
