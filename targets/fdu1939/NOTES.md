# fdu1939: order of the F.d.U. to U 14 and U 18, naval Enigma, 1 September 1939

Status: in progress (F.T. 0130/25 read in part: 22 of 35 words straight from the key, 8 with mended letters, 5 holes; the second message of the entry, F.T. 0449/27, is not read)
Key recovered from ciphertext-only by Bryce Adams (issue #4655, 28 December 2026), CC BY 4.0. Catalogue 12040.

[Transcription](transcription.txt) · [key](key.tsv) · [key for the script](key.json) · [output of the key](decryption.txt) · [German](reading.md) · [English](translation.md) · [slips](slips.tsv) · [words](words.tsv) · [messages of 31 August](supporting_1939-08-31.txt) · [third reading of five later messages](third_reading_1939-09-01.txt) · [script](decode.py)

## The messages

US National Archives, RG 242, microfilm T1022, roll 2947, [frame 230](https://catalog.archives.gov/id/338606843?objectPage=230) and [frame 231](https://catalog.archives.gov/id/338606843?objectPage=231): the W/T log of the Linienschiff Schleswig-Holstein in Danzig, in German script.

| Message | Letters | Straight from the key | Words | Straight from the key |
|---|---|---|---|---|
| F.T. 0130/25, logged 0203 | 168 | 143 (11 mended, 14 not read) | 35 | 22 (62.9%) |
| F.T. 0449/27 | 84 | not read | | |

`python decode.py --check` gives the slips and the 30 words that are read. The other five words are holes: the number of the second boat (two words), RYQ, ZIW and IRAD. The finder counts 35 of 39 words, with K, K, X and the filling ED as words and mended words as read; here stops, commas and the filling are left out and a mended word is not counted.

## The key

Enigma with three wheels, reflector B, wheels V, II, III from left to right, rings A T T, eleven plugs: BW CE DS FY HN IJ LQ MR OP TV UX. Start VUK.

- **What the letters fix:** the wheels, the right ring and ten plugs came from this message alone. The plug FY was added by hand: *YDUUU*, *KEINESYALLS*, *NORV KOMI* become *FDUUU*, *KEINESFALLS*, *NORD KOMM*. The left ring cannot be found from the letters; A is a convention.
- **What it takes from elsewhere:** this message allows any middle ring from E to W. T comes from the messages of 31 August.
- **How it was found, by the finder:** the 60 orders of wheels I to V, plugs by hill climbing with German letter statistics. The program is not public.

## The check: seven messages of 31 August 1939

The same log has seven messages of the afternoon before (frames 493 to 497). The finder broke them first, with the wording of F.T. 1245 in the war diary of the B.d.A. (roll 2948, frame 185) as known plaintext. They have the same wheels and rings and other plugs (AE BZ CP DV FM IT JS KY OR). The search on F.T. 0130/25 did not use that key and came to the same wheels and right ring. Eight more messages of 31 August on that key, read by the finder in issue #4924, are in [bda1939](../bda1939/NOTES.md).

## The later messages of 1 September 1939

[other_messages_1939-09-01.txt](other_messages_1939-09-01.txt) has a second transcription of F.T. 0449/27 and the first ones here of 0512/28, 0703/29, 0852/30, 1042/31, 1110/32 and the start of 1108/33, by Brice Dudout (issue #4655), made without the keys. None is read.

- F.T. 0449/27: 89 of 99 letters agree with the first transcription in `research/hunt_2026-12-22/nara_242c/messages.json`, 17 of 25 groups are the same. Most differences are u/n, q/g, v/r and l/h.
- In the review both keys (wheels V, II, III, rings A T T, plugs of 31 August or of 1 September) were run over the seven texts at all 17,576 start positions, with a score of single German letters. F.T. 0130/25 stands out at once (0.17, the next -0.08); in the seven no start does and none gives German. Another middle ring or other wheels were not tried here.
- The finder ran the seven texts above under both plugboards, wheels V, II, III, every right-ring phase and every start, once as written and once with a bare u read as n. Best scores 470 to 632 per trigram, the wrong-key level; F.T. 0130/25 scores 663 under its key. No German (issue #4655, 28 December 2026).
- The hand, by the finder from frame 230, where the key fixes each letter: u carries a bow above it, so a u-shape without the bow is more likely n; h has a looped descender and no bar, f a straight descender with a bar through the stem. Pages 231 to 234 are in the same hand. So ü in the file above is a plain u.
- Other searches by the finder, all without result: on 0703/29 the 276 wheel orders with a wheel VI to VIII and no step of the left wheel, and the 60 orders of wheels I to V with one; the day's wheels and rings with a free plugboard (the case of an officers' key) on 0512/28 and 0703/29; the plugboard of 1 September shifted by 1 to 25 on 1042/31. On test messages of 168 letters these searches found 4 keys of 12 with clean text, 1 at 5% wrong letters and 0 at 10%, so with the error rate of this log an empty search proves little.
- A third reading by the finder of the letters where the finder's own copy and Brice Dudout's differ (0449/27, 0703/29, 0852/30, 1042/31, 1110/32; two model readers, from the master scans, both versions shown unlabelled). It sides with each copy about equally often. With the day's wheels and right ring, every start and a free plugboard, none of the five cleaned texts gives German. The text is in [third_reading_1939-09-01.txt](third_reading_1939-09-01.txt), CC BY 4.0 (licence given in issue #4655, 29 December 2026). The finder's own copy of these messages was not posted, so the counts of disputed letters were not repeated here.
- Why they are probably not ordinary traffic, in the finder's view (NARA T1022; read by the finder on the images, OCR where marked; not opened in the review):
  - the war keys came into force only on 2 September 1939 at 1200, on the cue word "Tintenfaß" (war diary of the Schlesien, roll 2950, frame 355; U 5, roll 2880, frame 18; U 7, roll 3113, frame 502, OCR), so the morning of 1 September had no key change;
  - numbers /25, /36, /37 and /41 of this series are orders of the F.d.U. Ost on the U-boat broadcast (war diary of U 14 for /25; war diary of the F.d.U. Ost, roll 4061, frames 359 and 378);
  - the signal orders of Gruppe Ost for Fall Weiß prescribe a dummy message ("Füllfunkspruch") every hour on that wave (roll 2035, frame 194, OCR), and the F.d.U. Ost wrote on 26 August that the missing numbers are dummies or orders for the Memel boats (roll 4061, frame 273); the log runs at about one number an hour;
  - one numbered message of the series to this ship was in the officers' key (war diary of the Schleswig-Holstein, Anlage 38, roll 2946, frame 61, time group 0145/23).
  So /26 to /35 are probably hourly dummies or officers' or staff traffic. This is the finder's view, not proved.
- No clear text: the Anlagen of the Schleswig-Holstein war diary (roll 2946, frames 32 to 80) file no incoming message between 0449 and 1110 on 1 September, and the war diaries of the B.d.A. (roll 2948), F.d.U. Ost (roll 4061), Gruppe Ost (roll 4039, OCR), Seebefehlshaber Ost (roll 2648, OCR) and U 5, U 6, U 7, U 14, U 22 and U 34 have none of these messages (the finder). Frame 235, with the rest of 1108/33, was not read.
- Repeats noted by the finder: in 0449/27 the first body group is `ikij` on the page, `ikrj` and `eiki` in the operator's repeats; in 1042/31 body group 17 is `anij`, the repeat (w 19) gives `rija`; in 1110/32 body group 14 is a struck scrawl, the repeat (w 16) gives `ggur`.

## Test

- Our own simulator gives the finder's output for all eight messages, letter for letter (one letter of F.T. 1227/47 was not logged).
- With wheels, rings and plugs fixed, the message was run at all 17,576 start positions (`--control`), ranked by the index of coincidence: VUK is first (0.0569), the next has 0.0469.
- The war diary of U 14 has the order in clear under 1 September 1939, 0210, as F.T. 0130/25: addressees U 14 and U 18, squares 2344 and 2144, not further south than 55 degrees 18 minutes North. The finder came to it after the decryption. We opened that page of the transcription in the review: it has these words.

## Transcription doubts

- letters 53, 83, 96, 101, 106, 118, 122, 128, 130, 145, 146 (slips.tsv) - read: as logged; checked: decode, transcription; the finder looked at each on the scan and could not read it otherwise. The log says that the receiver was off its mark. Counted as holes.
- groups 14, 22, 36, 43, 44 - read: *cnoh*, *ulma*, *lyyw*, *abfh*, *yukj*; checked: decode, transcription; settled by the finder on the scan after the key was known.
- group 11 (*jdqx*) - read: as given; overwritten in the log; it gives RYQ.

The frames were not opened in the review.

## Prior work

The text of the order is in the war diary of U 14 (above). No key for this day and no link between the diary and this log was found by the finder or in our catalogue check of 22 December 2026. British decrypts were not searched.

## Remaining gaps

- 8 words with mended letters, F.T. 0130/25 - blocker: no-key-material; wrong letters in the log, no second copy known
- the number of the second boat, RYQ, ZIW, IRAD, F.T. 0130/25 - blocker: no-key-material; the diary gives U 18, but the letters do not
- F.T. 0449/27 (84 letters) - blocker: workable; neither plugboard reads it, with all 336 wheel orders, nor a free plugboard on the day's wheels; probably a dummy or officers' key (the finder's view). Not done: a blind search of all wheel orders on the cleaned texts; frame 235

## Escalation

- [x] siblings: seven messages of 31 August read; seven later ones of 1 September (frames 231 to 234, Brice Dudout's copy) tried by the finder and in the review with both plugboards, and by the finder with a free plugboard and other wheel orders, without result
- [x] clear-pages: war diaries of the B.d.A. and of U 14 compared by the finder; for the later messages the Anlagen of the Schleswig-Holstein war diary and eleven other war diaries searched by the finder, none found
- [x] known-keys: no key list for 31 August or 1 September 1939 was found in print
- [ ] print: British decrypts (TNA HW 18) and a second log of F.T. 0130/25 (another ship or shore station) not looked for
- [x] key-rebuild: whole key of the first message recovered
- [x] retry: the finder looked again at the letters that do not fit, on the master scan
