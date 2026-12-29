# gryf1939: naval Enigma messages of 3 September 1939 in the W/T log of the Schleswig-Holstein (Gryf and Wicher at Hela)

Status: in progress (three messages counted, 111 of 135 words straight from the key, 82.2%; F.T. 1153/63 and 1138 are transcribed only in part, F.T. 0614/52 and 1103/59 do not read)
Key recovered from ciphertext-only by Bryce Adams (issue #4919, 29 December 2026), CC BY 4.0; code MIT.

[Transcription](transcription.txt) · [key](key.tsv) · [key for the script](key.json) · [output of the key](decryption.txt) · [German](reading.md) · [English](translation.md) · [words](words.tsv) · [script](decode.py)

## The messages

US National Archives, RG 242, microfilm T1022, roll 2947 (NAID 338606843), frames [259](https://catalog.archives.gov/id/338606843?objectPage=259) to [268](https://catalog.archives.gov/id/338606843?objectPage=268): the handwritten W/T log of the Linienschiff Schleswig-Holstein at Danzig, 3 September 1939, 0614 to 1153.

| Message | Frames | Letters | Words | Straight from the key |
|---|---|---|---|---|
| F.T. 0647/53, Gruppe Ost: morning reconnaissance of the Bay of Danzig | 259-260 | 292 | 45 | 37 (82.2%) |
| F.T. 0714/54, M.A.F. Pillau: positions of Gryf and Wicher in Hela harbour | 260-261 | 204 | 47 | 43 (91.5%) |
| F.T. 1045/60, Schleswig-Holstein to Gruppe Ost: situation report | 263-264 | 212 | 43 | 31 (72.1%) |
| Together | | 708 | 135 | 111 (82.2%) |
| F.T. 1153/63 (68 groups; first 21 transcribed) | 268 | 84 | | not counted |
| F.T. 1138 (35 groups; first 10 transcribed) | 264 | 40 | | not counted |
| F.T. 0614/52 | 259 | 76 | | does not read |

`python decode.py --check` gives the counts. A word counts only when every letter comes from the key; stops (X), commas (K) and the end groups HK and KS are left out. A word spelled short by the sender (SIBEN, FUNF, NUL) counts as it was sent. F.T. 1103/59 (frame 263, 40 groups) is on the same day; the finder's two starts for it do not give German and it is not in the folder.

## The key

Enigma with three wheels, reflector B, wheels I, IV, II from left to right, rings A D E, six plugs: AW CF EZ IY LP RU. Starts in key.json.

- **How it was found, by the finder:** a blind search of the 60 orders of wheels I to V on the first 276 letters of F.T. 0647/53, transcribed before the key was known (the finder gives SHA-256 sums of that copy in the issue). The middle ring is fixed by two steps of the middle wheel inside messages. The program is not public.
- **Test in the review:** our own simulator (decode.py) gives the finder's output for all six texts letter for letter.
- **The key of 2 September does not read here:** F.T. 1700/39 of 2 September does not read on this key (the finder). The war keys came into force on 2 September at 1200 (fdu1939, NOTES).

## Clear text

The finder writes that F.T. 1045/60 and the parts of 1138 and 1153/63 agree word for word with Anlage 48 of the war diary of the Schleswig-Holstein (roll 2946, frames 72-73), the situation report of 2 September, 2100. Not seen in the review. The review read frame 268 at reduced size: with this key the whole of F.T. 1153/63 gives German well past the 21 groups posted (*... VORGESCHOBENER B-STELLE WIRKUNGSVOLL X WIRKUNG BESCHUSSRAUM ... UNBEKANNT ... FUNKSTELLE ZERSCHOSSEN ...*, from a quick copy with errors), and so does F.T. 1138 (*FORT EINS EINS EINS ... SCHUSS POLNISCHE ...*).

## Transcription doubts

- The posted ciphertext was compared again with the master scans after the key was known (33 letters changed in F.T. 0647/53), by the finder; so doubtful shapes were settled with the key in view.
- Review, 29 December 2026: frame 261 compared on the master TIFF at about a quarter of full size, the last 14 groups of F.T. 0714/54 (56 letters). 5 letters read otherwise in the review (*pgwx* for *pgvx*, *qgwj* for *qgvj*, *gxqg* for *yxqg*, *jgtw* for *jgtn*, *afhw* for *ahhm*); each time the file has the letter the key needs. The pairs (w/v, g/y, w/n, f/h, w/m) are confused in this hand. Frames 259, 260, 263, 264 and 268 looked over at reduced size.
- F.T. 0614/52, group 14: one letter not read (`?`).

## Doubts in the reading

- F.T. 0647/53: the address (*FDTKT KFDMMM*) is taken as F.d.T., F.d.M. *RTI BOOTE* and *TUIESERES* (größeres) are holes.
- F.T. 0714/54: the positions are read as 54° 36' 56" N, 18° 47' 28" E (Gryf) and 54° 36' 58" N, 18° 47' 11" E (Wicher), the last figure with one wrong letter.
- F.T. 1045/60: the middle (*KENUNTEPLESIEBENZVOKKMUISHCPSSZN*) does not read.
- That the two ships were sunk at Hela on 3 September is history, not in the messages.

## Prior work

No reading or key of these messages found by the finder, nor in the catalogue, research/ or the issues (review, 29 December 2026); `research/hunt_2026-12-22/nara_242c/README.md` lists roll 2947 frames 233 to 302 as not yet transcribed. British decrypts were not searched.

## Remaining gaps

- 24 words of the three counted messages - blocker: no-key-material; wrong letters in the log, no second copy known
- F.T. 1153/63 groups 22-68 and F.T. 1138 groups 11-35 - blocker: workable; the key reads them, not transcribed
- F.T. 0614/52 and 1103/59 - blocker: workable; heavily garbled in the log, starts not settled
- Anlage 48 of the war diary (roll 2946, frames 72-73) - blocker: workable; not compared in the review

## Escalation

- [ ] siblings: F.T. 1153/63 and 1138 to be transcribed in full; other messages of 3 September in the log not searched
- [ ] clear-pages: Anlage 48 (roll 2946) not compared in the review
- [x] known-keys: no key list for September 1939 known in print
- [ ] print: British decrypts not looked for
- [x] key-rebuild: whole key recovered (left ring a convention)
- [x] retry: the finder looked again at the letters on the master scans
