# kreisel1939: five naval Enigma messages of 9 August 1939 in the W/T log of the Schleswig-Holstein

Status: in progress (95 of 128 words straight from the key, 74.2%; F.T. 1731/971 is under 60%, and F.T. 1653/972 on the same key is not transcribed)
Key recovered from ciphertext-only by Bryce Adams (issue #4908, 29 December 2026), CC BY 4.0; code MIT.

[Transcription](transcription.txt) · [key](key.tsv) · [key for the script](key.json) · [output of the key](decryption.txt) · [German](reading.md) · [English](translation.md) · [words](words.tsv) · [script](decode.py)

## The messages

US National Archives, RG 242, microfilm T1022, roll 2947 (NAID 338606843), frames [404](https://catalog.archives.gov/id/338606843?objectPage=404), [405](https://catalog.archives.gov/id/338606843?objectPage=405), [406](https://catalog.archives.gov/id/338606843?objectPage=406), [407](https://catalog.archives.gov/id/338606843?objectPage=407) and [411](https://catalog.archives.gov/id/338606843?objectPage=411): the handwritten W/T log of the Linienschiff Schleswig-Holstein in the western Baltic, 9 August 1939, 1417 to 1731. Peacetime traffic: a request to the firm Kreiselgeräte, two messages on the Italians and the Gefechtspistole, a berth at Scharbeutz, torpedoes.

| Message | Frame | Letters | Words | Straight from the key |
|---|---|---|---|---|
| F.T. 1417/962 | 406 | 256 | 37 | 32 (86.5%) |
| F.T. 1504 | 405 | 160 | 30 | 20 (66.7%) |
| F.T. 1447 | 404 | 188 (and 12 that do not read) | 39 | 30 (76.9%) |
| F.T. 1602 | 407 | 52 | 10 | 6 (60.0%) |
| F.T. 1731/971 | 411 | 92 | 12 | 7 (58.3%) |
| Together | | 748 | 128 | 95 (74.2%) |

`python decode.py --check` gives the counts of words.tsv (95 of 126; the two words of F.T. 1447 groups 29 to 31 are added by hand, see below). A word counts only when every letter comes from the key; stops (X), commas (K) and the filling letters SI at the end of F.T. 1417 are not words. A word spelled short by the sender (SIBEN, VIR, ERBITE) counts as it was sent. F.T. 1447 lost a group in reception: groups 29 to 31 do not read, and groups 32 to 52 read from start OUW, which is OPG moved on 120 places. Those 12 letters are counted as two words not read.

## The key

Enigma with three wheels, reflector B, wheels II, IV, III from left to right, rings A S A, eleven plugs: AD BP EO FT HJ IX KQ LV NS RY UZ. Starts in key.json.

- **What the letters fix:** wheels, middle and right ring and plugs. The left ring cannot be found; A is a convention. The finder ranks the middle ring S first of all 676 middle and right rings, with three steps of the middle wheel inside messages (F.T. 1417 at letter 113, F.T. 1602 at 28, F.T. 1653/972 at 114).
- **How it was found, by the finder:** a blind search of the 60 orders of wheels I to V on the first 220 letters of F.T. 1417, transcribed before any key was known, gave the wheels, rings, start LEN and ten plugs; the eleventh (KQ) came from three messages together. The program is not public.
- **Test in the review:** our own simulator (decode.py, and a second one in the review notes) gives the finder's output for all six texts letter for letter.

## Transcription doubts

- The posted ciphertext was compared again with the master scans after the key was known (37 letters changed in F.T. 1417, 24 in F.T. 1504, 31 in F.T. 1447, 7 in F.T. 1602, 18 in F.T. 1731), by the finder. So the letters of the doubtful shapes were chosen with the key in view. The finder kept clear-ink slips as written (for example *BAUMUERO*, *KREIH*, *TUNM*, *KEGNE*).
- Review, 29 December 2026: frame 406 compared on the master TIFF at about a quarter of full size, 64 groups (256 letters) of F.T. 1417. 5 letters read otherwise in the review (group 2 *cytt* or *cytl*, 19 *fuyt* or *fuyl*, 40 *xrjv* or *xrgv*, 41 *xqcd* or *rqcd*, 61 *wrxb* or *wrxk*); each time the file has the letter the key needs. All are pairs this hand confuses (t/l, g/j, r/x, b/k). Frames 404, 405, 407 and 411 were looked over at reduced size only.
- F.T. 1602, groups 5 to 8: a struck false start and a gap in row 2 of the log; 16 letters do not read.

## Doubts in the reading

- What *Ko.* and *Na.* in F.T. 1417 stand for is not known. *Rütteleinrichtung* is a vibrating device on turret Anton; *Mat. 7 A* is not explained.
- F.T. 1447 and F.T. 1504: references (B.d.P. message of 7 August, OKM M M A 4, 4829 secret) as the finder reads them; the dropped group leaves a gap in the middle of F.T. 1447.
- F.T. 1731/971: the end (*TORPE X GDL*) is not read; *GDL* may be a signature.

## Prior work

No reading, key or clear text of these messages found by the finder, nor in the catalogue, research/ or the issues (review, 29 December 2026). `research/hunt_2026-12-22/nara_242c/README.md` lists roll 2947 frames 405 to 497 as not yet transcribed. British decrypts were not searched.

## Remaining gaps

- 33 words of the five messages (mended letters and holes) - blocker: no-key-material; wrong letters in the log, no second copy known
- F.T. 1731/971 under 60% - blocker: no-key-material; the end does not read
- F.T. 1653/972 (34 groups, frame 411) - blocker: workable; on the same key by the finder, only its tail was posted
- F.T. 1447 groups 29 to 31 - blocker: no-key-material; a group lost in reception

## Escalation

- [ ] siblings: F.T. 1653/972 of the same day not transcribed in full; other messages of 9-10 August in the log not searched for this key
- [ ] clear-pages: the war diary of the Schleswig-Holstein for 9 August 1939 (roll 2946) not compared
- [x] known-keys: no key list for August 1939 known in print
- [ ] print: British decrypts not looked for
- [x] key-rebuild: whole key recovered (left ring a convention)
- [x] retry: the finder looked again at the letters on the master scans
