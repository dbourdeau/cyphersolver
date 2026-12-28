# War Department telegrams of 1862-64 in Cipher Book No. 9 (Eckert Papers, mssEC 04, 16 and 17)

Status: read (193 of 193 code words), with the War Department's own code book. Contributed by Joshua Farrow, with Claude (issues #4096, #4103, #4104, #4227, #4249).

Huntington Library, San Marino, Thomas T. Eckert Papers, mssEC 04, 16 and 17: ledgers of telegrams received and sent, with the code words left in and the words in reading order. Pages: `https://hdl.huntington.org/digital/collection/p16003coll11/id/<item>`. Twenty-nine telegrams, chosen by the contributor for their subjects; none is in `eckert1862`, `eckertdana1864`, `eckertno3`, `eckertsent1864` or `eckertsent1865`.

| | telegrams | words | code words | with a value |
|---|---|---|---|---|
| no clear copy found (T6, A1, A2, N3, W1) | 5 | 244 | 20 | 20 |
| a clear copy or draft survives (T1-T5, C1-C4, O1-O4, G2, N1, N2, R2, W2-W8) | 24 | 1,543 | 173 | 173 |
| all | 29 | 1,787 | 193 | 193 |

The book gives 191 of the 193. The other two are *Argus* (T2) and *Ague* (W2), each from the clear text of the same telegram.

**The drafts (added later on 26 Dec 2026).** The War Department's own drafts of T1-T5 stand in clear on National Archives film M473, and the drafts of O1, O3 and W3-W8 too. So those texts are not new as texts. The contributor found the frames after the first filing; before that T1-T5 were listed here as having no clear copy.

**Little was hidden.** Nine words in ten stand in clear; the code covers names, places, ranks, hours and a few plain words such as spy and arrest.

Readings: `reading/no_clear_copy.md`, `reading/clear_copy.md`. `python decode.py --check` makes the look-up and the counts again (`work/counts.tsv`).

## The key

Cipher Book No. 9, printed whole by W. R. Plum, *The Military Telegraph during the Civil War* (1882), vol. 1, pp. 370-377. `work/key.tsv` holds the words used here. The maintainers looked for each in the scan text of Plum (archive.org, cu31924092908742): all stand there but Jasper, which the scan text has lost. The book itself is mssEC 67 (`eckert1862/key_book9_mssEC67.tsv`).

Spellings that differ from the print: Francis for Frances (C1, T5), Bennett for Bennet (C4). Plum prints Catherine, mssEC 67 has Catharine; both occur here. *Argus* (T2) is not in the list. It is General Schenck: Fry's draft is addressed "Major General Schenck, Commanding, Baltimore" (M473 roll 83, frame 543; seen by the maintainers' AI agent). A telegram to Argus of 4 July 1863 is also printed as Lincoln to Schenck (Official Records I/27/3, p. 528; reported by the contributor). *Ague* (W2) is not in the list either. It is Meade: the clear copy of the same telegram (mssEC 08, item 5421) has "Gen'l Meade".

**Test.** In the 24 telegrams with a clear copy or draft every code word that has a counterpart there agrees with it. C4 is timed 10.25 a.m. in the clear copy and 10.30 in code. In W3 the code has Brigadier General and the draft "Genl".

### Where the drafts are

`https://catalog.archives.gov/iiif/3/lz%2Fdc-metro%2Frg-107%2F301638%2FM473%2FM473-083%2FM473-083-0543.jpg/full/900,/0/default.jpg` is roll 83, frame 543. Frames marked * were seen by the maintainers' AI agent; the others are as the contributor gives them.

| telegram | roll/frame | remark |
|---|---|---|
| T1 | 82/570 | addressed to "Relay House" (in pencil), not Baltimore; stamp COPIED |
| T2 | 83/543* and 544 | addressed to General Schenck; marked "Cipher" |
| T3 | 83/561 | stamp COPIED |
| T4 | 15/307 | "They should be arrested. & held"; the ledger leaves out "& held" |
| T5 | 15/312 | |
| O1 | 15/104* | word for word, 3.45 p.m.; stamp WAR RECORDS PRINTED |
| O3 | 15/174* | word for word, 11.30 a.m.; the same stamp |
| W3 | 15/226 | "Genl Sanborn"; the hour in pencil is 11.40 a.m., in the ledger noon |
| W4 | 15/411* | word for word, 3 p.m. |
| W5 | 82/316 | |
| W6 | 83/391 | |
| W7 | 84/716* | "Parrish & Co"; "sent you", in the ledger "sent to you" |
| W8 | 15/410* | word for word, 12.30 p.m.; frame found by the maintainers' AI agent |
| G2 | 83/770* | |

COPIED is a stamp of the War Records Office, which printed the Official Records. So a print of T1 and T3 is possible, although none was found. The stamp PRINTED on O1 and O3 is no proof either: M. P. Musick ([*Prologue* 27/3, 1995](https://www.archives.gov/publications/prologue/1995/fall/honorable-reports-1.html), as quoted by the contributor) says that none of these stamps guarantees publication, and the contributor did not find the two telegrams in Official Records I/29/2, I/51/1 and III/3.

**Searched on the film without a draft** (contributor, 27 December 2026, with Gemini and Codex; not repeated by the maintainers):

- T6: the volume of Fort Monroe for 20 November 1863 to 29 January 1864 is missing (the pamphlet of the film, roll 54, frame 15). Roll 144, frames 135-150, does not have it.
- A1, A2: not on roll 83 (frames 531-545) or in the index of roll 266. But three answers of Mowry to Gaither of 25 September 1863 stand in clear on roll 182, frames 694 (two) and 769: cars per day, axles, and ten new cars of five-foot gauge. They support the names, the date and the subject.
- N3: not on rolls 62, 82 and 108 for 12 April 1863, nor on two pages of roll 261 that its index gives for Horner and Sheldon.
- W1: not on roll 55 (frames 816-824) or roll 60 (frames 711-722).

## What they say

These are accusations and rumours of the time. They prove nothing against the persons named.

- **T1**, Stanton to Colonel Fish (the draft has Relay House, the first filing had Baltimore): care with deserters and a trunk sent by Colonel Schley. The contributor found Stanton's longer warnings of the same day in print (Official Records II/5, pp. 748-750).
- **T2**, Provost Marshal General Fry to Baltimore: close the Chestnut Hill Seminary, whose principal had written that all his pupils were for the South. Whether it was done is not known.
- **T3**, Hardie to Kelley: send Colonel McReynolds of Martinsburg to Washington under arrest.
- **T4, T5**, Halleck: arrest Mrs. Brady and her daughter, then report who passed them. In clear, on 17 November, Sullivan reported letters that vouched for her loyalty (mssEC 08, item 5489; contributor).
- **T6**, Butler: arrest William H. Lane, a runner or broker enlisting men for the Sixteenth New York Artillery.
- **O1-O4**, Halleck and Foster: two Black regiments, one at Baltimore and one in Pennsylvania, offered for Fort Monroe. The contributor takes them for the 4th and 6th U.S. Colored Infantry; the telegrams give no numbers.
- **G2**, Stanton to Meigs: meet Mr. Stager at the Galt House, Louisville. Stanton was going there himself to give Grant the new command; his telegram to Dana says so (`eckertdana1864`, NOTES).
- **A1, A2**, Gaither to Mowry: how many cars can be altered to the five-foot gauge, in confidence, while two corps were about to go to Chattanooga by rail.
- **N1, N2**, two newspapermen, Fulton of the *Baltimore American* and Coffin ("Carleton") of the *Boston Journal*, on the failed attack on Charleston. **N3**, two operators on news from Suffolk and Charleston. **R2**, the press on the fighting at Suffolk.
  - Fulton's own letters are in print (contributor, 26 December 2026): *American and Commercial Advertiser*, Baltimore, 15 April 1863, p. 4, signed C. C. F. ([Google News archive](https://news.google.com/newspapers?nid=yIkSIh5mphAC&dat=18630415&printsec=frontpage&hl=en)). They have nearly everything that is in N1, so the wire sums up the whole series, most of it the letters of 10 April. The wire itself was not found there.
  - They support the code words of N1. "Captain Bragg" (for Briggs) is Fulton's own error, because the paper has it too.
- **W1**, Mansfield to Dix, 8 September 1862: the rebels are said to have crossed the upper Potomac with 27 batteries. Very probably General J. K. F. Mansfield, nine days before Antietam (contributor). The ledger page gives no year with it; the telegram before it is of "Sept 7 '62".
- **W2**, Foster at Fort Monroe asks whether Meade has resigned and Sickles has his command. The report was wrong.
- **W3**, Halleck to Schofield: free to change commands as he thinks best. By the contributor's reading of the Official Records (I/22/2) Schofield gave such orders the next day.
- **W4, W8**, Halleck to Thomas: he may suspend the railroad superintendent J. B. Anderson if it cannot wait; and Thomas's report was not given to the press from Washington.
- **W5**, Watson to Dix: may Victor Dumas, a bearer of dispatches, cross the lines? Dix answered the same day, in clear, that there was no objection to "the return of Mr Dumas to Richmond" (mssEC 07 p. 80, item 2562).
- **W6**, Hardie to Rosecrans: secret service money is on its way.
- **W7**, Dana to Dr. Magruder: a new contract for ice with Parish & Co., "closing the doors" that the first one left open "for possible fraud". The contributor connects it with *Parish v. United States*, 75 U.S. 489 (1869); not checked by the maintainers.
- **C1-C4**: Dix on his spy Crawford, paid by the profit on tobacco; Foster and Rosecrans on Celeste Swartz.

## Left out of the count

- **X1**, mssEC 04 p. 92 (item 4241), Peck to Admiral Lee, 15 April 1863: 50 words, no code word, still in route order. Printed in Naval Official Records I/8, p. 728 (as reported). The contributor's rule was run again and uses all 50 words. Join each word of lines 1-5 with the word five lines below; take the 25 pairs by column 5 1 3 2 4, 4 2 3 1 5, 5 1 3 2 4, 4 2 3 1 5, 5 1 3 2 4, with upper line 4 2 3 3 2, 4 1 5 5 1, 5 1 4 2 3, 5 5 1 4 2, 3 3 2 4 1; read them by turns downwards and upwards.
- **P1**, mssEC 17 p. 133 (item 9441), F. F. Low to Governor Stanford, 20 March 1863: not in Book No. 9 but in a "California" code of which no copy is known. By the contributor's comparison with three printed telegrams of Lincoln (items 8321, 8336, 8423): Nugget = California, Camden = San Francisco, Ida = Washington, Queen = A. Lincoln; Monarchs = batteries is likely. Clifton and Georgiana stay open. Now in its own folder with eleven more telegrams: `../eckertcalifornia` (issue #4253).
- **G1**, Stanton to Dana, 17 October 1863: another book; it is in `eckertdana1864`, NOTES.

## Transcription doubts

- T1 `pass` - read: pass; checked: image (item 8275), decode ("that some of the parties may not pass under that guise"); the volunteers' text has "pop"
- N1 `within` - read: within; checked: image (by the contributor's AI model only), decode, the clear copy; the volunteers' text has "another"
- N3 `tend` - read: tend, for "send"; checked: image (by the contributor's AI model only), decode ("send me short message")

## Images checked

For the telegrams added from #4227 and #4249 the maintainers' AI agent compared the text with the volunteers' text on the item records: the only differences of sense are "Adorn" for the volunteers' "Adam" (W1, the contributor's reading of the image) and "here" for "him" (W8, where the draft has "here"). The ledger images of W1-W8 were not opened. Seven drafts were seen (table above, *).

Items 8275 (T1), 4418 (T6) and 4241 (R2, X1) were compared with the text by the maintainers' AI agent and agree. For G2 the draft on NARA M473 roll 83, frame 770, was seen and has the same text. The 21 telegrams of the first filing were compared word by word with the volunteers' text on the item records; the differences are the first two above and small spellings. The contributor's AI models read every page on the image.

## Remaining gaps

None. All 193 code words have a value.

## Escalation

- [x] siblings - the other telegrams to Argus and the exchanges around each telegram, by the contributor
- [x] clear-pages - clear copies or drafts were found for 24, fourteen of them on the film M473; for T6, A1, A2, N3 and W1 the film was searched and has none
- [x] known-keys - Books Nos. 1, 2, 5 and 9 are held; No. 9 fits
- [x] print - see Prior art
- [x] key-rebuild - not needed
- [x] retry - a second AI agent of the contributor copied and decoded the telegrams again

## Prior art

Not found in print by the contributor for T1-T6, O1, O3, A1, A2, N3 and W1-W8: HathiTrust full text by phrases from each, scans of most Official Records volumes for 1862-64, the naval records, undeciphered.ca and other books named in the issues. The maintainers made one web search, for T2, and found nothing. The others could already be read in the volunteers' text of the clear copies or, for G2, in Stanton's draft. T1-T5, O1, O3 and W3-W8 stand in clear in the drafts on the open film M473. For O1 the Official Records (I/29/2, pp. 230-231, as reported) print a later exchange of Foster and Stanton, of 25 September, on the Baltimore regiment. Crawford's story is told from other papers by Edwin Fishel, *The Secret War for the Union* (1996), pp. 333, 340-341. Newspapers, by the contributor: the Baltimore *American* of 14 April 1863 pp. 1 and 4, 15 April pp. 1 and 4 and 16 April p. 1 were read on a faint film; the other pages and 13 April were not. No print of N2 in the *Boston Journal* was found. One of Rowe's telegrams of 12 April 1863 that is not among the 29 here (items 4218-4219) begins like one in the *Tunkhannock Democrat* of [15 April 1863, p. 2](https://panewsarchive.psu.edu/lccn/sn86081912/1863-04-15/ed-1/seq-2.pdf); only the opening was compared. The *New York Times* and *Tribune* were not seen. The maintainers did not open the newspapers.

## A draft for Venus (27 December 2026, issue #4249)

Item 9453, mssEC 17 p. 145, 11 May 1863, is not one of the telegrams counted here. "For Venus Charles Anderson Cincin" stands in the draft as
"Col Charles Anderson, Cincinnatti Ohio" (M473 roll 134, frame 127, signed J. B. Fry): Venus = Colonel, as the code book prints it. Venus is the only code word
in the telegram. Found by Joshua Farrow; the maintainers' AI agent opened both pictures and they agree word for word.

## Provenance and licence

Readings, notes and the marking of the text by Joshua Farrow (warrofua), with Claude, CC BY 4.0 (stated in issues #4103, #4104, #4227 and #4249, and in #3719 for all of the contributor's issues). The licence does not cover the ledger text, which rests on the transcription by the volunteers of *Decoding the Civil War*. Terms of the Library: see `eckert1862/NOTES.md`. Images: The Huntington Library; none is in this folder. Filed by the maintainers. No person has checked the readings.
