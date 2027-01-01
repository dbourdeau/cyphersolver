# m98norwegen1941: M 98 on two aircraft with German markings, naval Enigma, 23 March 1941

Status: read in part (25 of 30 words, 83.3%). Four words have one wrong letter each, and the last three letters are not read.
Key recovered from ciphertext-only by Bryce Adams (issue #4641, 28 December 2026), CC BY 4.0. Catalogue 12034.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

[Transcription](transcription.txt) · [key](key.tsv) · [key for the script](key.json) · [output of the key](decryption.txt) · [German](reading.md) · [English](translation.md) · [slips](slips.tsv) · [words](words.tsv) · [script](decode.py)

## The message

US National Archives, RG 242, microfilm T1022, roll 2706, [frame 617](https://catalog.archives.gov/id/338404991?objectPage=617): the typed radio log of the naval signals officer at Bergen, coastal short wave of western Norway. FT 1942/97 was logged at 2024 and repeated at 2028. Bergen could not decipher it and thought that the message key was wrong ([frame 616](https://catalog.archives.gov/id/338404991?objectPage=616)); the sender was not known. Stavanger, whose log extract of the same wave (frames 621 to 625) has the message only as `1942/97 49 usw`, wrote on 20 April 1941 that it could not be deciphered there either, "trotz grösster Bemühungen und vieler Versuche" ([frame 620](https://catalog.archives.gov/id/338404991?objectPage=620)). On that letter a pencil note between the first two paragraphs, just above the one on the "F.-L.-Meldungen", reads "(M 98 am 23/3)"; it agrees with the sender in the text, but who wrote it and from what is not known. (Found by the finder, issue #4641, 28 December 2026; frame 620 seen in the review on the master TIFF, 29 December.) The text names the sender, M 98, and begins with KR KR, the sign of an urgent message.

180 letters; 176 straight from the key, 4 slips. `python decode.py --check` counts 25 of 29 words straight from the key. NSH at the end is the 30th word and is not read. X (stop) and J (quotation mark) are not counted.

## The key

Enigma with three wheels, reflector B, wheels V, II, VI from left to right, rings ? G Y, ten plugs: BM CJ DK EO GT HL IN PU QX RW. With the left ring at A the start is IYV.

- The left ring cannot be found from one message: ring B with start JYV gives the same text, and so on.
- The right ring can also be L with start IYI, because wheel VI has two notches 13 letters apart.
- How the start follows from the indicator groups *cmcv qypj* is not known here: the bigram table of the day is not held. So Bergen's idea of a wrong message key can be neither confirmed nor ruled out.
- How it was found, by the finder: the 276 orders of wheels I to VIII with at least one naval wheel, reflector B, plugs by hill climbing. A first pass, without a step of the left wheel inside the message, found nothing. The second, with one step, gave the key after 71 minutes. The left wheel steps at letter 71. The program is not public.

## Test

- We wrote our own simulator (`decode.py`). It gives the finder's text.
- With the wheels, rings and plugs fixed, the message was run at all 17,576 start positions (`--control`): IYV is first by the index of coincidence (0.0601, the next 0.0471).
- There is no second message in this key. The test is the text itself: 180 letters of consistent German with one setting.

## The four slips

Letters 19 (*kuai*, a for n), 35 (*hogw*, g for z), 49 (*etmn*, e for a) and 66 (*qrmw*, r for e) do not fit (`slips.tsv`). The finder reports that all four are clearly typed on frame 617. Seen enlarged for the write-up, three are clear, but the g of *hogw* is typed over another letter that looks like a z, the letter the key needs. The finder, on the master TIFF (issue #4641, 28 December 2026), sees the flat top bar, the diagonal and the foot bar of a z inside the upper bowl of the g, and cannot tell which was struck second; the master TIFF seen in the review on 29 December agrees. Which of the two was meant cannot be told from the page, so the word stays a hole. The words *acht*, *Fleugzeuge*, *deutschem* and *kreisen* count as holes.

## Transcription doubts

- body group 1 - read: *gdxw*; checked: image, decode, transcription; first typed *qdxw*, repeated as *gdxw* at 2028 (frame 617) and 2041 (frame 618)
- body group 44 - read: *kamr*; checked: image, decode, transcription; first typed *kamx*, repeated as *kamr* at 2050 (frame 618)
- body group 9 - read: *hogw*; checked: image, decode, transcription; a g and a z typed on the same place (frame 617, master TIFF), order not visible; *hozw* gives *Fleugzeuge*. Counted as a hole.
- body group 5 - read: *kuai*; checked: image, decode, transcription; clear on frame 617. Bergen asked for word 7 (`w 7`, counting the two indicator groups) at 2036, but the request is broken off (`/bk/`), and frames 618 to 626 have no answer for it (the finder, issue #4641).

The finder compared the groups with the master scans. The frames were not opened in the review of the issue. For the write-up, on 28 December 2026, an AI model compared every body group with frames 617 and 618 (whole pages at reduced size, the four slips enlarged) and found no difference but the overtyped g; it also read the report on frame 616. No person outside the finder's work has checked the reading.

## Doubts in the reading

- *Hitteroy* is taken for Hidra (once Hitterø) near Flekkefjord. Hitra in Trøndelag had a similar name.
- *UNB* is taken for *unbekannte*, unidentified.
- *viermaliegem Anflug* stands loosely in the sentence.

## Prior work

No published reading found by the finder or in our catalogue check of 22 December 2026. At the time neither Bergen (frame 616) nor Stavanger (frame 620) could decipher it. British decrypts of the time were not searched.

## Remaining gaps

- *acht*, *Fleugzeuge*, *deutschem*, *kreisen* - blocker: no-key-material; one letter is wrong in each, and no repeat of these groups is on file (frames 617 to 626 read by the finder)
- *NSH* at the end - blocker: too-short; a signature or the filling of the last group

## Escalation

- [x] siblings: the two messages of 16 February 1941 on the same roll (ujaeger1941) have another key
- [x] clear-pages: frame 616 (Bergen) and frame 620 (Stavanger) report on the message and give no text; frames 619 and 621 to 626 (rest of Bergen's extract, Stavanger's log extract, a draft order of 7 May 1941) have no repeat of the groups
- [x] known-keys: no key list or bigram table for March 1941 is held or was found in print
- [x] print: no reading found
- [x] key-rebuild: whole key recovered, but for the left ring, which one message cannot give
- [x] retry: the repeats on frames 617 and 618 were tried for each group by the finder
