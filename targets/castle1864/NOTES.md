# Davis E. Castle's journals, 1864-1865: three coded passages in Myer's signal codes (catalogue 766)

Status: read in part

Captain Davis E. Castle, an acting signal officer with the Army of the Potomac, wrote a few private entries in his journals in the Signal Corps' own codes. These are Albert J. Myer's published flag alphabets, not ciphers with a secret key. The 1864 entry uses the two-element General Service Code, drawn as slanting strokes (`/` = 1, `\` = 2). The 1865 entries use the older four-element code, written in figures. All 39 letter groups in the photographs that two readers transcribed alike give letters in Myer's tables. They spell **"... malt liquors"** (1 November 1864), **"Mattie promised to b[e] my wife"** (1865) and **"... bacco"** (25 August 1865, probably the end of *tobacco*). The photographs cut off the top of each page, so the start of each passage is missing. **8 of 11 counted words** are read by the key. No person has checked the reading against the photographs. After the maintainers' review (an AI agent, 15 December 2026) the p366 sentence is recorded as *read*; the 1864 and 25 August fragments stay *decoded, not read*, and the target stands as read in part. The gaps need a new photograph of the page tops from the Clements Library. [Transcription](transcription.tsv) · [Key](key.tsv) · [Decryption](decryption.txt) · [Reading](reading.md) · [Translation](translation.md)

## The document

- **William L. Clements Library, University of Michigan, Davis E. Castle journals, 1864-1865 (M-1730).** Andrew Beling ordered the photographs in November 2026: a 380-page PDF of phone photographs of the whole journals. Page numbers below are PDF pages. The finding aid says the pages of 1 November 1864 and 25 August 1865 contain coded passages. No images are in this folder; the photographs are a research copy from the library.
- **1 November 1864, PDF p223.** The last two lines of strokes are fully in the photograph, followed by "D. E. Castle" and a clear entry beginning "Maryland to day declares herself a free State". The two stroke lines above them, a clear line ending "...shington D" and the printed date header are cut off at the top of p223. Their middle parts are seen at a steep angle at the left edge of p224, the next photograph. p224 also shows the header "...NOVEMBER".
- **1865, PDF p366.** Three lines of figure groups. The printed date header and one line above them are cut off. In photo order the page lies between the spread of 17-18 July 1865 (p365) and the entry of 1 August 1865 (p368). The photos skip pages, so this is not a date.
- **25 August 1865, PDF p369** (the date is the library's; the header is cut off). One line of figure groups; the line or lines above it are cut off.
- Two readers screened all 380 photographs as contact sheets and found no other coded passage. p259 has pencil columns of shifted alphabets with the top cut off. They may be a cipher aid, and they were not read.

## Method and replay

- **Codes.** Albert J. Myer, *A Manual of Signals*, new ed. (New York: Van Nostrand, 1868), Internet Archive `manualofsignalsf00myerrich`. Used: the two-element General Service Code (p. 68), the four-element "Alphabet of four elements for flags in motion" (p. 107), and the four-element end marks, 5 / 55 / 555 for end of word, sentence and message (p. 108). Both readers read the tables from the page images, not the OCR. Their two copies agree on every value used here (`key.tsv` holds only those values).
- **1865 figures.** Looked up directly in the four-element table, with no choice involved. A test was written before the lookup (`test/TEST_PLAN_reader1.md`). The four-element code gives English throughout. The two-element code cannot, because it has no 3 or 4.
- **1864 strokes.** The stroke-to-figure assignment is inferred. Reader 1 tried every assignment of the stroke shapes (`|`, `/`, `\`) to figures in both codes, switching four doubtful strokes on and off: 1,152 readings (`test/test_strokes_reader1.py`, `test/test_output_reader1.txt`). With three distinct figures in the four-element code nothing reads. In the two-element code, short groups make almost any assignment yield letters, so English decides. `/` = 1 and `\` = 2 gives MALT LIQUORS; the reverse gives BNUIUTXLEHC. Reader 2 measured the stroke angles and found that `|` and `\` form one continuous range. Both readers reached the same assignment independently. It also matches Myer's motions (1 = flag to the right, 2 = to the left; pp. 70-71). Castle used the four-element end marks (5, 555) with the two-element letters.
- **Replay.** `python3 -IB replay.py` in this folder rebuilds `decryption.txt` from `key.tsv` and `transcription.tsv`: 39 of 39 letter groups get a letter, and 8 of 11 counted words are read. `python docs/_replay.py castle1864 --check` from the repository root gives "reproduces (every difference marked)". The one marked difference is *b[e]*: Castle wrote B alone (1423). Myer gives *b* as an abbreviation, but the sense wants *be*.

## Transcription doubts

Every check against the photographs below was made by the two AI readers (Claude Opus 5.5, 2 December 2026). No person has checked a passage against the image, and the profile records no `human_check`.

- `\` read as `|` (1864, p223 groups 2, 3, 5: near-vertical strokes) - read: `\` (2); checked: image, decode, transcription (image and transcriptions by the two AI readers only; no person has checked it). Reader 2 measured a continuous range of back-leaning angles. Taken as `|`, the groups read nothing.
- `/5)` after group 4 (1864, p223) - read: `(5)`, end of word, with the slanted stroke as the opening bracket; checked: image, decode, transcription (image and transcriptions by the two AI readers only; no person has checked it). Castle writes (5) this way on p366. If the stroke were taken as `/`, the word would be MALO.
- `1` written over another figure (1865, p366 line 2, before 14) - read: 1 (TO); checked: image, decode, transcription (image and transcriptions by the two AI readers only; no person has checked it). Both readers read it as 1.
- `2314` at the margin (1865, p366 line 3) - read: 2314 (M of MY); checked: image, decode, transcription (image and transcriptions by the two AI readers only; no person has checked it). The first figure is faint, and 1314 is no letter.
- `5-5-5` (1865, p369) - read: 555, end of message; checked: image, decode, transcription (image and transcriptions by the two AI readers only; no person has checked it). The middle 5 looks like a 3.
- The two lines seen only at an angle on p224 (1864) - read: not read; checked: image, decode, transcription (image and transcriptions by the two AI readers only; no person has checked it). The readers disagree: reader 1 has `\\/ \\\/ 5 \\ 5` (perhaps ...LF A) and reader 2 has `/ \\/ \\/ 5 \\ 5` (perhaps ...ILL A). On the next line reader 1 has a run with two star-like blots, and reader 2 reads N, tion, H, O, G. Both are left unread.

## Independent reading review, 14 December 2026

- **Who:** a fresh AI agent of ours (Claude Opus 5.5), not one of the two readers and not given our reading, translation or notes.
- **What it saw:** only `transcription.tsv`, `key.tsv` and `decryption.txt` (the unedited key output), with their SHA-256 checked, and Myer's 1868 manual on the Internet Archive.
- **What it did:** it applied the key to the transcription by its own script and got `decryption.txt` exactly, with every group giving a letter. It checked 25 key values against the page images of Myer's pp. 68 and 107 (10 of 10 two-element, 15 of 15 four-element), and all matched. It then read each decryption as sentences.
- **Result:** 1 November 1864, "... malt liquors": A for the fragment only, with nothing supplied. It is the end of a sentence whose start is unread. 1865, p366, "Mattie promised to b[e] my wife": B, coherent but raw. The e of *be* has to be supplied, and Myer's own abbreviation *b* (before) does not fit. 25 August 1865, p369, "bacco": not readable as a sentence, because one word ending is too short to judge.
- **Point it raised:** in the 1868 manual the two-element code ends words with 3, 33 and 333. Castle's 1864 strokes use the four-element marks (5) and 5-5-5 instead, as noted above under Method. This changes no letter. The 1864 edition of the manual was not checked.
- This is our own model check, not a person's review. The maintainers' review of PR #2268 (an AI agent, grade B, not a person) is recorded in `reading_review` for 1865 p366, which is therefore state "read" (6 words, 1 hole, short-text floor); 1 November 1864 and p369 stay "decoded, not read".

## Remaining gaps

- 1 November 1864, the lines above MALT LIQUORS - blocker: needs-physical-access. Two stroke lines, the place line and the date are cut off on p223 and seen only at an angle on p224. About 10-12 groups are lost outright, and the angled parts are not legible enough to read. A flat photograph of the top third of the page from the Clements Library would settle them.
- 1865, the line above "Mattie promised" (p366) and the line or lines above "bacco" (p369) - blocker: needs-physical-access. Cut off at the top of the photographs, together with the printed date headers. A retake of the two page tops would give the rest of both messages and the date of p366.
- p259, pencil shifted alphabets - blocker: needs-physical-access. The top is cut off. These may be Castle's cipher aid, and no passage using them was found.

## Escalation

- [x] siblings: all 380 photographs screened on contact sheets by both readers. No other stroke or figure passages; p259 is noted above.
- [x] clear-pages: the clear entries around each passage were read (signature and Maryland entry after 1 Nov 1864; "Recd letter from Mattie" elsewhere in the journal; muster-out of 1 Aug 1865 on p368). None gives the coded text in clear.
- [x] known-keys: Myer's 1868 manual, both codes. Earlier editions (1864, 1866) were not found on the Internet Archive and were not needed, since the 1868 tables give every group.
- [x] print: the catalogue entry and the Clements finding aid give no decipherment. Our files and the repository had no Myer material for this journal.
- [x] key-rebuild: the stroke assignment was tested exhaustively (1,152 readings).
- [x] retry: both readers tried the p224 angled lines with the same codes. They did not agree, so the lines stay unread until a flat retake of the page top.

## Sources and credit

- Davis E. Castle wrote the passages in Myer's codes.
- Albert J. Myer published the codes (*A Manual of Signals*, 1868), which give every value used.
- Daniel Bourdeau listed the journals as catalogue 766 from the Clements finding aid (October 2026 sweep).
- The William L. Clements Library holds the journals and supplied the photographs.
- Andrew Beling (ajbeling), with AI agents, made two independent transcriptions on 2 December 2026, identified the codes and the stroke form, and read the passages. No person has checked the reading.
