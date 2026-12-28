# Whaling journals sweep, second pass (2026-12-27)

Run for William L. L. Williams V by Anthropic Claude (claude-opus-5-6). **Result: no secret cipher, 0 candidates.** Seven volumes opened, five of them paged in full. The number puzzles found in three of them are listed below with their answers, so that nobody takes them for ciphers.

## Why again

`sweep_2026-12-24_whaling_logbooks` searched the catalogue descriptions for cipher words. This pass tried two other ways into the same archive.org collections, and then paged journals that sound personal.

## Routes

- **Machine text, rejected.** archive.org's own text files (`_hocr_searchtext.txt.gz`) were scored for words with digits inside them (`get.py`, `score.py`). The known coded journals score no higher than plain ones: Marcus 1.2 per 1,000 words, Moctezuma 0.7, George and Martha 0.4, against Dartmouth 0.9 and Juno 0.8, which are plain. Digit codes cannot be found this way.
- **Descriptions, other words.** 5,492 records already harvested were searched for puzzle, enigma, riddle, acrostic, symbol, undeciphered, indecipherable, secret, unknown writing and the like. Four items were worth a look (the first four below).
- **Personal journals.** The same records were ranked by words such as poetry, letter, dreams, songs, and three more were paged.
- Images: archive.org page images, one at a time, 2.5 s apart (`ia.py`), about 1,350 requests in a day, more than the 300 a host that SWEEP.md suggests; the contributor asked to keep going. No 403 or 429. Contact sheets: `pack.py`.
- Stopped at the first refusal and not worked around: FromThePage, crowd.loc.gov, transcription.si.edu, Portal to Texas History. The Pacific Manuscripts Bureau catalogue was sent a few more queries after its first 403 before the script was stopped; it should have stopped at once.

## Volumes (image numbers from 0)

| Item | Images seen | What it is |
|---|---|---|
| `logbookofyeomanb1854yeom`, Winslow B. Barnes, 1849-62 | 0-495, all | Gold Rush voyage of the bark Yeoman, then Annawan, Afton and Ocean Rover; three number enigmas |
| `mattapoisettbark00matt`, James E. Benedict, 1853-54 | 0-143, all | plain log; 16 number enigmas by the Howland children, 1876 |
| `ms10ab25`, S. F. & Company, 1859-60 | 0-59 | account book whose business the catalogue calls undeciphered |
| `ms486folder8item1`, Adolphus Pinkham, 1871 (copy of 1949) | 0-13 | diary with weather signs; its key is on image 5 |
| `journalofbrewste00brew`, Keith Marshall, 1863-65 | 0-281, all | log, a list of dreams, letters home |
| `journalofphilipt00phil_0`, Benjamin Macomber, 1834-35 | 0-55, all | whale record, model letters |
| `journalofminerva00mine`, William H. Stimpson, 1844-47 | 0-231, all | log, poems, pen practice; puzzle workings at the back |

## The puzzles

A number enigma is a parlour game. The writer hides a name, numbers its letters, and gives clues whose numbers are letter positions. `enigmas.py` checks the answers for Yeoman and Minerva.

- **Yeoman, image 35** ("composed at Sea April 4th 1849", 26 letters). The hidden whole is the alphabet itself: GOLD, HUNTERS, OF, CALIFORNIA. The first word is written 20-11-5, which gives TKE; he must have meant 20-8-5, THE. The gold hunters of California.
- **Yeoman, image 52** (29 letters, "the name and residence of a certain person"): **Winslow Bradford Barnes, Plymouth**, the writer himself. All ten clues fit, among them MOUTH, WINDWARD, BRASS and "a dear friend of the composer's", EMILY P SWEETSER. A later pencil note tries L-A-R-B (larboard) for the ship's side and stops there.
- **Yeoman, image 62**: a draft with no length given and blank clue lines. Not solved.
- **Mattapoisett, images 88-92**, by Willie J. and Lydia G. Howland of Westport Point: Millard Fillmore, Massachusetts, Lydia G Howland, Pennsylvania, New Hampshire, Vermont, William Harrison, Maryland, Kentucky, New York, Rhinoceros, Elephant, Algebra, David Campbell, Miss Mabel Macomber. The children made a few slips: two clues of New Hampshire, one of Kentucky and one of William Harrison do not work as written. No. 16 (12 letters, faint pencil) is not solved.
- **Minerva, images 226-227**: later pencil workings by someone solving such puzzles, near the name George R. Stimpson. Number rows with letters under them give Peninsula of Tras Montes (21 letters; LIMA, SPAIN, FEAR fit) and Wesleyan University (18). A row of 23, left half empty, fits Thomas Babington Macaulay. A row of 19 is not solved. The egg problem on image 227 is arithmetic, and its answer, 295, is written there.

## Other finds

- **S. F. & Company** sold tea. Nearly every receipt is a "bill tea", the suppliers are A. A. Low & Bros and Beebe & Bro, and the customers include the Brooklyn City Hospital, so it was probably in Brooklyn or New York.
- Barnes writes "Maria P Clark" in place of the ship's name at the head of many pages from 1856 on. Plain writing.

Looked at larger and rejected: Minerva image 156 (a tobacco account), images 179 and 217-222 (stars and circles drawn with a compass).

## Limits

- Contact sheets show a coded line or block. A single coded word in faint pencil could be missed; Brewster images 104-118 and 160-166 are faint.
- One reader, not blind.

## What is left

High in the ranking, not opened: `journalofoceanst00ocea_0` (part in Portuguese), `journalofchilesh00chil`, `harrisonshipofne00harr`, `KWM-704`, `nbw-1437`, `log913`, `log11combined_images`, `log999sophronia`, `abigailshipofnew00abig`, `journalofmayflow00mayf`, `ODHS_1130`, `ODHS-1140`, `69.3013`, `tropicbirdbarkof00trop_2`. The rest of the 5,492 are ordinary logs by their descriptions.
