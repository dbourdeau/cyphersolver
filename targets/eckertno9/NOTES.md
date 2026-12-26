# War Department telegrams of 1863-64 in Cipher Book No. 9 (Eckert Papers, mssEC 04, 16 and 17)

Status: read (158 of 159 code words, 99.4%), with the War Department's own code book. Contributed by Joshua Farrow, with Claude (issues #4096, #4103, #4104).

Huntington Library, San Marino, Thomas T. Eckert Papers, mssEC 04, 16 and 17: ledgers of telegrams received and sent, with the code words left in and the words in reading order. Pages: `https://hdl.huntington.org/digital/collection/p16003coll11/id/<item>`. Twenty-one telegrams, chosen by the contributor for their subjects; none is in `eckert1862`, `eckertdana1864`, `eckertno3`, `eckertsent1864` or `eckertsent1865`.

| | telegrams | words | code words | given by the book |
|---|---|---|---|---|
| no clear copy found (T1-T6, O1, O3, A1, A2, N3) | 11 | 680 | 54 | 53 |
| a clear copy or draft survives (C1-C4, O2, O4, G2, N1, N2, R2) | 10 | 717 | 105 | 105 |
| all | 21 | 1,397 | 159 | 158 |

**Little was hidden.** Nine words in ten stand in clear; the code covers names, places, ranks, hours and a few plain words such as spy and arrest.

Readings: `reading/no_clear_copy.md`, `reading/clear_copy.md`. `python decode.py --check` makes the look-up and the counts again (`work/counts.tsv`).

## The key

Cipher Book No. 9, printed whole by W. R. Plum, *The Military Telegraph during the Civil War* (1882), vol. 1, pp. 370-377. `work/key.tsv` holds the words used here. The maintainers looked for each in the scan text of Plum (archive.org, cu31924092908742): all stand there but Jasper, which the scan text has lost. The book itself is mssEC 67 (`eckert1862/key_book9_mssEC67.tsv`).

Spellings that differ from the print: Francis for Frances (C1, T5), Bennett for Bennet (C4). Plum prints Catherine, mssEC 67 has Catharine; both occur here. *Argus* (T2) is not in the list. The contributor takes it for Schenck, because a telegram to Argus of 4 July 1863 is printed as Lincoln to Schenck (Official Records I/27/3, p. 528; not checked by the maintainers).

**Test.** In the ten telegrams with a clear copy or draft every code word agrees with it. C4 is timed 10.25 a.m. in the clear copy and 10.30 in code.

## What they say

These are accusations and rumours of the time. They prove nothing against the persons named.

- **T1**, Stanton to Colonel Fish at Baltimore: care with deserters and a trunk sent by Colonel Schley. The contributor found Stanton's longer warnings of the same day in print (Official Records II/5, pp. 748-750).
- **T2**, Provost Marshal General Fry to Baltimore: close the Chestnut Hill Seminary, whose principal had written that all his pupils were for the South. Whether it was done is not known.
- **T3**, Hardie to Kelley: send Colonel McReynolds of Martinsburg to Washington under arrest.
- **T4, T5**, Halleck: arrest Mrs. Brady and her daughter, then report who passed them. In clear, on 17 November, Sullivan reported letters that vouched for her loyalty (mssEC 08, item 5489; contributor).
- **T6**, Butler: arrest William H. Lane, a runner or broker enlisting men for the Sixteenth New York Artillery.
- **O1-O4**, Halleck and Foster: two Black regiments, one at Baltimore and one in Pennsylvania, offered for Fort Monroe. The contributor takes them for the 4th and 6th U.S. Colored Infantry; the telegrams give no numbers.
- **G2**, Stanton to Meigs: meet Mr. Stager at the Galt House, Louisville. Stanton was going there himself to give Grant the new command; his telegram to Dana says so (`eckertdana1864`, NOTES).
- **A1, A2**, Gaither to Mowry: how many cars can be altered to the five-foot gauge, in confidence, while two corps were about to go to Chattanooga by rail.
- **N1, N2**, two newspapermen, Fulton of the *Baltimore American* and Coffin ("Carleton") of the *Boston Journal*, on the failed attack on Charleston. **N3**, two operators on news from Suffolk and Charleston. **R2**, the press on the fighting at Suffolk.
- **C1-C4**: Dix on his spy Crawford, paid by the profit on tobacco; Foster and Rosecrans on Celeste Swartz.

## Left out of the count

- **X1**, mssEC 04 p. 92 (item 4241), Peck to Admiral Lee, 15 April 1863: 50 words, no code word, still in route order. Printed in Naval Official Records I/8, p. 728 (as reported). The contributor's rule was run again and uses all 50 words. Join each word of lines 1-5 with the word five lines below; take the 25 pairs by column 5 1 3 2 4, 4 2 3 1 5, 5 1 3 2 4, 4 2 3 1 5, 5 1 3 2 4, with upper line 4 2 3 3 2, 4 1 5 5 1, 5 1 4 2 3, 5 5 1 4 2, 3 3 2 4 1; read them by turns downwards and upwards.
- **P1**, mssEC 17 p. 133 (item 9441), F. F. Low to Governor Stanford, 20 March 1863: not in Book No. 9 but in a "California" code of which no copy is known. By the contributor's comparison with three printed telegrams of Lincoln (items 8321, 8336, 8423): Nugget = California, Camden = San Francisco, Ida = Washington, Queen = A. Lincoln; Monarchs = batteries is likely. Clifton and Georgiana stay open. Not checked against the prints by the maintainers.
- **G1**, Stanton to Dana, 17 October 1863: another book; it is in `eckertdana1864`, NOTES.

## Transcription doubts

- T1 `pass` - read: pass; checked: image (item 8275), decode ("that some of the parties may not pass under that guise"); the volunteers' text has "pop"
- N1 `within` - read: within; checked: image (by the contributor's AI model only), decode, the clear copy; the volunteers' text has "another"
- N3 `tend` - read: tend, for "send"; checked: image (by the contributor's AI model only), decode ("send me short message")

## Images checked

Items 8275 (T1), 4418 (T6) and 4241 (R2, X1) were compared with the text by the maintainers' AI agent and agree. For G2 the draft on NARA M473 roll 83, frame 770, was seen and has the same text. All 21 were compared word by word with the volunteers' text on the item records; the differences are the first two above and small spellings. The contributor's AI models read every page on the image.

## Remaining gaps

- **Argus (T2), the person addressed at Baltimore** (blocker: no-key-material). Not in the book. General Schenck, by a printed telegram to the same cover name.

## Escalation

- [x] siblings - the other telegrams to Argus and the exchanges around each telegram, by the contributor
- [ ] clear-pages - clear copies were found for ten; the War Department's telegram books (National Archives, RG 107, M473) were not searched for the other eleven
- [x] known-keys - Books Nos. 1, 2, 5 and 9 are held; No. 9 fits
- [x] print - see Prior art
- [x] key-rebuild - not needed
- [x] retry - a second AI agent of the contributor copied and decoded the telegrams again

## Prior art

Not found in print for the eleven by the contributor: HathiTrust full text by phrases from each, scans of most Official Records volumes for 1862-64, the naval records, undeciphered.ca and other books named in the issues. The maintainers made one web search, for T2, and found nothing. The ten others could already be read in the volunteers' text of the clear copies or, for G2, in Stanton's draft. Crawford's story is told from other papers by Edwin Fishel, *The Secret War for the Union* (1996), pp. 333, 340-341. Not seen: the newspapers of April 1863, Halleck's own telegram books.

## Provenance and licence

Readings, notes and the marking of the text by Joshua Farrow (warrofua), with Claude, CC BY 4.0 (stated in issues #4103 and #4104, and in #3719 for all of the contributor's issues). The licence does not cover the ledger text, which rests on the transcription by the volunteers of *Decoding the Civil War*. Terms of the Library: see `eckert1862/NOTES.md`. Images: The Huntington Library; none is in this folder. Filed by the maintainers. No person has checked the readings.
