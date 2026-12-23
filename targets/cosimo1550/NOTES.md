# An unsigned report to Cosimo I, 18 July 1550 (ASF, Mediceo del Principato 398, cc. 191-192): key taken from the decipherment of the time

**The frozen test of this key failed**: 0.814 against a bar of 0.85 set beforehand (best of 200 permuted keys 0.264). The key is published because the clear text and the cipher are both present, not because it is validated.

Status: **already solved at the time**. c. 191r is the decipherment of c. 192r, which the lead (2329) had left open. New here: the transcription, the alignment and the key. No new reading is claimed; no write-up.

Contributed by Brice Dudout, with a Claude agent (claude-opus-5-6). No person has checked the figures against the images.

## Document

One leaf of figures, 19 lines, 613 groups, 52 different (`transcription.txt`). The start of nearly every line is lost in the binding (`[..]`). The inventory gives it as anonymous, Florence, 18 July 1550, "In cifra". The clear text (`contemporary_clear.txt`) speaks of Marcantonio Spinola, servant of the King of Bohemia, of a rumoured marriage, and of Siena. The sender is not identified here.

## System

- A dot **under** a figure makes it a group of its own (0-9); figures without a dot go in **pairs**.
- Letters: 0 a, 1 e, 2 i, 3 o, 4 s, 5 t, 6 u, then 8 d, 9 b, 10 c, 11 f, 12 g, 13 h, 15 m, 16 n, 17 p, 18 q, 19 r, 22 z, 24 l; second vowels at 20 e, 21 a, 30 i, 40 o.
- Words from 23 up (23 *et*, 38 *non*, 42 *che*, 52 *per*), names from 65 up (75 *Re*, 77 *Re di Francia*, 90 *Siena*).
- Pairs with **two dots over** them (after *Re di Francia*, and at the end) match nothing in the clear: taken as nulls.

The decipherer smoothed a little: the figures give *fa gran...* where the clear has *ha fatto*, and *a fatto le sempr...* where it has *anzi fattoli sempre*.

It is **not** the table of `targets/pavia1548`: 3 is *o* here, 16 *n* (there *r*), 24 *l* agrees.

## Test

Key from lines 1-4 only, applied to lines 5-13; one measurement; protocol hashed locally first (`verification/frozen/`, protocol in French).

| | |
|---|---|
| groups covered | 267 of 288 |
| letter agreement | **0.814** (bar 0.85): **failed** |
| best of 200 permuted keys | 0.264 |

Most of the loss is code words absent from lines 1-4 (*Re de Romani*, *Cardinale*, *V. Ex.a*, *Re di Francia*, *franzesi*). No second measurement was made. Values with "added after the test" in `key.tsv` are untested; lines 14-19 were transcribed later, with the key and the clear known.

Not blind: the clear text had been read first. The hashes have no outside time stamp.

## Transcription doubts

- 14 (l. 2) - read: 14, value *Duca* from the clear; seen once; checked: image, decode; stays doubtful
- 69 with a dot over the 6 (l. 17) - read: 69'; value *quanto* from the clear; the same figures without the dot are *franzesi*; stays doubtful
- 0? (l. 16) - under a blot; read from the clear
- 4? (l. 4) - end of line; probably the first figure of 42 *che*

## Prior art (22 December 2026)

- Repository: lead 2329 (`research/leads.json`, vetted 6 November; corrected 12 December for Mediceo 399); no target, and no pull request found by a search for "Mediceo 398".
- HCPortal AI register (2184 records): no hit for "Cosimo"; "Mediceo" gives 12 records, of which three were opened (other letters).
- Cryptiana: 33 pages of about 320, the thematic ones on Italy, Spain, Savoy, Mantua among them: no Cosimo, no Mediceo.
- DECODE: **inconclusive**, not searched live (sign-in); the lead's search of the harvested dump gave nothing.
- The Florentine chancery key books (*Chiavi delle cifre del Carteggio di Cosimo I*) are not online: not compared.

## Remaining gaps

- line starts in the binding (needs the original or another photograph)
- a test of the completed key on another letter in the same table
- the sender
