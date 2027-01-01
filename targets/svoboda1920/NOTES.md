# Krauklis to the Soviet liaison delegates, 22 December 1920: a copy of the cipher Svoboda has disappeared (CAW-WBH, I.301.8.657, part 3, PDF p. 129)

Status: read in part (1 Jan 2027). 15 of 21 cipher words (71.4%) in 1 telegram are exactly what the key gives; 126 cipher signs. Key state: recovered for 24 letters and the fill 00, from this telegram alone.

Contributed by Tarruck Wheeler, with Claude Opus 5.6: [issue #5843](https://github.com/dbourdeau/cyphersolver/issues/5843).

## The telegram

Warsaw, Centralne Archiwum Wojskowe (CAW-WBH), NDWP Division II, I.301.8.657, part 3, [PDF p. 129](https://wbh-wyszukiwarka.wp.mil.pl/c/pages/atts/2020/6/I_301_8_657_3.pdf#page=129), no. 136/g: a Polish intercept typed on tape, signed Krauklis. The sheet gives 22 December without a year; 1920 is inferred from the other telegrams. This folder holds the first part. The last eleven groups are in another key and stand in `delegat1920` as text U136.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| 657/3 p.129a (`1920-12-22`) | 22 December 1920 (the year is not on the sheet) | 21 | 15 | 6 | read in part | A |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

Six figures make three pairs, and each pair is a letter. 00 fills up the last group. There is no additive. 59 and 77 occur only where the sheet has a wrong figure.

## What it says

The telegram tells the delegates that a copy of the cipher named *Svoboda* (Freedom) has disappeared. Then, in clear, they are asked to keep strictly to something, with the word "delegat" in quotation marks. Then, in the key `delegat1920`, they are told to pay no attention to this telegram. Whether that is a trick on the Polish listeners is not known.

The issue calls "swoboda" the key word. In the text it is the name of the lost cipher. That it is the key word of this message is not shown, so it is not claimed here.

## The count

Six words have a wrong figure: таинственнаго, исчезновения, экземпляра, Свобода, есть, попал. The key was found from this one sheet, so they are holes: 15 of 21. ф (29) stands only in шифра, and its value comes from that word. If that is a hole too, it is 14 of 21, the same state. The contributor counts all 21.

## Transcription doubts

- the seven wrong figures (61 twice for 01, 59 for 89, 89 for 80, 59 for 99, 91 for 11, 77 for 17) - read: as typed; checked: image (contributor only), decode, transcription; they are on the sheet.
- "strege" and "po mnia" in the clear part - read: as typed; checked: image (contributor only), decode; in clear on the sheet, not settled.

## Verification

- The table applied by script gives the contributor's output for all 42 groups.
- No earlier reading of this part was found in `targets/`, `research/` or the catalogue.
- Not checked: the scan, the solver runs, the live page ww1ciphers m/15049.
- `python decode.py --check`: 15 of 21 words, no unmarked difference. `docs/_replay.py svoboda1920 --check` reproduces.

## Remaining gaps

- six words with a wrong figure on the typed sheet - blocker: illegible; one typed copy is known; the sender's own text or another intercept would be needed

## Escalation

- [x] siblings: no other message in this key is known; `delegat1920` has the last part of the same sheet.
- [x] clear-pages: the Bureau's pencil notes are on the last eleven groups only (contributor).
- [x] known-keys: the Delegat key does not fit this part.
- [x] print: the contributor found no earlier reading; the key books of the Polish bureau were not searched in full.
- [x] key-rebuild: every pair that occurs has a value, except in the wrong figures.
- [x] retry: the seven wrong figures were looked at again on the scan (contributor).
