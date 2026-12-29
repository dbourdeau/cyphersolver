# gryf1939: naval Enigma messages of 3 September 1939 in the W/T log of the Schleswig-Holstein (Gryf and Wicher at Hela)

Status: in progress (five messages counted, 160 of 187 words straight from the key, 85.6%; F.T. 1115/62 of the same report is not transcribed, F.T. 0614/52 and 1103/59 do not read)
Key recovered from ciphertext-only by Bryce Adams (issue #4919, 29 December 2026), CC BY 4.0; code MIT.

[Transcription](transcription.txt) · [key](key.tsv) · [key for the script](key.json) · [output of the key](decryption.txt) · [German](reading.md) · [English](translation.md) · [words](words.tsv) · [script](decode.py)

## The messages

US National Archives, RG 242, microfilm T1022, roll 2947 (NAID 338606843), frames [259](https://catalog.archives.gov/id/338606843?objectPage=259) to [268](https://catalog.archives.gov/id/338606843?objectPage=268): the handwritten W/T log of the Linienschiff Schleswig-Holstein at Danzig, 3 September 1939, 0614 to 1153.

| Message | Frames | Letters | Words | Straight from the key |
|---|---|---|---|---|
| F.T. 0647/53, Gruppe Ost: morning reconnaissance of the Bay of Danzig | 259-260 | 292 | 44 | 37 (84.1%) |
| F.T. 0714/54, M.A.F. Pillau: positions of Gryf and Wicher in Hela harbour | 260-261 | 204 | 46 | 43 (93.5%) |
| F.T. 1045/60, Schleswig-Holstein to Gruppe Ost: situation report, first part | 263-264 | 212 | 41 | 38 (92.7%) |
| F.T. 1138/61, the same report, item 3 | 264-265 | 124 | 19 | 13 (68.4%) |
| F.T. 1153/63, the same report, items 3 and 4 | 267-268 | 256 | 37 | 29 (78.4%) |
| Together | | 1088 | 187 | 160 (85.6%) |
| F.T. 0614/52 | 259 | 76 | | does not read |

`python decode.py --check` gives the counts. A word counts only when every letter comes from the key; stops (X), commas (K) and the letters that fill the last group (HK, KD, MS) are left out. A word spelled short by the sender (SIBEN, FUNF, NUL) counts as it was sent, and so does BBB (B, for *Beobachtung*, sent three times). F.T. 1103/59 (frame 263, 40 groups) is on the same day; the finder's two starts for it do not give German and it is not in the folder. F.T. 1115/62 (80 groups, ends on frame 267) is not transcribed: F.T. 1138/61 opens *FORT 1115*, so it is taken as the second part of the report.

## The key

Enigma with three wheels, reflector B, wheels I, IV, II from left to right, rings A D E, six plugs: AW CF EZ IY LP RU. Starts in key.json.

- **How it was found, by the finder:** a blind search of the 60 orders of wheels I to V on the first 276 letters of F.T. 0647/53, transcribed before the key was known (the finder gives SHA-256 sums of that copy in the issue). The middle ring is fixed by two steps of the middle wheel inside messages. The program is not public.
- **Test in the review:** our own simulator (decode.py) gives the finder's output for all six texts letter for letter.
- **The key of 2 September does not read here:** F.T. 1700/39 of 2 September does not read on this key (the finder). The war keys came into force on 2 September at 1200 (fdu1939, NOTES).

## Clear text

Anlage 48 of the war diary of the Schleswig-Holstein (NARA T1022, roll 2946, frames [72](https://catalog.archives.gov/id/338606155?objectPage=72) and [73](https://catalog.archives.gov/id/338606155?objectPage=73)), seen on the master scans in the review, 29 December 2026. It is a typed message form, marked enciphered, handed in at 2400 on 2 September 1939 to Marinegruppenkommando Ost, and sent by teleprinter: the situation report of 2 September, 2100. The finder found it and transcribed it. The passages that match:

- F.T. 1045/60: *Lagebericht 2. 9. 2100 Uhr. 1. Auf Westerplatte polnische Besatzung*
- F.T. 1138/61: *Beschuss polnischer Stellungen mit S.A. und M.A. bei Hoch-Redlau und Wittomin unterstützt.* The radio message writes *schwerer und mittlerer Artillerie* in full.
- F.T. 1153/63: *Beschuss Hoch-Redlau nach Beobachtung vorgeschobener eigener B.-Stellen wirkungsvoll. Wirkung Beschuss Raum Wittomin unbekannt, doch Treffer im Ort beobachtet. 4. Bei vorgeschobener eigener B.-Stelle Landungsfunkstelle zerschossen, sowie 1 Toter u. 1 Verwundeten Verlust.*

So the clear text confirms the key from outside. The wording differs in small points, so words with a wrong letter are not counted as read from it. If they were (the clerk's-slip rule), F.T. 1138/61 and 1153/63 would stand higher.

## Transcription doubts

- The first copy was compared again with the master scans after the key was known (33 letters changed in F.T. 0647/53), by the finder; so doubtful shapes were settled with the key in view. The finder corrected F.T. 0714/54 and 1045/60 on 29 December (posts of 05:11 and 11:42 UTC).
- Review, 29 December 2026, frames 261, 263, 264, 265, 267 and 268 on the master TIFFs at full size. In this hand (Diekmann) *v* closes to a loop and *w* stays open, *f* has a crossbar and *h* has none, and *u* has a bar. The key was known, so this is not a blind reading; the shapes were written down before the key was applied to them.
  - F.T. 0714/54, last 11 groups: *pgvx*, *qgvj* and *ahhv* stand, and *gxqg* is right, as the finder now has it. Changed: *jgtn* to *jgrw* (the finder: *jgtw*) and *fjbf* to *fjbh*. The word SIEBEN then has a wrong letter (WIEBEN).
  - F.T. 1045/60: the finder's corrections of groups 25 to 32, 41 and 47 stand; the log repeats four of these groups (*kbvy*, *gpvg*, *uqyi*, *ugoc*). Body group 3 is *esqr* in the text and *ehqr* in five repeats on frame 264 (*w5 ehqr*); *ehqr* is used and gives VON.
  - F.T. 1045/60, body group 8 has five letters, *alkqw*. The finder leaves out the *a*. HOLSTEIN rests on that choice, so it is not counted.
  - F.T. 1138/61: from the finder's copy, except *josp* to *jvep* and *oloq* to *oleq*. Body group 23 has a barred *u* (*fusf*) in the text and *fwsf* in the repeats on frame 265; *fwsf* is used.
  - F.T. 1153/63: the finder's copy gives 14 of 32 words by the finder's own count. The copy here is the review's own; it differs from the finder's in 30 letters, most of them *v*/*w*, *h*/*f*/*j*, *o*/*v*, *y*/*z* and *r*/*t*. The second indicator group reads *geph* (the finder: *gdpj*); it does not touch the text.
  - F.T. 0647/53 and 0614/52 were not compared at full size.
- F.T. 0614/52, group 14: one letter not read (`?`).

## Doubts in the reading

- F.T. 0647/53: the address (*FDTKT KFDMMM*) is taken as F.d.T., F.d.M. *RTI BOOTE* and *TUIESERES* (größeres) are holes.
- F.T. 0714/54: the positions are read as 54° 36' 56" N, 18° 47' 28" E (Gryf) and 54° 36' 58" N, 18° 47' 11" E (Wicher), where 47 is logged as VIER WIEBEN and 11 as DINS EINS (one wrong letter each).
- F.T. 1045/60: *ENTSTELLE SIEBEN ZWO MUSS HEISSEN* is a correction to an earlier message (group 72 is garbled and must read ...); the form of the first word is not settled.
- F.T. 1138/61: *FORT EINS EINS EINS FUENF* is taken as the number of the part before, 1115; F.T. 1153/63 opens its bracket with *FORT EINS EINS DREI ACHT*, 1138.
- That the two ships were sunk at Hela on 3 September is history, not in the messages.

## Prior work

No reading or key of these messages found by the finder, nor in the catalogue, research/ or the issues (review, 29 December 2026); `research/hunt_2026-12-22/nara_242c/README.md` lists roll 2947 frames 233 to 302 as not yet transcribed. British decrypts were not searched.

## Remaining gaps

- 27 words of the five counted messages - blocker: no-key-material; wrong letters in the log
- F.T. 1115/62 (80 groups, to frame 267) - blocker: workable; not transcribed, the key and the clear text (Anlage 48, items 1 to 3) are at hand
- F.T. 0614/52 and 1103/59 - blocker: workable; heavily garbled in the log, starts not settled

## Escalation

- [ ] siblings: F.T. 1153/63 and 1138/61 done; F.T. 1115/62 not transcribed; other messages of 3 September in the log not searched
- [x] clear-pages: Anlage 48 (roll 2946, frames 72-73) compared; matches three messages
- [x] known-keys: no key list for September 1939 known in print
- [ ] print: British decrypts not looked for
- [x] key-rebuild: whole key recovered (left ring a convention)
- [x] retry: the finder looked again at the letters on the master scans
