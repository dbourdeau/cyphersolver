# aziz1922: four radiograms of the Turkish embassy in Moscow to Ankara, 28 November to 4 December 1922 (NARA M316 roll 171; catalogue 12194)

Status: read in part, open avenues. 213 of 259 cipher words by the strict count (82.2%). Key recovered: every pair of figures that is no reception error has a value.

João Costa (joaocpst-code) broke the cipher from the ciphertext alone (issue #3683, 24 December 2026, CC BY 4.0). For this folder the review transcribed the seven sheets again from the National Archives images, without the contributor's transcription, and applied Costa's key to its own copy. The text came out. `count.py` checks that every letter outside brackets in `reading/` is given by the key.

## What they say

- **No. 929, 28 November.** Karakhan, deputy commissar for foreign affairs, says that the arms and ammunition promised to Turkey will move again. They had been stopped when Turkey tried to close the branches of Russian foreign trade.
- **No. 942, 2 December.** The Russian ambassador in Tehran confirms that the English have set up a Kurdish government at Sulaymaniyah under Sheikh Mahmud. The commissariat is passing this on to Chicherin at Lausanne.
- **No. 941, 2 December.** The Moscow conference on the limitation of armaments opened that day at twelve, under Litvinov. Russia proposed armies cut to a quarter, smaller war budgets and a non-military zone on the frontiers.
- **No. 945, 4 December.** The military attaché, Saffet, has come back from Germany and leaves for Ankara. Nuri Bey expects to leave Berlin in the middle of the month.

The telegrams are signed Aziz. The Moscow conference did open on 2 December 1922, the date of no. 941.

## How the cipher works

A group has five figures: two pairs and one figure of padding. A pair is a letter of the Arabic alphabet, a hamza, lam-alif, or a divider (22, 64, 73, 86). 91919 opens each telegram.

First groups of no. 929 after 91919: 86732 27712 29442 49612 = 86 73 (dividers) 27 71 29 44 49 61 = ت و ر ك ی ه, *Türkiye*.

Vav has two codes, 71 and 91. `key.tsv` has the 36 values.

## Counts

`python decode.py --check` and `python count.py`. A word with any bracket is a hole.

| no. | groups | words | holes | share |
|---|---|---|---|---|
| 929 | 154 | 57 | 9 | 0.842 |
| 942 | 155 | 52 | 7 | 0.865 |
| 941 | 320 | 107 | 15 | 0.860 |
| 945 | 129 | 43 | 15 | 0.651 |
| all | 758 | 259 | 46 | 0.822 |

The issue counts 186 of 230 words (80.9%); it divides the words differently. No. 942 was received three times; it is decoded from the majority of the three, pair by pair. Four of its seven holes are words that one reception has right (*Tehran*, *Sulaymaniyah* and others); they stay holes here.

## Transcription doubts

- 71299 (929, line 6, last group) - read: 71299; checked: image, decode, transcription; typed 71229 with a 9 above the fourth figure
- 29442 (941, frame 0871, line 3, group 2) - read: 29442; checked: image, decode, transcription; a 1 is typed over the foot of the third figure, so the typist may have meant 29142
- first figure of ?7512 (941, frame 0871, line 1, group 3) - read: ?; checked: image, transcription, decode (gives no letter); overtyped, probably 2. A hole
- 27942 (941, frame 0871, line 10, group 8) - read: 27942; checked: image, transcription, decode (94 has no value; the word is a hole); the third figure is struck out and 9 typed above
- 31532 (945, last group) - read: 31532; checked: image, transcription, decode; stands after the closing dividers and gives no letters; not counted as a word

## Remaining gaps

- 44 words with one or more wrong or lost letters - blocker: needs-physical-access; the figures are clear on the American sheets, so the errors are of the reception. The telegrams as received in Ankara would settle them
- the lost end of no. 945's first part and beginning of its second (2 words, *hesabat ...*) - blocker: needs-physical-access; lost in static
- the contributor's statistical controls - blocker: workable; not run again here

## Escalation

- [x] siblings: the seven frames hold the whole group; `../alifuad1921` (the same embassy, 1921) has another cipher
- [x] clear-pages: no decipherment on the seven frames; the covering despatch (frame 0866) calls them cipher messages (catalogue entry)
- [x] known-keys: key B of `../alifuad1921` uses three-figure groups; not this key
- [x] print: one web search and the HCPortal register on 25 December 2026, nothing found. Turkish and Soviet document editions not searched
- [x] key-rebuild: every value occurs in words of the text
- [ ] retry: the holes to be compared again with the three receptions and the image by a second reader

## Who read it before

Ankara in 1922. No earlier modern reading was found.

## Sources

National Archives (Washington), RG 59, 861.9111, microfilm M316, roll 171, frames 0840 and 0867-0872, <https://catalog.archives.gov/id/604865053>. Contributor's package: <https://doi.org/10.5281/zenodo.25616203> (not opened by the review). The review's transcription is by an AI agent; no person has checked it. No image is included.
