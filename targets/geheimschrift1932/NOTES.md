# geheimschrift1932: private letter in signs, Dresden police teaching board 14-20 (catalogue 11878)

Status: read. 308 of 317 cipher words sure (97.2%); 8 probable, 1 not understood. The key is not ours: it is written on the board. One value, t, is missing there and was supplied by Brice Dudout (PR #3177).

**The text is published.** The pull request withheld it, because this is a private letter kept by the police. On 23 Dec 2026 Daniel Bourdeau, the owner of the repository, read the whole letter and decided that it is from 1932 and that its text may be published with the write-up. Brice Dudout's own transcription is not in the pull request, so the text in this folder is not that one: it comes from a separate reading made for the maintainers (see Third reading).

## The document

Forum Polizeigeschichte Sachsen, Dresden, inv. 14-20: one page on a teaching board of the former Dresden Kriminalmuseum. The board gives the key and says that a police detective established it (file 55/32); the name is left out here. The museum notes that the decipherment is missing. Credit: Forum Polizeigeschichte Sachsen, inv. 14-20, https://sachsen.museum-digital.de/object/10530 (record and image; rights: "RR-F", rights reserved, free access; no image or crop is in this folder).

**Date.** The letter carries no date. 1932 rests on the board's file number (55/32) and on Daniel Bourdeau's decision after reading the letter. Christmas is still ahead in the text.

## The system

One sign per letter, with single signs for ch, sch and st; two dots above a vowel sign make the umlaut; i and j share a sign; words are divided. Figures, "RM" and most punctuation stand in clear. `key.tsv` describes each of the 26 signs and gives it one ASCII stand-in.

**Against the board.** The board's alphabet has no t at all; q and x are listed there without a sign. q and x do not occur in the letter. t is frequent, a stroke curved to the right at the foot (`L`), fixed by dozens of words. The v of the letter is an inverted T, not the hook drawn on the board.

**Check of t (maintainers, 23 Dec 2026).** The sign `L` occurs 74 times in 64 words. Each of the 28 possible values was tried: with t, 84% of the 64 words are in a German corpus word list; the next best value, n, gives 17%.

## What it says

A love letter in German, signed "Gert", to a person called "my boy", "my friend" and "Pappi". A journey for four has become too expensive. A trip to Budapest is in doubt because the mark has lost value against the pengö. The writer asks what the other wants for Christmas, asks for complete openness, and ends with a kiss. The people are not identified, and no attempt was made to identify them.

## Files

- `transcription.txt`: the letter in the stand-ins of `key.tsv`, line by line
- `decryption.txt`: output of `python3 decode.py transcription.txt key.tsv`
- `reading.md`: the German as sentences; `translation_en.md`: English

## Measure

By Brice Dudout, on the transcription that is not published: protocol fixed before the transcription (hash kept locally, not published before the measure); no word had been read before it. Words of 3 letters or more found in a German word list (de_50k, FrequencyWords): 0.915 of 284 (names left out); 2,000 shuffled keys: best 0.163, median 0.019. With the board's key alone, t unknown: 0.838. The transcriber knew the key. After decoding, four places were corrected on a second look at the image. The figures are those of the first transcription; the settled one gives 0.919. They cannot be rerun from this folder.

On the published transcription (maintainers, 23 Dec 2026), with the same script and another word list (the German list of `docs/_check_reading.py`): 238 of 288 words of 3 letters or more (0.826); 2,000 shuffled keys: best 0.212, median 0.034. The two lists differ, so the two scores are not comparable.

## Second reading

By Brice Dudout: a second reader, given only the image and the frozen key, transcribed the letter again without seeing the first reading. It is the same model as the first reader (Claude Opus 5.6), so the two are not fully independent. The rule for comparing them was fixed and hashed before it started (kept locally). Same decoded word: 306 of 316 (96.8%). Every difference was settled by the first reader on the shape of the sign, not the sense: for 1 word the second reader was right, for 5 the first reading stays, for 4 the shape is not plain and the word is a hole. If the 5 are also taken as holes, 303 of 316 (95.9%). The strict count was 308 of 316 words sure (97.5%), 8 probable.

## Third reading (the published text)

On 23 Dec 2026 an AI agent for the maintainers transcribed the letter from the museum's image (5956 x 4110 px, clearly legible) with the key of the pull request, without Brice Dudout's transcription. The strict count is 308 of 317 words sure (97.2%). The number of sure words is the same; the total is one word higher, and as the other transcription was not seen, the word that makes the difference is not known. This reader is the same model and had the same key, so it is a separate count, not a fully independent one. It counts figures and struck matter out, and "sonny boy" as two words.

## Holes (9)

Probable (8): "noch" (l. 1), "driege" for "kriege" (l. 9), "abzarten" for "abwarten" (l. 11), "dim" for "dem" (l. 12), "o" before Budapest (l. 15), "itzt" for "jetzt" (l. 16), "unseres" (l. 18), "sossy" for "sonny" (l. 28). Not understood (1): "hrs" (l. 6). If the writer's plain slips (driege, abzarten, itzt, sossy) were counted as sure, the count would be 312 of 317.

## Prior work

The key is on the board. Prior art, 22 Dec 2026: catalogue.json, targets/ and research/ of this repository (main af3a072de33), open pull requests by title and folder, issues by search; Cryptiana (unsolved.htm and the German page, live); Klaus Schmeh's blog, by its search box; one general web search. Not checked: the live DECODE site, and HCPortal (the page did not load for a script). No decipherment found.

## Remaining gaps

- "hrs" (l. 6) - blocker: open-codes; the signs are plain but retouched, and no sense was found
- "o" before Budapest (l. 15) - blocker: too-short; one sign, perhaps an abbreviation

## Transcription doubts

- noch (l. 1) - read: oXC; checked: image, decode; smudged, counted as a hole
- hrs (l. 6) - read: Hv`; checked: image, decode; signs plain but retouched, no sense found, counted as a hole
- dim (l. 12) - read: ^.>; checked: image, decode; the dot lies in the fold, "dem" is meant, counted as a hole
- o (l. 15) - read: X; checked: image, decode; the dot after it may be a full stop, counted as a hole
- itzt (l. 16) - read: .LJL; checked: image, decode; "jetzt" is meant, counted as a hole
- unseres (l. 18) - read: 8o`!v!`; checked: image, decode; last sign overwritten, counted as a hole
- sossy (l. 28) - read: `X``y; checked: image, decode; "sonny" stands in l. 26, counted as a hole

## Escalation

- [n/a] siblings: a single letter on a teaching board; no other letter of the writer is known
- [x] clear-pages: the board has the key and no decipherment
- [x] known-keys: the key written on the board
- [x] print: no decipherment found, see Prior work
- [x] key-rebuild: t supplied, v corrected; every sign of the letter has a value
- [x] retry: second and third readings

## Tools

Claude Opus 5.6 agents run by Brice Dudout: first reader and second, blind reader (see Second reading). Claude Opus 5.6 agent for the maintainers: the published transcription, reading and translation. No person has checked the transcription sign by sign.

Run: `python3 decode.py transcription.txt key.tsv`
