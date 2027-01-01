# ujaeger1941: U-Jäger 171 reports an air attack, naval Enigma, 16 February 1941

Status: read in part (FT 1340 read, 15 of 15 words; FT 1328, 17 of 20 words). The three other words have one wrong letter each in the log.
Key recovered from ciphertext-only by Bryce Adams (issue #4632, 28 December 2026), CC BY 4.0. Catalogue 12035.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

[Transcription](transcription.txt) · [key](key.tsv) · [key for the script](key.json) · [output of the key](decryption.txt) · [German](reading.md) · [English](translation.md) · [slips](slips.tsv) · [words](words.tsv) · [script](decode.py)

## The messages

US National Archives, RG 242, microfilm T1022, roll 2706, [frames 667](https://catalog.archives.gov/id/338404991?objectPage=667) and [668](https://catalog.archives.gov/id/338404991?objectPage=668): the typed radio log of the naval signals officer at Bergen, coastal short wave of western Norway. U-Jäger 171, a submarine chaser of the 17. U-Jagdflottille, sent both messages.

| Message | Letters | Straight from the key | Slips | Words | Straight from the key |
|---|---|---|---|---|---|
| FT 1328/51 | 108 | 105 | 3 | 20 | 17 (85.0%) |
| FT 1340/54 | 80 | 80 | 0 | 15 | 15 (100%) |
| Together | 188 | 185 | 3 | 35 | 32 (91.4%) |

`python decode.py --check` gives these numbers. XX (stop), J (quotation mark) and the last Q of FT 1340 are not counted as words.

## The key

Enigma with three wheels, reflector B, wheels II, IV, VII from left to right, rings J E Q, ten plugs: AW BQ CT DK EY FI HV LO MR PZ. FT 1328 starts at SJM, FT 1340 at AEZ.

- **What the letters fix:** the wheels, the plugs, the middle ring and the starts. The left ring cannot be found from them: another ring with another first start letter gives the same text (A with JJM and REZ). The right ring can be Q or D, because wheel VII has two notches 13 letters apart.
- **What the text fixes:** FT 1340 says that the message key of number 51, which is FT 1328, must be *Sofi Jod Max*, S J M. J and M had already come out of the search; S gives the left ring J, and M chooses the right ring Q.
- **How it was found, by the finder:** the 276 orders of wheels I to VIII with at least one of the naval wheels VI to VIII, reflector B, plugs by hill climbing with German letter statistics. FT 1340 was searched first and FT 1328 was the test. The key came within the first hour, on one of four machines of 16 processors. The program is not public.

## Why Bergen could not read FT 1328

The boat sent the indicator groups of the book, *agwz fmpz*, and not the enciphered ones. On request it gave *zchl* and *tolt* (frame 668). The report of 17 February says "Der F.T. war nicht zu lösen" (frame 666), and the flotilla explained on 3 March 1941 that the groups had been confused when they were dictated from a slate (frame 672).

The two pairs together give four entries of the bigram table of that day: AF = ZC, GM = HL, WP = TO, ZZ = LT. With this key FMP becomes SJM at two of the 17,576 positions, ENU and WRA; one of them should be the ground setting of the day.

## Test

- We wrote our own simulator (`decode.py`). It gives the finder's text for both messages. Brice Dudout's review of the issue did the same with another one.
- With the wheels, rings and plugs fixed, each message was run at all 17,576 start positions (`--control`), ranked by the index of coincidence. FT 1328: SJM is first (0.0623); SIM, one step away, has 0.0621 and the next 0.0537. FT 1340: AEZ is first (0.0791, the next 0.0566).
- One key gives German for both messages, and FT 1340 names the start position of the other.

## Transcription doubts

- last letter of FT 1328 body group 1 (e or o) - read: e (*htze*); checked: image, decode, transcription; on frame 667 enlarged it has the bar of an e, but the ring is closed all round and more heavily inked than its neighbours. The finder, on the master TIFF enlarged five times (issue #4632, 28 December 2026), sees an e and an o typed on the same place, and cannot tell which came second; an e with its opening filled with ink is the other possibility. *htzo* gives the expected second KR. Since the page does not show which letter was meant, counted as a hole.
- second letter of FT 1328 body group 6 (typed over) - read: r (*jrge*); checked: image, decode, transcription; a blot of two letters on frame 667. The finder, on the master TIFF (issue #4632, 28 December 2026): two letters typed over each other, with a full-width bar at the top and at the foot, which fits an r over a z or an x; no pointed foot of a v, the letter that *jvge* (*sieben*) needs. Counted as a hole.
- FT 1340 body group 13 - read: *ljll*; checked: image, decode, transcription; first typed *ljlr*, given twice as *ljll* (frame 669, 14:36 and 14:40), and as *lwll* at 14:50.
- FT 1340 body group 16 - read: *cdbz*; checked: image, decode, transcription; first typed *trdp(z)*, repeated on request as *cdbz* (frame 668).

The finder compared the groups with the master scans. The frames were not opened in the review of the issue. For the write-up, on 28 December 2026, an AI model compared every body group with frames 667 to 669 (whole pages at reduced size, *htze* and *jrge* enlarged) and found no difference; it also read the letters on frames 666 and 672. On 29 December 2026 the two places were looked at again in the review, on the master TIFF of frame 667 (T1022-2706-00667.tif) enlarged: the last e of *htze* is heavier than its neighbours and its ring is closed, where the plain e of *jrge* is open at the lower right; the second letter of *jrge* is a blot with bars at top and foot, with no pointed foot. This agrees with the finder's description. No person outside the finder's work has checked the reading.

## Doubts in the reading

- *Looked* is taken for Lockheed (a Hudson of the RAF); that is an inference.
- *Qu drei eins sechs fünf* is taken as square 3165; the last figure could also begin the next phrase.

## Prior work

No published reading found by the finder or in our catalogue check of 22 December 2026. The film has no clear text: the key slips 720851 and 720857 were enclosed but not filmed. Bergen may have read FT 1328 after FT 1340 came in; the file does not say so. British decrypts of the time were not searched.

## Remaining gaps

- the second *KR*, *sieben*, *abgeworfen* (FT 1328) - blocker: no-key-material; one letter of the log is wrong or unclear in each, and the clear text is not on the film

## Escalation

- [x] siblings: the two messages of the day on this roll are both here; the message of 23 March 1941 (m98norwegen1941) has another key
- [x] clear-pages: frames 666, 669 and 672 speak about the messages and give no text
- [x] known-keys: no key list or bigram table for February 1941 is held or was found in print
- [x] print: no reading found
- [x] key-rebuild: whole key recovered
- [x] retry: the finder looked again at the letters that do not fit, on the master scans
