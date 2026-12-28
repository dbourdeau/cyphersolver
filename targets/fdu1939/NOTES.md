# fdu1939: order of the F.d.U. to U 14 and U 18, naval Enigma, 1 September 1939

Status: in progress (F.T. 0130/25 read in part: 22 of 35 words straight from the key, 8 with mended letters, 5 holes; the second message of the entry, F.T. 0449/27, is not read)
Key recovered from ciphertext-only by Bryce Adams (issue #4655, 28 December 2026), CC BY 4.0. Catalogue 12040.

[Transcription](transcription.txt) · [key](key.tsv) · [key for the script](key.json) · [output of the key](decryption.txt) · [German](reading.md) · [English](translation.md) · [slips](slips.tsv) · [words](words.tsv) · [messages of 31 August](supporting_1939-08-31.txt) · [script](decode.py)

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

The same log has seven messages of the afternoon before (frames 493 to 497). The finder broke them first, with the wording of F.T. 1245 in the war diary of the B.d.A. (roll 2948, frame 185) as known plaintext. They have the same wheels and rings and other plugs (AE BZ CP DV FM IT JS KY OR). The search on F.T. 0130/25 did not use that key and came to the same wheels and right ring.

## The later messages of 1 September 1939

[other_messages_1939-09-01.txt](other_messages_1939-09-01.txt) has a second transcription of F.T. 0449/27 and the first ones here of 0512/28, 0703/29, 0852/30, 1042/31, 1110/32 and the start of 1108/33, by Brice Dudout (issue #4655), made without the keys. None is read.

- F.T. 0449/27: 89 of 99 letters agree with the first transcription in `research/hunt_2026-12-22/nara_242c/messages.json`, 17 of 25 groups are the same. Most differences are u/n, q/g, v/r and l/h.
- In the review both keys (wheels V, II, III, rings A T T, plugs of 31 August or of 1 September) were run over the seven texts at all 17,576 start positions, with a score of single German letters. F.T. 0130/25 stands out at once (0.17, the next -0.08); in the seven no start does and none gives German. Another middle ring or other wheels were not tried here.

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
- F.T. 0449/27 (84 letters) - blocker: workable; neither plugboard reads it, with all 336 wheel orders; blind searches by the finder found nothing yet

## Escalation

- [x] siblings: seven messages of 31 August read; five later ones of 1 September (frames 231 to 234) tried by the finder with both plugboards, without result
- [x] clear-pages: war diaries of the B.d.A. and of U 14 compared by the finder
- [x] known-keys: no key list for 31 August or 1 September 1939 was found in print
- [ ] print: British decrypts (TNA HW 18) and a second log of F.T. 0130/25 (another ship or shore station) not looked for
- [x] key-rebuild: whole key of the first message recovered
- [x] retry: the finder looked again at the letters that do not fit, on the master scan
