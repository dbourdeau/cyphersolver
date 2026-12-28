# Berzin to Brodowski, Moscow to Berlin, no. 515, 8 July 1921 (catalogue 11216)

Status: read. 18 of 19 words (94.7%) stand exactly in the output of the key when the two known copies are put together; one hole, under the rule for short texts.
Key state: known (SOLNZE C3, `targets/solnze1921c3`, unchanged).

Polish intercept, Central Military Archive, Warsaw (CAW-WBH), NDWP Division II, I.301.8.660, part 1, [PDF p. 107](https://web.archive.org/web/20200703132533id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_1.pdf#page=107), upper message; sent on 10 July, received on 11 July 1921, no. 4191/spe. The scan is linked, not copied. The sheet has 328 as the wire number; 323 is right.

Second copy, found by Vincent Johansson ([issue #4573](https://github.com/dbourdeau/cyphersolver/issues/4573)): the same file, part 2, PDF [p. 130](https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=130), lower half, and [p. 131](https://web.archive.org/web/20200704063402id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_2.pdf#page=131), upper half, written by hand, 123 groups, no. 323, close 4191/s. Wire 324 follows it on the sheet. Nine groups (*скорее*, full stop) are missing there.

[First copy](transcription.txt) · [second copy](transcription_2.txt) · [both together](collation.tsv) · [key](key.json) · [script](decode.py) · [output](decryption.txt) · [Russian](reading.md) · [English](translation.md)

## What it says

Brodowski should stop sending newspapers by courier and through Reval (Tallinn), because Moscow receives them faster by another way. The text ends with a date, a number and the name Berzin. The telegram gives only the surname. The contributor proposes Jan Karlovich Berzin of the military intelligence. For it: no. 409 of the same row asks for the establishment tables of a Polish regiment (`targets/solnze1921c2`, W2); no. 514, one number before this message, is answered by Berlin wire 636 on officers and soldiers interned in Poland (S18), and wire 637 says that 636 goes to Berzin (`targets/kopp1921no637`). The other known Berzin, the diplomat Jan Antonovich, was envoy in Finland from 16 February to 24 June 1921 and deputy representative in London from July 1921 ([biographical entry](http://www.knowbysight.info/BBB/01380.asp)). *Dokumenty vneshnei politiki SSSR* IV prints notes signed by him in Finland on 23 May (p. 132) and 1 June (p. 155), a telegram of Chicherin to him in London of 31 July (p. 250), and his note to Curzon of 5 August (p. 253). So he was in Finland when no. 409 left Moscow on 21 May, and he is very unlikely as the sender of this row. No source places him on 8 July itself. (Sources found by the contributor; the review opened them on 27 December 2026, the volume through the text on istmat.org.) It stays a proposal, because no source names the sender in full. `targets/solnze1921c3` has two earlier messages with this name, nos. 118 (11 February) and 379 (8 May), and 515 for 8 July fits the row.

## Key

Groups of four figures. The last two give a letter by a table of ten rows; the use of the first two is not known. The table was recovered in `targets/solnze1921c3` and is used here without a change.

## What was checked

- The review decoded both copies and the text made from them: the output is the contributor's, letter for letter.
- Alone, the first copy gives 9 of 19 words and the second 13 (the second by the contributor's count). Together they give 18.
- Every group in the text stands on at least one of the two sheets; `decode.py` tests this. At 21 places the copies give different letters. There the letter that makes the word was taken: 12 times from the second copy, 9 times from the first. One group of each copy is left out (8690, a doubled letter; 1435, no sense).
- The table was not fitted to this message, so the Russian is a test of the key.
- The review compared all 131 groups of the first copy with the sheet: they agree. The second copy was not compared with its sheet.

## Prior work

None found: catalogue search. The printed Soviet documents were not searched for this telegram in the review; only the pages on Berzin named above were opened.

## Transcription doubts

- the 21 places where the copies differ - read: as in `collation.tsv`; checked: decode, image (first copy only; the second copy was not compared with its sheet).

## Remaining gaps

- *восем* for *восемь* in both copies - blocker: illegible (the letter was not received or not sent)

## Escalation

- [x] siblings: the messages of `targets/solnze1921c3`
- [x] clear-pages: only the heading is in clear
- [x] known-keys: solved in this way
- [ ] print: *Dokumenty vneshnei politiki SSSR* IV
- [x] key-rebuild: not needed
- [x] retry: a second copy found in part 2, pp. 130-131, and used (28 December 2026)

## Provenance and licence

Transcription, use of the key, reading and translation: Vincent Johansson (OrjanLax345) with Google Gemini, issues #4388 and #4573, MIT licence. Key: `targets/solnze1921c3` (its credits are there). Catalogue entry: Daniel Bourdeau. Edition and count: review with Claude. No person has checked the reading.
