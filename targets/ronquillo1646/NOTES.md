# ronquillo1646: Antonio Ronquillo to the Duke of Arcos, Rome, April 1646 (AHNOB OSUNA,C.3456, D.102 and D.104): the royal cipher K1 extended from two decipherments of the time

Status: no write-up. Solved at the time (the decipherments D.103 and D.105 lie in the same bundle; the text is theirs). New here: the match with the K1 key, about 90 sign values that the 1645 key does not have, and one held-out test (0.857 of the letters of D.102, best of 200 shuffled keys 0.286; the 1645 key alone 0.745).

Contributed by Brice Dudout (L'Europe chiffrée), 22 Dec 2026, with Claude Opus 5.6 agents. Images: PARES 6449321 (D.102-103) and 6449341 (D.104-106), Ministerio de Cultura, Archivo Histórico de la Nobleza, downloaded 28 Oct 2026. None is included.

## Documents

| Piece | Content | Role |
|---|---|---|
| D.102, 2 pages | Ronquillo to Arcos, Rome 25 April 1646, closed 27 April; 606 cipher signs | held-out test |
| D.103, 2 pages | clear copy by a clerk | decipherment of D.102 |
| D.104, 4 pages | Ronquillo to Arcos, no date; 1,389 cipher signs, stops at "sequestar la" | source of the new values |
| D.105, 8 pages | clear copy by a clerk, longer than the cipher pages we have | decipherment of D.104 |
| D.106, 3 pages | Italian cipher table, 100-480 | not used: it does not fit these letters, nor D.107 |

D.107 (Ridolfi) is `ridolfi1646`. Catalogue 748 covers D.102-106 and is still marked "attempted, open": the decipherments of the time answer it for D.102 and D.104.

## Key

`key.tsv` has every sign used in the two letters, with its source: the 1645 key (`ronquillo1645`, with values first given in `albornoz1648` and `albornoz1646`), D.104, or D.102. The new values fill gaps in the series: *ban, ben, bon* = las, les, los; *60, 61* = tan, ten; *zen, zen÷* = mente, miento; *119, 121, 134, 135* = duque, Dios, despues, despacho; *206, 207, 208* = papa, principe, principe Tomas. Underlined letters are words, most in c: J como, Y cuidado, G correspondencia, R confianza, V confusion.

Two points differ from the 1645 folder:
- Sign names. Here the sign with three joined humps (m) is always *y* or *i*, the open one (u) is *u*, and F is *r*. The 1645 key lists m = u (with m = y as a second value), u = m and the sign ƒ = u. We think these are names given to different shapes, not a change of key; nobody has compared the two hands side by side.
- Numbers above 309 (330, 400, 500) and the hash sign have no counterpart in the clear. They stand at the end of a passage. A small crossed mark above a sign also means "drop it" (ten cases).

## Test

`verification/PROTOCOL.md` was written and hashed before any alignment. D.104 was aligned with D.105, the extended key frozen (`verification/FREEZE2.sha256`), and D.102 decoded once and compared with D.103.

| Key | Agreement with D.103 |
|---|---|
| extended key | 0.857 (bar 0.85; margin over the best control 0.571, bar 0.30) |
| 1645 key as published | 0.745 |
| 1645 key, sign names m, u, F and 2 put right (computed after the test) | 0.770 |
| 200 shuffled keys | best 0.286, mean 0.237 |

`verification/align.py` and `measure.py` had their file paths made relative after the freeze, so their hashes differ from `FREEZE2.sha256`; the result is the same line for line.

Departures from the protocol: the word limits of single witnesses were set by hand from the clear text, before D.102 was aligned; the hashes were not sent outside this machine before the run; the author had seen all pages, clear and cipher, before writing the protocol. The values taken from D.102 came after the test and are marked so. The clear text of D.105 was corrected after the test on one point: 1U200 horse, not 1,000 (the cipher has "mil y 200").

## Transcription doubts

Two AI readers transcribed the cipher without seeing the clear pages (`verification/readerA.txt`, `readerB.txt`); they agree on 1,874 of 1,995 signs (93.9%), and about 45 of the 121 differences come from one choice (reader A writes X- where reader B writes F). No person has checked the signs.
- `61` (D.102 p2L2) - read: `61`; checked: image, decode; reader B has 65, reader A 61, the clear needs *ten* in "entretendrian".
- `S` (D.102 p1L8) - read: `[S]`; checked: image, decode; the clear needs *f* in "frayle"; one case, no value given.
- `54` (D.104 p1L21) - read: `[54]`; checked: decode; with *el* after it, it writes the end of "despues"; the cut is not clear.
- `50+` (D.104 p4L21) - read: `[50+]`; checked: image; blotted, perhaps struck out.
- `sen` (D.102 p1L14) and `sin` (D.104) - read: as written; checked: decode; both stand for *aunque*, perhaps one sign.
- `ha+`, `q` (D.104 p4) - read: no value; checked: decode; one case each ("cautiuauan", "platica").

## Prior work

Searched 22 Dec 2026: this repository (targets, catalogue, leads), its open and closed issues and pull requests for "OSUNA C.3456" and "Ronquillo Arcos": only #403 and #421, both on D.107. PR #3099 (impossiblebearclaw, open) gives 7 = h, soz = cho and san = auisa from other letters; we found the same three here on our own and credit it. Not searched again today: DECODE and Cryptiana (no match for this bundle in our notes of 28 Oct 2026).

## Remaining gaps

- Five signs without a value (S, 54, q, ha+, 50+), one case each - blocker: workable (other K1 letters of 1645-46).
- One-witness values, about 55 - blocker: workable (same).
- Cipher pages of the end of D.105 - blocker: needs-physical-access (not among the 15 images of the item).

## Escalation

- [x] siblings: K1 letters in this repository compared; 121 = Dios and soz = cho are used for `albornoz1646`
- [x] clear-pages: D.103 and D.105 transcribed
- [x] known-keys: `ronquillo1645` key applied
- [ ] print: Ronquillo's letters of 1646 in print not searched
