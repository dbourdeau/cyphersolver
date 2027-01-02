# saccharin1918: letter of a saccharin smuggler, Dresden police teaching board 8-9 (catalogue 11877)

Status: read in part, open avenues. 99 of 119 cipher words sure (83.2%); 19 probable, 1 not read. The key is not ours: it is written on the board.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The document

Forum Polizeigeschichte Sachsen, Dresden, inv. 8-9: a one-page letter pasted on a teaching board of the former Dresden Kriminalmuseum (1894-1945). The board says "Ein in Geheimschrift geschriebener Brief eines Süßstoffschmugglers" and gives the key. The museum notes that the decipherment is missing. Credit: Forum Polizeigeschichte Sachsen, inv. 8-9, https://sachsen.museum-digital.de/object/10501 (record and image; rights: "RR-F", rights reserved, free access; no image is in this folder).

## The system

Ten letters are swapped in pairs, a-m, o-s, e-l, f-i, h-u; every other letter stands for itself (`key.tsv`). Capitals and word division are kept. The writer often slips: "elfblr" gives "leiber" for "lieber", "osfsrt" leaves the f of "sofort" unswapped, "lmdln" gives "eaden" for "laden".

## What it says

A barrel left Basel on the 4th for Altmünsterol on the French border; the duplicate waybill will follow. A person at Ober Rochlitz is said to have been arrested with two sons and a daughter. Two customs officers in Basel examined the barrel and found nothing. Next load: 100 kilos, 50 crystal and 50 tablets. Signed Emil Fellmann (the first reader had Hermann; the second reader's Fellmann stands: two small e, one more letter).

**Date (inference).** Altmünsterol is the German name of Montreux-Vieux in Alsace, on the French border while Alsace was German (1871-1918). The letter calls it "on the French border", so it was probably written before the end of 1918. The year 1918 in the folder name is that upper limit, not a date.

## Measure

Protocol fixed before the transcription (hash kept locally, not published before the measure). Salutation and first line had been read at thumbnail size and are left out. Words of 3 letters or more found in a German word list (de_50k, FrequencyWords): 83 of 103 (0.806); 2,000 shuffled keys: best 0.379, median 0.107. The transcriber knew the key, so this checks the key, not the independence of the transcription. After decoding, "Meteahnotlrse" was corrected to "Metahnotlrse" on a second look at the image. The figures are those of the first transcription; with the settled one the share is 0.755 of 102, because more slips of the writer are kept.

## Second reading

A second reader, given only the image and the frozen key, transcribed the letter again without seeing the first reading. It is the same model as the first reader (Claude Opus 5.6), so the two are not fully independent. The rule for comparing them was fixed and hashed before it started (kept locally). Same decoded word: 108 of 119 (90.8%). Every difference was settled by the first reader on the shape of the sign, not the sense: for 9 words the second reader was right (Mortag, dem, Sioediteur, sollverhaftet written as one word, maben, uaben, bestem, Fellmann), for 2 the shape is not plain (zblmatln or zblmntln; Crfotmel) and the word is a hole. The strict count went from 104 to 99. The figure 100 (kilos) is in clear and not counted; it could also be read "wo", but 50 and 50 make 100.

## Holes (20)

Probable: leiber > lieber, hehen > sehen, [Alt]munsterol (stained, l. 4), morien > morgen, Mortag > Montag, Sioediteur > Spediteur, noelben > denselben, soiort > sofort, zuschisken > zuschicken, Buttilker (a name, perhaps Büttiker), abel > aber, [unt]ersucht (stained), sobaed > sobald, maben > haben, zbeamten (a and n not told apart), uaben > haben, eaden > laden, Cristale > Kristall, Tableeten > Tabletten. Not read: "Korbeziin" (l. 9), what or who is at Ober Rochlitz.

## Prior work

The key is on the board. Prior art, 22 Dec 2026: catalogue.json, targets/ and research/ of this repository (main af3a072de33), open pull requests by title and folder, issues by search; Cryptiana (unsolved.htm and the German page, live); Klaus Schmeh's blog, by its search box; one general web search. Not checked: the live DECODE site, and HCPortal (the page did not load for a script). No decipherment found.

## Remaining gaps

- "Korbeziin" - blocker: workable; both readers have the same letters, no sense found. Andrew Beling suggests a surname, "Korbezi", and "in".
- Two words under stains - blocker: illegible

## Transcription doubts

- "Korbeziin" (l. 9) - read: Ksrblzffn; checked: image, decode, transcription (second reader, same letters)
- zblmatln or zblmntln (l. 11) - read: zblmatln; checked: image, decode, transcription; a and n not told apart, counted as a hole
- Crfotmel (l. 15) - read: Crfotmel; checked: image, decode, transcription; shape not plain, counted as a hole
- [Met]ahnotlrse (l. 4) and [hnt]lrohcut (l. 12) - read: letters under stains from what is left; checked: image, decode, transcription; both holes

## Escalation

- [n/a] siblings: a single letter on a teaching board; no other letter of the writer is known
- [x] clear-pages: the board has the key and no decipherment
- [x] known-keys: the key printed on the board
- [x] print: no decipherment found, see Prior work
- [x] key-rebuild: the key is complete
- [x] retry: second reading

## Second, separate decipherment

Andrew Beling (GitHub ajbeling) deciphered the letter separately and posted it on the thread of PR #3169: 89 of 119 words sure, the same text. He argues for a date before August 1914.

## Tools

Claude Opus 5.6 agents run by Brice Dudout. First reader: AI agent. Second, blind reader: AI agent of the same model (see Second reading).

Run: `python3 decode.py transcription.txt key.tsv`

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Dresden, Forum Polizeigeschichte Sachsen, inv. 8-9, before the end of 1918](https://www.ww1ciphers.com/m/4366). 98% of the words of his text stand without brackets. Our own key on our own transcription gives 72% letter for letter. State kept: no higher state by our count.
