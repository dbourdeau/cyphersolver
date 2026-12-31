# R5504, page 2: held-out check and fuller reading with the Cremona key sheet

**Status of this folder:** a blind check copy. The reading of record of the letter is `reading_R5504.md` in the target folder; the counts here belong to the check copy and do not set the state of the letter. A full reading with the same key sheet is issue #5664.

R5504 (ASMi, Carteggio Sforzesco, cart. 1598 no. 30, Tiberto Brandolini to Francesco Sforza) is read in part in this project: 60.5 % of
the letters over both pages, with a key recovered from the ciphertext alone. Page 1 was reread in `../r5504-3112/` (#5659). This folder
does the same for **page 2**, an opening of 34 lines on the left (G01-G34) and 21 on the right (D01-D21), with the same key file, unchanged.

## Result of the measure

| Lines | Agreement with the project's third-pass reading | Best of 200 shuffled keys | Median |
|---|---|---|---|
| D01-D21, right-hand page, held out (the one measure) | 0.9590 | 0.3398 | 0.2969 |
| G01-G34, left-hand page, descriptive | 0.9412 | 0.3178 | 0.2689 |

The criterion set beforehand (at least 0.85, and at least 0.30 above the best shuffled key) is met. The reference was made in December
2026 from another transcription and without the sheet, so signs and key are tested together. Only the words the project counts as read are
scored (512 letters held out, 1,309 on the left); on the right-hand page the free slots (876) outnumber the scored letters.

## Reading sheet (cipher words; clear passages not counted)

| | words | sure | probable | restored | unresolved | sure + probable | with the restored words |
|---|---|---|---|---|---|---|---|
| Page 2, left | 412 | 374 | 9 | 22 | 7 | 93.0 % | 98.3 % |
| Page 2, right | 186 | 155 | 12 | 15 | 4 | 89.8 % | 97.8 % |
| Page 2 | 598 | 529 | 21 | 37 | 11 | 92.0 % | 98.2 % |
| Page 1 (#5659) | 422 | 350 | 15 | 43 | 14 | 86.5 % | 96.7 % |
| Both pages | 1,020 | 879 | 36 | 80 | 25 | 89.7 % | 97.5 % |

Sure = exact key output that makes a word in place; probable = exact, sense or division open; restored = one or more signs corrected or
supplied by sense. Our threshold for calling a letter read is 95 % of words sure or probable. The letter stands at 89.7 %, so we do not
call it read. No human has reviewed this. `reading.md` marks every restored and unresolved word.

## What the text says (page 2)

- The sums of the Venetian army go on from page 1; the money left will not keep the men in the field, and horses will have little fodder.
- A levy of one per cent on the mainland was proposed in the *Consiglio de Pregati* and failed "per dubito di populi". A loan by a hundred
  gentlemen at 1,000 ducats each, and others at 500 and at 200 or 300, repaid within some years (*sette* is restored), failed too.
- Antonio da Pesaro wrote to Venice from *Perosa* after going to "the king". Sforza is told to hold someone back, or draw him into Lombardy.
- Brandolini waits for conte Iacomo's chancellor. A quarrel over Castiglione: conte Iacomo's men, messer Carlo, the *proveditore*.
- Iacomo Lauredano's answer; Iacomo Antonio Marcello elected *proveditore* and refusing; then Ghirardo Dandolo.
- He waits for messer Galaotto da Canedolo, to carry out the *trattato*.
- The date: "Ex Fossa, decimo ottauo ianuarii", **18 January** [1453]. The project table has "[10] January". The date is
  exact key output. The two copyists differed on two of its signs (x or b in *ex*, t or h after *decim*); the arbiter settled both blind.
- A postscript on Simon Rigone, the dealings of Novellara and Manfredo da Correggio; signed *seruitor tibertus brandolinus* (*tibertus*
  restored: one sign read as o for s).

The names are not checked in outside sources.

## Signs worth a note

- The sign written `Sx` by the arbiter in G09 and D14 stands where *terra* and *terre* need rr. The sheet has a xi-like sign for rr; the
  key file has it as `rr`. The measure was run with the arbiter's code, value *Signoria de Florentini*.
- `a o` at the head of G16, D07, D08 is probably the null `w` (two joined rings), as copyist A had it.
- `6` and `S6` (o) and `8` (s) were confused in G04, D19 and D20 (*seria*, *auisare*, *tibertus*), and K for J (l for u, or u for l) in G01 and G24.

## How

- `PROTOCOL.md` was hashed with the script, the key, the brief and the reference before any copying (`PROTOCOL-HASH.txt`).
- Two copyists worked separately from a list of sign shapes without values, with four rows of page 1 as a worked example of the codes
  (`COPY-BRIEF.md`). They agree on 2,776 of 2,876 places (96.5 %, clear words included).
- A third, also blind, settled the differences on the image (`arbitrated.txt`, hashed before the measure, not changed since).
- Rerun, from `measure/`: `python measure.py ../arbitrated.txt`, the same with `--dev`, `python words.py ../arbitrated.txt reading_words.txt`.

## Limits

- The reading sheet was made after the measure by one reader who knew the key, page 1 and the project's reading of page 2. He looked at
  G08, G09, G12, G16, G17, G29, G33, D07, D08, D11, D14, D15 and D18 again on the image then, not blind.
- The shape list comes from #5622, and the note in the brief on how y, 9 and h differ was written by someone who knew the key. The way
  signs are told apart is therefore not independent.
- Damage: a mouse pointer of our capture hides signs in G11; tears or holes in G12, G13, G16, G25, G29, G33, G34, D14, D15, D18, D19; a fold in D08,
  D10 and D11; the lower edge of G24 is cut in our capture. *hauerne*, *de sette* (G13) and *mai* (G33) are restored at such places.
- Unresolved: G11 one sign under the pointer, G12 after *ducento*, G16 after *el*, G17 `eg`, G25 after *castiglione*, G29 before *non*, G34
  end, D08 `oi`, D10 `o?ur?zra`, D11 `sero??u`, D18 `e?ugasse`.
- Our images are screen captures 796 px wide for the opening. They are not published here.
- Copies, arbitration and reading by Claude models (Opus).

`COPY-BRIEF.md` has its local paths replaced, so its hash differs from the recorded one. `words.py` is the script of page 1.

Credit: Mikael Hammarlind (identification of the sheet, published key tables, #5622 to #5652), D. Bourdeau's project (transcription,
recovered key and reading of R5504, used as reference), prabal-rje (independent key).
