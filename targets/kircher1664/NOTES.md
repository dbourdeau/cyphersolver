# Notes — Athanasius Kircher to Duke Augustus (APUG 563 ff. 179v & 181r, Cat. #478)

Status: read (144/144 syllable cells = 100.0%, mechanical transposition using Kircher's own 12×12 numerical key grid on f. 179v).

## Cipher system and verification

- **System**: 12×12 (144-cell) syllable transposition cipher. Folio 179v supplies the key grid containing every integer from `1` to `144` exactly once, headed with the Latin instruction: *"In quadrato hoc numerico continentur numeri ab unitate ... ordine serie naturali usque ad ultimum quae est clavis; et iuxta seriem naturalem numerorum in lectione procede, in correspondentibus casellis recollige syllabas et habebis arcanum."*
- **Plaintext**: Six lines of Latin elegiac verse (three elegiac distichs: *Tot tibi sint, Princeps, grates... / Dux sit Augustus, libris mea Musa docebit*) framed by a salutation (*Serenissime Princeps*) and subscription (*Vale, S. Romani Imperij decus. Serenita[ta]tis Vestrae humilis et devotus servus Athanasius*).
- **Historical corroboration**: In Kircher's follow-up correspondence summarized on the Würzburg *August–Kircher* overview page, Kircher specifically corrects Duke Augustus's misreading of *Cereris* (cells 44–46: `ce-re-ris`, in *Quot coeli volucres, Cereris quot grana per arva*) as *Celeris*.

## Transcription doubts

- **Cell 23** (`r12 c08`, `pis`): Heavily corrected in ink over an earlier syllable, partially blotted; meter and sense (*quot pisces pelago*) confirm `pis`.
- **Cell 31** (`r08 c02`, `nae`): Ink correction over an earlier syllable; meter and sense (*quot arenae in littore ponti*) confirm `nae`.
- **Cell 72** (`r08 c08`, `ma`): Clearly written `ma` without `e` (giving `magnae anima` for grammatical `magnae animae`); left diplomatically as `ma` in `transcription.txt` and marked `anima[e]` in `reading.md`.
- **Cell 85** (`r09 c09`, `ge`) and **Cell 94** (`r11 c11`, `tis`): Earlier syllables (`quot` / `quos`) struck through in ink and replaced immediately below by `ge` (*Ingenio*) and `tis` (*virtutis*).
- **Cells 126–127** (`r10 c01` and `r10 c11`, `ta` and `ta`): Both cells read `ta` (producing `Serenitatatis`, a dittography in the manuscript grid).

## Remaining gaps

- All 144/144 cells of the 12×12 cryptogram on ff. 179v and 181r are read.
- Folios 88r–89v of APUG 563 (the separate covering letter) and any other folios of ff. 179r–181v not reproduced on the Würzburg site were not available online and are outside the scope of the two transcribed 12×12 grids.

## Escalation

- [x] High-resolution scans of APUG 563 ff. 179v (`botschaft_1a.jpg`) and 181r (`botschaft_2.jpg`) acquired from the University of Würzburg archive page.
- [x] All 144 cells verified as a bijection 1..144, mechanically replayed with 0 silent diffs, and tested against 5,000 random 144-cell permutations (`control.py`).
- [ ] No further escalation required; ready for verification and PR submission.
