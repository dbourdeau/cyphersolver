# kreisel1939: six naval Enigma messages of 9 August 1939 in the W/T log of the Schleswig-Holstein

Status: in progress (102 of 140 words straight from the key, 72.9%; F.T. 1731/971 and 1653/972 are under 60%)
Key recovered from ciphertext-only by Bryce Adams (issue #4908, 29 December 2026), CC BY 4.0; code MIT.

[Transcription](transcription.txt) · [key](key.tsv) · [key for the script](key.json) · [output of the key](decryption.txt) · [German](reading.md) · [English](translation.md) · [words](words.tsv) · [script](decode.py)

## The messages

US National Archives, RG 242, microfilm T1022, roll 2947 (NAID 338606843), frames [404](https://catalog.archives.gov/id/338606843?objectPage=404), [405](https://catalog.archives.gov/id/338606843?objectPage=405), [406](https://catalog.archives.gov/id/338606843?objectPage=406), [407](https://catalog.archives.gov/id/338606843?objectPage=407) and [411](https://catalog.archives.gov/id/338606843?objectPage=411): the handwritten W/T log of the Linienschiff Schleswig-Holstein in the western Baltic, 9 August 1939, 1417 to 1731. Peacetime traffic: a request to the firm Kreiselgeräte, two messages on the Italians and the Gefechtspistole, a berth at Scharbeutz, torpedoes, a replacement for a shipborne aircraft.

| Message | Frame | Letters | Words | Straight from the key |
|---|---|---|---|---|
| F.T. 1417/962 | 406 | 256 | 37 | 32 (86.5%) |
| F.T. 1504 | 405 | 160 | 30 | 20 (66.7%) |
| F.T. 1447 | 404 | 188 (and 12 that do not read) | 38 | 32 (84.2%) |
| F.T. 1602 | 407 | 52 | 10 | 6 (60.0%) |
| F.T. 1731/971 | 411 | 92 | 12 | 7 (58.3%) |
| F.T. 1653/972 | 411 | 120 (one not read) | 13 | 5 (38.5%) |
| Together | | 868 | 140 | 102 (72.9%) |

`python decode.py --check` gives the counts of words.tsv (102 of 138; the two words of F.T. 1447 groups 29 to 31 are added by hand, see below). A word counts only when every letter comes from the key; stops (X), commas (K) and the filling letters SI at the end of F.T. 1417 are not words. A word spelled short by the sender (SIBEN, VIR, ERBITE) counts as it was sent. F.T. 1447 lost a group in reception: groups 29 to 31 do not read, and groups 32 to 52 read from start OUW, which is OPG moved on 120 places. Those 12 letters are counted as two words not read.

## The key

Enigma with three wheels, reflector B, wheels II, IV, III from left to right, rings A S A, eleven plugs: AD BP EO FT HJ IX KQ LV NS RY UZ. Starts in key.json.

- **What the letters fix:** wheels, middle and right ring and plugs. The left ring cannot be found; A is a convention. The finder ranks the middle ring S first of all 676 middle and right rings, with three steps of the middle wheel inside messages (F.T. 1417 at letter 113, F.T. 1602 at 28, F.T. 1653/972 at 114).
- **How it was found, by the finder:** a blind search of the 60 orders of wheels I to V on the first 220 letters of F.T. 1417, transcribed before any key was known, gave the wheels, rings, start LEN and ten plugs; the eleventh (KQ) came from three messages together. The program is not public.
- **Test in the review:** our own simulator (decode.py, and a second one in the review notes) gives the finder's output for all texts letter for letter.

## Transcription doubts

- The posted ciphertext was compared again with the master scans after the key was known (37 letters changed in F.T. 1417, 24 in F.T. 1504, 31 in F.T. 1447, 7 in F.T. 1602, 18 in F.T. 1731), by the finder. So the letters of the doubtful shapes were chosen with the key in view. The finder kept clear-ink slips as written (for example *BAUMUERO*, *KREIH*, *TUNM*, *KEGNE*).
- Review, 29 December 2026, first pass: frame 406 at about a quarter of full size, 256 letters of F.T. 1417; 5 letters looked different (groups 2, 19, 40, 41 and 61). The finder looked again, kept three (*cytt*, *fuyt*, *xrjv*) and took back two (*rqcd* for *xqcd*, *wrxk* for *wrxb*).
- Review, second pass, the same frame at full size, side by side with other letters of the hand: all five stand as first posted. The first letter of group 41 has the double foot of the *x* in *xxfw*, *xrjv* and *bxrr*; the *r* in *rygr*, *crug* and *bxrr* has a single foot. The last letter of group 61 is the *b* of *wkbz*, without the upper bowl of the *k* in *wkbz*, *czqk* and *koci*. So *xqcd* and *wrxb* are kept, and the first pass was wrong. The key was known in both passes.
- F.T. 1447, frame 404 at full size: group 4 is *qtoe* (the finder's correction of 05:11 UTC). Group 23 is *jveo*: the finder corrected the last two letters and reads *jneo*, but the second letter has the closed loop of the *v* in *vbmz* and *tvdn*. It gives SECHS ACHT.
- F.T. 1653/972, frame 411 at full size (hand of Roden). The finder's copy (30 groups) gives German only at the start and the end. The copy here was made in the review from the shapes: *v* closes to a loop, *q* has a bar on its tail and *g* has none, *h* has a loop below the line. It differs from the finder's in 21 letters, and the middle of the message then reads too. Most shapes were noted before the key was applied, a few (groups 9, 12, 19, 27 and 29) after a first run, so it is not a blind copy. Group 9 has a gap (*s eq*).
- Frames 405 and 407 were looked over at reduced size only; F.T. 1731/971 (frame 411) was looked at again at full size and left as it is.
- F.T. 1602, groups 5 to 8: a struck false start and a gap in row 2 of the log; 16 letters do not read.

## Doubts in the reading

- What *Ko.* and *Na.* in F.T. 1417 stand for is not known. *Rütteleinrichtung* is a vibrating device on turret Anton; *Mat. 7 A* is not explained.
- F.T. 1447 and F.T. 1504: references (B.d.P. message of 7 August, OKM M M A 4, 4829 and 4684 secret) as the finder reads them; the dropped group leaves a gap in the middle of F.T. 1447.
- F.T. 1653/972: groups 19 to 23 (*INZWESYERSCRIESWHZCHC*) do not read; SCHLESWIG is possible in it but is not claimed. *Nest* is taken as the name of an air station; not checked.
- F.T. 1731/971: the end (*TORPE X GDL*) is not read; *GDL* may be a signature.

## Prior work

No reading, key or clear text of these messages found by the finder, nor in the catalogue, research/ or the issues (review, 29 December 2026). `research/hunt_2026-12-22/nara_242c/README.md` lists roll 2947 frames 405 to 497 as not yet transcribed. British decrypts were not searched.

## Remaining gaps

- 38 words of the six messages (mended letters and holes) - blocker: no-key-material; wrong letters in the log, no second copy known
- F.T. 1731/971 under 60% - blocker: no-key-material; the end does not read
- F.T. 1653/972 under 60% - blocker: no-key-material; groups 19 to 23 do not read, one gap in the log
- F.T. 1447 groups 29 to 31 - blocker: no-key-material; a group lost in reception

## Escalation

- [ ] siblings: F.T. 1653/972 of the same day transcribed; other messages of 9-10 August in the log not searched for this key
- [ ] clear-pages: the war diary of the Schleswig-Holstein for 9 August 1939 (roll 2946) not compared
- [x] known-keys: no key list for August 1939 known in print
- [ ] print: British decrypts not looked for
- [x] key-rebuild: whole key recovered (left ring a convention)
- [x] retry: the finder and the review looked again at the letters on the master scans
