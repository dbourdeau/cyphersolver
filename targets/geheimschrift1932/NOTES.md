# geheimschrift1932: private letter in signs, Dresden police teaching board 14-20 (catalogue 11878)

Status: read. 308 of 316 cipher words sure (97.5%); 8 probable. The key is not ours: it is written on the board. One value, t, is missing there and is supplied here.

**The text is not published here.** This is a private letter kept by the police. The clear text, the translation and the transcription are left out; the transcription too, because the key in this folder would turn it back into the text. The full text is available on request.

## The document

Forum Polizeigeschichte Sachsen, Dresden, inv. 14-20: one page on a teaching board of the former Dresden Kriminalmuseum. The board gives the key and says that a police detective established it (file 55/32); the name is left out here. The museum notes that the decipherment is missing. Credit: Forum Polizeigeschichte Sachsen, inv. 14-20, https://sachsen.museum-digital.de/object/10530 (record and image; rights: "RR-F", rights reserved, free access; no image is in this folder).

## The system

One sign per letter, with single signs for ch, sch and st; two dots above a vowel sign make the umlaut; i and j share a sign; words are divided. `key.tsv` describes each sign and gives it one ASCII stand-in.

**Against the board.** The board leaves q, x and t without a sign. q and x do not occur; t is frequent, a stroke curved to the right at the foot (`L`), fixed by dozens of words. The v of the letter is an inverted T, not the hook drawn on the board.

## What it says

A personal letter in German about everyday matters, among them a planned journey and money. The board's file number is of 1932.

## Measure

Protocol fixed before the transcription (hash kept locally, not published before the measure); no word had been read before it. Words of 3 letters or more found in a German word list (de_50k, FrequencyWords): 0.915 of 284 (names left out); 2,000 shuffled keys: best 0.163, median 0.019. With the board's key alone, t unknown: 0.838. The transcriber knew the key. After decoding, four places were corrected on a second look at the image. The figures are those of the first transcription; the settled one gives 0.919. They cannot be rerun from this folder, since the transcription is left out.

## Second reading

A second reader, given only the image and the frozen key, transcribed the letter again without seeing the first reading. It is the same model as the first reader (Claude Opus 5.6), so the two are not fully independent. The rule for comparing them was fixed and hashed before it started (kept locally). Same decoded word: 306 of 316 (96.8%). Every difference was settled by the first reader on the shape of the sign, not the sense: for 1 word the second reader was right, for 5 the first reading stays, for 4 the shape is not plain and the word is a hole. If the 5 are also taken as holes, 303 of 316 (95.9%).

## Prior work

The key is on the board. Prior art, 22 Dec 2026: catalogue.json, targets/ and research/ of this repository (main af3a072de33), open pull requests by title and folder, issues by search; Cryptiana (unsolved.htm and the German page, live); Klaus Schmeh's blog, by its search box; one general web search. Not checked: the live DECODE site, and HCPortal (the page did not load for a script). No decipherment found.

## Remaining gaps

None in the text beyond the eight probable words.

## Tools

Claude Opus 5.6 agents run by Brice Dudout. First reader: AI agent. Second, blind reader: AI agent of the same model (see Second reading).

With a transcription in the stand-ins of `key.tsv`: `python3 decode.py transcription.txt key.tsv`
