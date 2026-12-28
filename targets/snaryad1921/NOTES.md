# Sevastopol to Moscow, radiogram no. 118/12/ch, 3 January 1921 (catalogue 13096)

Status: in progress. Read in part: 4 of 10 cipher words come out as the figures stand (40.0%).

## Document

CAW-WBH, NDWP Division II, I.301.8.665, part 2, PDF pp. 65-66. [Scan](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=65). A Polish radio station took it down. 28 groups between clear Russian words in Latin letters (`clear_text.md`). The review compared the 28 groups with the scan: all agree. The catalogue counted 27 groups; there is one more, of five figures (23073). The clear words are partly garbled. The review reads three of them otherwise than the copy: *snarkdsnaräd*, *wzrywü* (line 3) and *obznablüde iä* (line 10), perhaps *без наблюдения*, “without supervision”. The address looks like that of `more1920`: ЦУС, Чрезкомвзрыв.

## Key

Subtract 128732 and 237821 in turn (`added` A and B in `transcription.tsv`), as whole numbers. Start again with 128732 after every clear passage. The rest is three pairs from 01 to 29, read in the table of the key word **СНАРЯД** (`key.tsv`). The table rule is that of the Polish cipher bureau (`targets/moskva1920`). There is no *й*; *и* serves for it. The last group of a passage has two letters: only its first four figures carry the added number, and 33 follows as it is (`end` = short). The contributor found this rule; it removes a false *к* at two places in the earlier draft.

This project found the key word on 23 December 2026 and drafted the passages (`research/hunt_2026-12-23/wbh_x4/held.json`). `targets/moskva1920` and `targets/dubinushka1920` use the same added numbers with other key words.

`python decode.py` writes `decryption.txt` and counts the words. Pairs above 29 stand in braces.

## Remaining gaps

- six garbled words - blocker: workable; wrong figures in five groups, one figure missing in a sixth; seen the same on the scan by the review; a second reception has not been looked for
- several clear words and the address - blocker: workable; spelling of the Polish operator and radio interference

## Escalation

- [x] siblings - three other messages with the same added numbers
- [x] clear-pages - the clear words were copied; no decipherment on the sheets
- [x] known-keys - the key words of the other messages do not fit
- [ ] print - Soviet sources on Sevastopol of that winter not searched
- [x] key-rebuild - the table is complete
- [x] retry - the garbled groups seen again on the scan

## Credit

Vincent Johansson, with Google Gemini (issue #4772, MIT licence): transcription, text, translation. The Polish cipher bureau of 1920: the added numbers and the table rule. This project: find, key word, draft. No person has checked the reading. The scan is not licensed with this folder.
