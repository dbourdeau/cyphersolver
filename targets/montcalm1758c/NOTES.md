# Montcalm to the Marine minister, Carillon, 1 Sep 1758 (ANOM COL F3 15 f.194): the figures, tested blind against the code I table

Status: read (period interlinear decipherment; code I test not confirmed under the PREREG).

Contributed by Brice Dudout with AI agents (Claude Opus 5.5), 23 Nov 2026.
Images: Archives nationales d'outre-mer (France), COL F3 15 f.194, IREL images FRANOM82_247MIOM013_F3_015_336-337
(free reuse, ANOM decision 2018-1, with credit); images are not in this folder.

## What this is
`targets/montcalm1758i/NOTES.md` ("Known plaintext of a second letter in this code (cipher unseen)") asks for the figures
of F3 15 f.194 to test the frozen table e001295272 on a text it has never seen. ANOM's IREL viewer now serves the
microfilm of F3 15 (ark 665694.3072240, 653 views). The letter is in figures (groups of 1-3 digits separated by dots,
values up to 697), with the **period decipherment written above every line**, signed by Montcalm.

## Prior work
Already solved: the clear text is the interlinear period decipherment; LAC's transcript (C-10528, frames 1188-1189)
copied it and montcalm1758i already quotes it; Richard 1899 summarises it. We add the figures and the test only.

## Test (protocol hashed before any computation: PREREG_fr.md, SHA-256 c29c5c8e...)
- Key: `table_e001295272.tsv` as frozen upstream (SHA-256 d13fcfac..., identical to `key/FREEZE.txt`), no correction.
- Portion: the whole letter, 311 groups (cipher.txt), against the gloss as transcribed then (gloss_frozen.txt), both
  hashed before the run.
- Measure: difflib character ratio after normalisation (a-z only); 200 shuffled tables, `random.Random(20261123)`.
- Criterion fixed in advance: >= 0.85 and >= best control + 0.30.
- **Result: 0.8465; best control 0.2325; mean 0.148. Margin met; absolute threshold missed by 0.0035 → by the PREREG,
  not confirmed ("non confirmé").**
- Words: 131/194 gloss words (67.5%) supported letter for letter.
- Exploratory, declared after the measurement (not a pass): the same table with the Lévis close-up readings
  (`levis_detail_concordance.tsv`, agreed_reading) gives **0.891** (controls best 0.236), 145/194 words (74.7%).
  Gains: cells 2 *nécessaire*, 16 *na*, 355 *homme* (frozen *honteuse*), which the Lévis copy supplies.
- Exploratory, after the fact (24 Nov 2026): two misreadings of the gloss, pointed out by Daniel Bourdeau, are
  corrected in gloss.txt ("ou la Belle Rivière" for "de la Belle riviere", "toute la campagne" for "pour la
  campagne", as in LAC's transcript and the decode). The frozen table against the corrected gloss gives **0.8517**
  (controls best 0.2332; result_exploratory_gloss.txt). Like the 0.891, it is not a verdict: the result stays 0.8465,
  not confirmed.

## What it shows
The 1 Sep 1758 letter is in code I (the Marine cipher Moras sent Montcalm), as montcalm1758i supposed. Remaining
misses are cells 1-20 absent from the LAC photograph, a few doubtful cells and probably some of our misreadings
(5 marked *, 8 groups marked ? as cut at the page edge or illegible; counted in cipher.txt at the write-up, 1 Dec 2026,
where this line had said 4 and 7). Useful for settling cells: e.g. 359 160 654 515* under "armée pour" (the line
had said 582 445 382, which the table gives as in-depen-da, under "indépenda[ment]"; corrected at the write-up),
615 16 183 under "Canadiens" (ca-na-di; 16 = na in the Lévis reading; corrected from "n" at the claims review, 1 Dec 2026).
The first sentence of this section is the contributor's conclusion; it is not what the pre-registered
test found, which is "not confirmed" (0.8465 against the 0.85 fixed in advance). The write-up reports the test as
failed and the code I attribution as likely but not shown by it (1 Dec 2026).

## Files
cipher.txt, gloss.txt (corrected), gloss_frozen.txt (as measured, SHA-256 b6e63ae1...), measure.py, result_frozen.txt,
result_exploratory_levis.txt, result_exploratory_gloss.txt, PREREG_fr.md.
translation_en.txt (English of the gloss, taken from targets/montcalm1758i/NOTES.md, added at the write-up).
Rerun: `python3 measure.py ../montcalm1758i/key/table_e001295272.tsv cipher.txt gloss_frozen.txt` (rerun at the
write-up, 1 Dec 2026: 311 groups, 0.8465, best control 0.2325, NON CONFIRME, as recorded).

## Transcription doubts

Listed at the write-up (1 Dec 2026) from the * marks in cipher.txt. The image was not rechecked at the write-up
(the ANOM image server is not reachable from that session), so none of these is settled on the image.
- 515* (r03, 4th group) - read: 515; checked: decode only, image not rechecked; the table gives 515 = be, which fits "la Belle Rivière" at r06 but not "armée pour" here (359 160 654 515 = gre e e be): probably a misreading or a value the table lacks. Open.
- 615* (r07, 1st group) - read: 615; checked: decode only, image not rechecked; 615 = ca gives "Ca[n]adiens" here and again at r12, where 615 is unmarked: the decode supports the reading.
- 183* (r10, 7th group) - read: 183; checked: decode only, image not rechecked; "douze" is 213 133 263 (do-v-se) at r05, and 183 = di here gives do-di-se: 133 is probably the figure. Open.
- 508* (r11, 2nd group) - read: 508; checked: decode only, image not rechecked; 508 = ru fits "ruines" at r18 but not "On en a mis" here. Open.
- 323* (r12, 3rd group) - read: 323; checked: decode only, image not rechecked; 323 = beau where the gloss has "pour" (seul-e-ment beau un mois); 523 = pour elsewhere in the letter, so 523 is probably the figure. Open.

## Write-up

Written up 1 Dec 2026: docs/montcalm1758c.html. The page reports the pre-registered test as not confirmed, links
targets/montcalm1758i (whose NOTES asked for this test) and gives the gloss as the text of the letter.
