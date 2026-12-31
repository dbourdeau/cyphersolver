# R5504, page 1: held-out check and fuller reading with the Cremona key sheet

**Status of this folder:** a blind check copy. The reading of record of the letter is `reading_R5504.md` in the target folder; the counts here belong to the check copy and do not set the state of the letter. A full reading with the same key sheet is issue #5664.

R5504 (ASMi, Carteggio Sforzesco, cart. 1598 no. 30, Tiberto Brandolini to Francesco Sforza, two pages) is already read in part
in this folder: 60.5 % of the letters over both pages, with a key recovered from the ciphertext alone. We reread **page 1 only**
(34 lines) from the image, with the sheet "Cum d. T. ex Cremona xxi decembr. 1452" (DECODE R2853, image P58, right page).

## Result of the measure

| Lines | Agreement with the project's third-pass reading | Best of 200 shuffled keys | Median |
|---|---|---|---|
| L25-L34, held out (the one measure) | 0.9384 | 0.3137 | 0.2717 |
| L01-L24, descriptive | 0.9147 | 0.3131 | 0.2750 |

The criterion set beforehand (at least 0.85, and at least 0.30 above the best shuffled key) is met. The reference was made in
December 2026 from another transcription and without the sheet, so the check bears on the signs and on the sheet's key together.
Only the words the project counts as read are scored (357 letters held out, 891 before them).

## Reading sheet (page 1, cipher words; clear passages not counted)

422 words: 350 sure (exact key output), 15 probable (exact, but sense or division open), 43 restored (one or more signs
corrected or supplied by sense), 14 unresolved. Exact key output: 86.5 %. With the restored words, 96.7 % have a place in the sense.
`reading.md` gives the text with every restored and unresolved word marked. Page 2 was not seen, and no human has reviewed
this, so we do not call the letter read.

## What the text says (page 1)

- Brandolini answers a letter brought by one of Sforza's couriers ("vostro cavallaro"?) and says how he will conduct himself "in questo et con Venetia".
- He reports a double dealing ("trattato dopio") offered to him: to put messer Manfredo da Corezo (Correggio) and all his men in his hands, and a way to have
  Padua ("dal cavo in Paduana"), Vicentina and Veronese, which he keeps "in pratica".
- His chancellor Piero Polo has come from Venice, with leave only. Venice wants no go-between other than conte Iacomo, who is to
  bring him back into its service.
- Venice has laid seven levies ("sette facione"), to be paid by the end of April, some 140,000 ducats, besides what it asks of the
  craftsmen, the priests and others; there is murmuring. They will raise some 300,000 ducats in all.
- The money is for horse and foot. 50,000 ducats go to conte Iacomo; the rest makes 3,000 lances at 30 ducats a lance, "nonanta
  milia" (90,000). The sum is right, which supports the hole restored in *nonanta*.
- No date and no signature stand on this page. The names are not checked in outside sources.

## New against the project's reading

- The sign the project writes `olo` closes a stretch opened by the star: everything between the two means nothing (rule of the
  sheet, applied by M. Hammarlind since #5622). Most of the runs left unread on this page are such stretches.
- Three rings in a row (L13) = *pratica*; t with a ring (L04, L15, L20, L24, L27) = *Venetia*; h with a tail (L02) = *Bologna*(?);
  `ex` (L02, L15, L17) = *non*, and probably L33.
- Sheet entries used here that the published table for R5506 already had: all of the above, *cavalli* and *fanti* (L30).
  The 19 entries we added from the sheet were frozen in the key; only Vo (`8+`, L01 and L16) and dd (`dd`, L17 and L23) occur, and dd is a
  misread null (o, division sign, o) in both lines. The other 17 are not tested here.

## How

- `PROTOCOL.md` was hashed with the script, the key, the brief and the reference before any copying (`PROTOCOL-HASH.txt`).
- Two copyists worked separately from a list of sign shapes without values (`COPY-BRIEF.md`). They agree on 1,804 of 2,014 places
  (89.6 %, clear words included). Most differences are one convention: copyist A wrote y and h where B wrote 9 and y.
- A third, also blind, settled the differences on the image (`arbitrated.txt`, hashed before the measure, not changed since).
  The coordinator, who knew the key, had given it a description in words of the shapes 9, y and h, and asked it to look again at
  every t, + and r for the shape h.
- Rerun, from `measure/`: `python measure.py ../arbitrated.txt`, the same with `--dev`, `python words.py ../arbitrated.txt reading_words.txt`.

## Limits

- The reading sheet was made after the measure by one reader who knew the project's reading. Some places were looked at again on
  the image then, not blind: the foot-soldiers sign in L30 and the p of *capitanii* in L34.
- Unresolved: L02 `ol`, L04 `ccnn`, L07 one sign, L08 `oidormtt` and `ancasto`, L09 `queaelo` and `ui`, L16 `rdcia`, L26 last sign,
  L27 end, L31 `cce` (*quante roc(c)e*? division open), L34 `nu`, `buegno`, `ualerate`.
- The shape list comes from #5622, so the way signs are told apart is not independent.
- Our images are screen captures 857 px wide, about half the size of the DECODE scan. They are not published here.
- Copies, arbitration and reading by Claude models (Opus); no human has reviewed them.

`COPY-BRIEF.md` has its local paths replaced, so its hash differs from the recorded one. `words.py` was written after the measure.

Credit: Mikael Hammarlind (identification of the sheet, published key tables, #5622 to #5652), D. Bourdeau's project (transcription,
recovered key and reading of R5504, used as reference), prabal-rje (independent key).
