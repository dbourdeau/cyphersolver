# voigt1667: Voigt’s false balance: a cipher answer in *Nova Arithmetica Juridica*, Hamburg 1667

Status: **read**
Key state: recovered

Not in the catalogue. The page shows a crop of the second copy, scan 66.

- Exemplum 45, leaf G iij verso: [Bayerische Staatsbibliothek, Munich, 4 Math.p. 383 (bsb10053926), scan 66; second copy 4 J.austr. 17#Beibd.1 (bsb10506454), scan 62](https://www.digitale-sammlungen.de/en/view/bsb10053926?page=66); 1062 signs; 217 of 221 cipher words (98.2%): read

Together 217 of 221 cipher words (98.2%). Words in clear on the page are not counted. A word counts only when the key gives it exactly; a word with a wrong, missing or supplied letter, or a number without a sure value, is a hole. Method: key recovered from ciphertext-only. Every printed line is a simple shift, and the shift grows by one from line to line, so the key can be found from the passage alone.

## The key

The alphabet has 24 letters (i and j are one letter, so are u and v). In the first line of cipher each letter is moved one place on, in the second line two places, in the third three, and so on to 23. In the second passage the count starts again with one. In addition a few signs stand for whole words: a bar for *Arm*, the sign of Libra for *Wage*, a triangle for *Gewicht*, a circle for *Schale* (once, in brackets, for *Auge*), two strokes for *multiplicirt*, a row of points for *Theile*. The meaning of the signs is taken from the sense and from the lines in clear, where Voigt uses the same signs.

## Why the key is right

The shift follows the lines without a break through 26 lines, and the words give connected German. The two arms of 13 and 12 parts agree with the sum in clear on the same page: 312 to 288. The 11 1/3 pounds do not: twelve pounds would give 11 1/13 (noted by the contributor).

## Found before

No earlier decipherment was found: the project’s own files, and a web search (30 December 2026). By the contributor’s look at the preface, the neighbouring problems and the end of the book, no key and no solution is printed there. The review opened the page with the cipher in both copies, not the rest of the book.

## The count

**Changed in the review.** The contributor counted eight words as slips of the printer, with r for x. The print has the x of the black letter there, which looks much like an r: *drohvexq* (theylung), *Noxx* (Denn), *gßxb* (sein), *hrxltgt* (schwere), *ystkbvbkmxf* (fabricirten), *btgaygxyg* (hangenden), *pylxyg* (werden), *Mgxhhgt* (Keuffer). They are right. Two other words are printed otherwise than he has them (*vwaqgw*, *ykdzks*), and *grossers* is printed with ä where the key wants a. Four words remain with a wrong letter. The 38 word signs are not counted, because their values come from the sense; if all of them were counted as holes, the figure would be 217 of 259 (83.8%).

## Checked in the review (30 December 2026)

The key was run by script (check.py) and the words were counted again. An AI agent compared the page images: every cipher line compared letter by letter with the second Munich copy (4 Math.p. 383, scan 66), and the upper half of the page also with the first copy (4 J.austr. 17, scan 62).  No person has checked the signs or the reading.

## Transcription doubts

- line 2 `vwaqgw` - read: st[eh]et; checked: image, decode, reader; the key gives styoet.
- line 5 `ykdzks` - read: seyten; checked: image, decode; the contributor has ykdiks (seyden).
- line 11 `ßdäeeqde` - read: grossers; checked: image, decode; ä taken as a.

## Remaining gaps

- four misprinted words: *st[eh]et*, *l[ie]gen*, *gl[e]ich*, *schw[e]r* - blocker: illegible; both copies have the same setting of type

## Escalation

- [x] siblings: no other cipher in the book, by the contributor’s look.
- [x] clear-pages: the clear text around the passage uses the same signs and gives the sum.
- [x] known-keys: not needed, the shift follows the line number.
- [x] print: no printed solution was found.
- [x] key-rebuild: the key is complete for the letters that occur.
- [x] retry: the open words were tried again with the words next to them.

## Credit

Bryce Adams (https://bryce.se), with Antigravity (Gemini): transcription, reading and translation (issue #5485, CC BY 4.0).  Counts, comparison with the page images where named, and files: the review (AI agent).
