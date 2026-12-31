# R5505, page 2: a blind copy of the signs under the period key sheet

**Status of this folder:** a blind check copy. The reading of record of the letter is `reading_R5505.md` in the target folder; the counts here belong to the check copy and do not set the state of the letter. A full reading with the same key sheet is issue #5668.

R5505 (ASMi, Carteggio Sforzesco, cart. 1598 no. 31; Tiberto Brandolini to Francesco Sforza, Fossa, 3 January [1453]) is already read
in part in this folder: 2,525 of 3,398 letters (74.3 %) on both pages, with the key recovered from ciphertext alone. PR #5662 tested
page 1 with the sheet "Cum d. T. ex Cremona xxi decembr. 1452" (DECODE R2853, P58), brought into the series by Mikael Hammarlind (#5622).
This folder does the same for page 2 (24 lines, image I30570 P2), with the same key, unchanged.

## Measure (one, held out)

| Lines | Scored letters | Agreement with the project's read words | Best of 200 shuffled keys | Median |
|---|---|---|---|---|
| L15-L24, held out (the one measure) | 338 | 0.8846 | 0.3254 | 0.2692 |
| L01-L14, descriptive | 677 | 0.9409 | 0.2969 | 0.2541 |

The criterion set beforehand (at least 0.85, and at least 0.30 above the best shuffled key) is met. The project leaves much of L15-L24 open
(nulls, seal note, signature), so this part has 338 scored letters against 398 free slots.

## Reading sheet (`mesure/reading.txt`)

| | page 2 | share | page 1 (PR #5662) | both pages | share |
|---|---|---|---|---|---|
| sure: exact key output | 314 | 92.1 % | 419 | 733 | 88.7 % |
| restored: one or more signs corrected by sense, marked `~` | 21 | 6.2 % | 47 | 68 | 8.2 % |
| probable, marked `?` | 2 | 0.6 % | 10 | 12 | 1.5 % |
| unresolved, key output kept in brackets | 4 | 1.2 % | 9 | 13 | 1.6 % |
| words | 341 | | 485 | 826 | |

By our rule (95 % of words sure) neither page 2 nor the letter is called read. Counting the restored words, page 2 stands at 98.2 % and the letter
at 97.0 %, but the restorations are ours and not blind. `check_reading.py` verifies that every word marked sure is the key output, in order.

What the sheet settles that the present reading leaves open or takes otherwise (page 2):
- L01: "ha mandato da mi Iacomo da Cesena suo famio". Both copyists, not told of #2687, coded the sign it corrects as the sheet's third o. The o
  inside *Iacomo* is written as a 6 with two dots; we count the name as restored. Who he is stays open.
- L01-L02: "ha me exposto (restored) tre cose".
- L06, L13: the runs before `olo` stand between the star and the three-ringed sign, so the sheet cancels them; also in L14, L21, L22 and L23.
- L07: "ma con la Signoria de Venetia non e mio pensero de ritornare".
- L11: "la impresa contra [ring with a cross inside] como homo de liberta, et che quanto aquistasse fosse de Sigismondo Pandolfo". The ring
  is probably the sheet's *Federicus de Urbino*, a small ring with crossed strokes. Probable only, on shape and sense.
- L11-L12: "li risposi de si, et [an] ... qualunche altro loco li paresse da le terre de la Signoria de Venetia in fuora".
- L14: "essendo costui homo de Re de Aragona, perche l'e in lega con essa" (*lega* restored: d and 3 stand apart).
- L16-L17: "heri parti da mi. Attendo a subita risposta: piazavi scrivere una littera a Duca de Modena".
- L18-L19: "perche quela se rende certissima non usiro de li soi comandamenti, ne faro se non quelo vorra la sua signoria".
- L20-L22: "ex Fossa tercio ianuarii. La copia de Duca de Modena dovea venire inclusa in questa; sera inclusa in una de Zanbono".
- L22-L23: "non vi maravagliate se non glie e lo mio sigolo" (*mio* restored; we take *sigolo* as the seal).
- L23-L24: "servitor Tibertus Brandolinus" (first letters restored).

Unresolved: L02 [tteria] ("sempre el ... contento"), L06 [i], L12 [an], L18 one sign without a value (an F with two bars). Probable: L04 *Signoria de
Venetia* (exact key output, but the sentence is not clear to us), L11 *Federicus de Urbino*.

Clear words and address: the clear words in brackets are quick copies and are not counted. The address on the outer side, in clear, reads to us
"[...]incipi et Ex.mo domino [... Fr]ancisco Sfortie vicecomiti [...] Mediolani [...] Papie Anglerie[que] comiti ac Cremone domino" (the left edge is
folded away in our image).

## How
- `PROTOCOL.md` was hashed with the script, the key, the brief, the reference and the image strips (`PROTOCOL-HASH.txt`) before any copying.
- On page 1 the brief had described the sheet's *m* badly. Here the shapes were taken again from the sheet: the copyists had two charts of signs cut
  from it, with codes and no values (private images, not included). No sign was relabelled afterwards.
- Two copyists worked separately. They agree on 1,403 of 1,467 places (95.6 %; 90.8 % on page 1). A third, also blind, settled the differences
  (`copistes/arbitrage.txt`, hashed before the measure and unchanged).
- Key: `mesure/key_R5505.tsv`, byte for byte the one of PR #5662. Script: the one of PR #5662 with other line numbers.
- Reference: the `read:` lines of `passes/read3_R5505.md`, page 2. Its unread runs and conjectures are free slots.

## Limits
- The reference is itself a partial reading made by sense; the measure tests signs and key together against its read words only.
- The reading sheet was made after the measure by the coordinator, before he opened the project's reading of page 2 (he knew #2687 and page 1). After
  comparing, only word divisions and one spelled-out *et* were corrected. The restorations are not blind.
- Most restorations choose between signs our images hardly separate: b and x, the plus and the sheet's third i, the o with a bar and the tt.
- Images: screen captures 857 px wide, about half the DECODE scan, not published here.
- The copyists are the same model, so their errors are not independent.
- Persons and places are not checked in outside sources.
- Copies, arbitration and reading by Claude models (Opus); no human has reviewed them.

Changes after hashing: the brief here has its local path replaced, so its hash differs from the recorded one.

Rerun: `python mesure/measure.py copistes/arbitrage.txt` (add `--dev` for L01-L14), `python mesure/check_reading.py`.

Credit: Mikael Hammarlind (key sheet, #5622 to #5652), D. Bourdeau's project (first transcription, recovered key, reading of R5505),
prabal-rje (independent key, PR #825), Jakub Frackiewicz (sign of line 1, #2687).
