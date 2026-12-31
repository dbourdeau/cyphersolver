# R5505, page 1: a blind copy of the signs under the period key sheet

**Status of this folder:** a blind check copy. The reading of record of the letter is `reading_R5505.md` in the target folder; the counts here belong to the check copy and do not set the state of the letter. A full reading with the same key sheet is issue #5668.

R5505 (ASMi, Carteggio Sforzesco, cart. 1598 no. 31; Tiberto Brandolini to Francesco Sforza, January [1453]) is already read
in part in this folder: 2,525 of 3,398 letters (74.3 %) on both pages, with the key recovered from ciphertext alone. This
folder tests page 1 with the sheet "Cum d. T. ex Cremona xxi decembr. 1452" (DECODE R2853, P58), brought into the series by
Mikael Hammarlind (#5622), and gives a reading sheet for that page. Page 2 is not covered. By our 95 % rule we do not call page 1 read.

## Measure (one, held out)

| Lines | Agreement with the project's read words | Best of 200 shuffled keys | Median |
|---|---|---|---|
| L29-L38, held out (the one measure) | 0.8987 | 0.2863 | 0.2379 |
| L01-L28, descriptive | 0.8859 | 0.2734 | 0.2389 |

The criterion set beforehand (at least 0.85, and at least 0.30 above the best shuffled key) is met. 454 letters are scored in L29-L38.

Post-hoc, not the result: our copying brief described the sheet's *m* badly, so both copyists wrote it `h` (a sign of value i),
73 times on the page, or `[5]`. Read as *m*, the held-out lines agree at 0.9295 (best shuffled key 0.3040).

## Reading sheet (`mesure/reading.txt`)

485 words of cipher, after taking those two shapes as *m*:

| | words | share | letters |
|---|---|---|---|
| sure: exact key output | 419 | 86.4 % | 82.9 % |
| restored: one or more signs corrected by sense, marked `~` | 47 | 9.7 % | 13.7 % |
| probable, marked `?` | 10 | 2.1 % | 2.0 % |
| unresolved, key output kept in brackets | 9 | 1.9 % | 1.4 % |

`check_reading.py` verifies that every word marked sure is the key output, in order. Most restorations choose between signs our images
do not separate: the sheet's third i, its third o and a plus with a short left arm (a).

What the sheet settles that the present reading leaves open or takes otherwise (page 1):
- L03, L07, L11: the unread runs before `olo` stand between the star and the three-ringed sign, so the sheet cancels them.
- L05-L06: "essendo a marzo el fine de la [s] ferma, l'uno per l'altro trovara megliore condicione": the contract (*ferma*) ends in March.
- L08-L09: "tore la impresa de queste sue terre (restored), intendendome con queli da Corezo", probably Correggio.
- L10: "che me dara de denari et gente": the ring with a dot is *denarii*.
- L12: "voi haviti troppo longo li denti": *troppo* rests on the sheet's pp, probable.
- L12-L14: "cercava|no cum esso lo accordo, et non mancava se non per voi, per la qual cosa non me pareria metterme ne le sue mani".
- L16, L29: one tailed sign looks like the sheet's *Bononia*: "la impresa de Bologna", "questi fuorusiti de Bologna". Probable, on shape and sense.
- L18-L19: "quelo che deve sperare"; L26: "tanto piu quanto"; L34: "per littera non e possibile possa chiarire la vostra mente".

Unresolved: L04-L05 [dol|ea], L05 [s], L10 [pehigronoli] (a name), L16-L17 [mm|denn], L17 [fo], L32 [l], L33 [ioi].

## How
- `PROTOCOL.md` was hashed with the script, the key, the brief and the reference (`PROTOCOL-HASH.txt`) before any copying.
- Two copyists worked separately from a list of shapes without values (`copistes/COPY-BRIEF.md`). They agree on 1,954 of 2,153 places
  (90.8 %; clear words count there too, and most of the gap is how clear words were grouped or t against plus). A third, also blind,
  settled the differences (`copistes/arbitrage.txt`, hashed before the measure and unchanged).
- Key (`mesure/key_R5505.tsv`): the tables of #5622, #5625, #5633, #5636, #5648 and #5652, and 17 entries of the sheet we added.
  None of the 17 carries a word of the reading (Federicus de Urbino turns up in a cancelled stretch; mm in L02, where we restore nn, and in L16, unresolved).
- Reference: the `read:` lines of `passes/read3_R5505.md`. Its unread runs and conjectures are free slots.

## Limits
- The reference is itself a partial reading made by sense; the measure tests signs and key together against its read words only.
- The reading sheet was made after the measure by the coordinator, who knew the project's reading. The restorations are not blind.
- Images: screen captures 857 px wide, about half the DECODE scan, not published here. A mouse pointer hides a sign in L29.
- The copyists are the same model, so their errors are not independent.
- Persons and places are not checked in outside sources. Clear passages were copied quickly and are not part of the count.
- Copies, arbitration and reading by Claude models (Opus); no human has reviewed them.

Changes after hashing: the brief here has its local paths replaced, so its hash differs from the recorded one.

Rerun: `python mesure/measure.py copistes/arbitrage.txt` (add `--dev` for L01-L28), `python mesure/check_reading.py`.

Credit: Mikael Hammarlind (key sheet, #5622 to #5652), D. Bourdeau's project (first transcription, recovered key, reading of R5505),
prabal-rje (independent key, PR #825), Jakub Frackiewicz (page 2, #2687).
