# pinebush1908: postcard from Pine Bush to Miss Florence Miller, Crawford, N.Y., 31 August 1908 · catalogue 5315

Status: **read** (short-text floor). 15 of the 16 cipher words come out of the key with nothing supplied; the one hole is *[d]is[appo]int*, where four signs are under the postmark and the first sign has the dots of c, not d. The writer tells Florence he must disappoint her again: he is leaving on the afternoon train for Greycourt and will write from there.

## Document

- Picture postcard "On the Bend, Pine Bush, N.Y.", published by A. R. Armstrong, Pine Bush (No. 11, made in Germany). The address side is addressed in clear to Miss Florence Miller, Crawford, N.Y., and postmarked Pine Bush, N.Y., Aug 31 1908, 4 PM; a second postmark (probably the receiving office) falls across the first two lines of the message.
- The message, in pencil, fills the left half: nine rows of signs, with commas and full stops, and *P.M.* in clear in row 5.
- Image: HCPortal #55 (duplicate #1487), [scan](https://api.hcportal.eu/media/152/conversions/49771655374309-large.jpg), 1024 × 654 px, the only image found. Linked, not committed.

## Key

One sign per letter (key.tsv; the sign names describe shapes):

| letter | a | c | e | f | g | h | i | l | m | n | o | r | s | t | u | v | w | y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sign | DASH | DIV | ARCBAR | CUPBAR | LBAR | NEQ | TLEFT | CIRCLINE | OPLUS | ARC | CUP | BOX | ZIG | XBOX | HT | THETA | XARC | HH |

Every valued sign reads the same letter wherever it stands (replay.py checks this). No d is read: the one place that wants d (row 1, *disappoint*) has the c sign on the blind reading; a one-dot sign (BAR1DOT) proposed for d is listed in key.tsv but occurs nowhere in the transcription. The opening EYE HDOT and the closing HDOT are initials and have no value.

## Reading

> [EYE HDOT.] …must, [d]is[appo]int you again, for I am leaving on P.M. train for Greycourt, will write from there. [HDOT]

The plaintext is English. Files: [transcription.txt](transcription.txt), [key.tsv](key.tsv), [decryption.txt](decryption.txt) (signs, key output, reading, word by word), [reading.md](reading.md), [validation.tsv](validation.tsv).

Greycourt, N.Y., near Chester in Orange County, was a junction on the Erie Railroad main line, where the Newburgh Branch and the Lehigh & Hudson River line met it (historical markers and railway histories; the route the writer took from Pine Bush is not checked here). A railway junction fits *P.M. train for*. The opening *must* follows a lost or implied first word, perhaps the initials.

## How the key was found

Method: key recovered from ciphertext-only (no text from outside the card).

1. JOPPA5/hcsolve hcp-1487 (30 Oct 2026) had transcribed the card and read *again, for I am leaving on [ ] P.M. train … will write*, with u, y, s and h weak or in conflict and rows 1, 2 and 6 not read (PRIOR_ART.md).
2. Google Gemini named every sign by shape again (16 Dec 2026). Row 6 has nine signs ending in the r and t of the partial key; *Greycourt*, an Erie Railroad junction in Orange County, which suits "P.M. train for", fits them and fixes y (HH) and u (HT). Those two values then read *must* (row 1) and *you* (row 2) with no other change.
3. A sign at the left edge of row 8 makes the row *from, there* (the earlier reading had *you, there*, which put two signs on u).
4. Claude checked the signs on the scan, built the blind sheet and this folder.

## Checks

- `python targets/pinebush1908/replay.py`: 16 cipher words, 1 hole, 15 read (0.938); every sign agrees with its key value; regenerates decryption.txt and validation.tsv with `--write`.
- `python docs/_replay.py pinebush1908 --check`: reproduces, every difference marked (units 67 of 68 exact, the [d] marked, 4 hidden signs open).
- `python targets/pinebush1908/control.py`: the key reads 13 of the 15 fully legible words as words of lang/lexicons/en (*leaving* and *Greycourt* are not in that list); 10,000 random one-to-one keys of the same signs reach at most 6 (mean 1.02, sd 1.01; z 11.9; seed 5315).
- `python docs/_validate.py pinebush1908`: too short (65 letters).
- `python docs/_check_reading.py pinebush1908`: readable, clean share 0.846. `python docs/_check_profile.py pinebush1908`: valid, 0 unknown fields.

## Blind human check (sheet FM, 16 Dec 2026)

Seven boxed places on crops of the scan, shown to reader 1 (William L. L. Williams V) with no letters, words or expected answers; the key (`williams_blindcheck_20261216/keys/keys_FM.json`, SHA-256 6bc1d37bef7eae35457881e798890dc81ce2ccfc640c95f1a49c2b6f93f88aaa) was written and stored before the sheet was built. No image is committed. Results:

- Controls: the two l signs are the same (right); the c sign of *greycourt* has two dots (right: the reader noted the lower dot sat just outside a box drawn too tight).
- The v and l signs are different; the left-edge sign of row 8 is clearly there (*from*); the opening and closing initial signs are the same sign; two marks are visible under the postmark.
- Row 1 sign 5: **dots above and below**, the c sign, against the one dot proposed for d. The reader's answer is used: the transcription has DIV there and *disappoint* is counted as a hole.

## Remaining gaps

- *dis[appo]int* (rows 1-2): four signs under the postmark (extent estimated from the word) and a first sign with the dots of c. Blocker: illegible.
- Opening and closing initials (EYE HDOT; HDOT). Blocker: too short.
- The sender: no name in clear on the address side. Blocker: needs physical access (the picture side or other cards of the series).

## Escalation

- [n/a] siblings - no sibling card is known; other HCPortal cards of the series not yet searched (needs the series listed).
- [x] clear-pages - the clear P.M. in row 5 and the postmark checked; no clear page or postscript exists.
- [x] known-keys - the hcsolve hcp-1487 partial key (Pavuk, 30 Oct 2026) was the starting point and was completed here.
- [x] print - no printed solution of this card found (PRIOR_ART.md).
- [x] key-rebuild - the partial key was extended from the sense (Greycourt fixed y and u), then tested against 10,000 random keys (control.py).
- [x] retry - every unread group retried with the extended key; the one hole (dis[appo]int) stays under the postmark.

## Transcription doubts

- DIV or BAR1DOT (row 1 sign 5) - read: DIV (c); checked: image, decode, transcription; on the 1024 px scan (17 Dec 2026, enlarged, no overlay) a bar with a mark above is clear and the space below is smeared by graphite, so one dot against two cannot be settled at this size; the blind reader (sheet FM item 1) saw dots above and below; the decode wants d (*disappoint*), so the word is counted as a hole and the sign keeps its mark.
- signs under the postmark (row 1, end) - read: not read (? ? ? ?); checked: image, decode, transcription; the receiving postmark ring crosses the end of row 1 and two or three pencil marks show under it on the scan, none identifiable; the blind reader saw two marks (sheet FM item 7); the decode needs *appo* (four letters), an estimate from the word. Unresolved: marked.
- CUPBAR (row 8 sign 1, at the cut left edge) - read: CUPBAR (f); checked: image, decode, transcription; a sign is visible at the edge on the scan, its left part cut; the blind reader saw a sign there (sheet FM item 4); the decode gives *from*, with o, m, r read elsewhere. Resolved.
- THETA (row 4 sign 7) against CIRCLINE (row 7 signs 3-4) - read: different signs; checked: image, decode, transcription; on the scan the row-4 sign is a circle with a dark centre and the row-7 signs are circles on a through line; the blind reader judged them different (sheet FM item 3); the decode gives *leaving* and *will*. Resolved.

## Credits and tools

William L. L. Williams V (williamsv), with Google Gemini (sign transcription, key completion, first reading) and Anthropic Claude Opus 5.5 (checks on the scan, blind sheet, packaging); the blind reader of sheet FM. Earlier work: JOPPA5/hcsolve hcp-1487 (Tomáš Pavuk's project; partial key and reading by Claude Opus 5.5, 30 Oct 2026). Python only.
