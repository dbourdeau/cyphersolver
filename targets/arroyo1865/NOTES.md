# Luis de Arroyo’s two confidential dispatches from New York, January 1865

The enclosure to No. 3 reports organizing against the Mexican Empire in New York. Arroyo names General Benito Quijano’s house as a meeting place and reports the arrival of a man who says he is in exile. Only the duplicate asks the minister to verify the report. Four days later No. 4 quotes the French consul on Santa Anna’s supporters and plans for a newspaper. These are reports of allegations.

## Documents and reading

The [catalogue entry](https://cyphersolver.com/solve/1467.html) groups five handwritten pages under CEHM-Carso, Fundación Carlos Slim, VII-3.2.106.1. The docket references pair the sheets with their covers. Arroyo wrote from New York on Imperial consulate stationery printed for New Orleans. He addresses the minister by office. The name José Fernando Ramírez follows from [his tenure](https://historicas.unam.mx/publicaciones/publicadigital/libros/388/388_04_02_vidaobra.pdf#page=58). The office served Maximilian. The references to Juárez and Seward on the fourth sheet lie outside the extracted message.

| Dispatch | Images and covers | Texts | Sure cipher words |
|---|---|---|---|
| No. 3, duplicate, 18 January, 38 (2 bis) | [1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/VII-3/2/106/1/VII-3.2.106.1.0001.jpg) · [2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/VII-3/2/106/1/VII-3.2.106.1.0002.jpg) · [109](https://visor.cehm.org.mx/assets/docx/fondos/jzd/VII-3/2/109/1/VII-3.2.109.1.0001.jpg) | [Spanish](reading_no3_dup.md) · [English](translation_no3_dup.md) · [extraction](decryption_no3_dup.txt) | 144/150 (96.0%) |
| No. 3, original, 18 January, 38 (1 bis) | [3](https://visor.cehm.org.mx/assets/docx/fondos/jzd/VII-3/2/106/1/VII-3.2.106.1.0003.jpg) · [4](https://visor.cehm.org.mx/assets/docx/fondos/jzd/VII-3/2/106/1/VII-3.2.106.1.0004.jpg) · [108](https://visor.cehm.org.mx/assets/docx/fondos/jzd/VII-3/2/108/1/VII-3.2.108.1.0001.jpg) | [Spanish](reading_no3_orig.md) · [English](translation_no3_orig.md) · [extraction](decryption_no3_orig.txt) | 135/142 (95.1%) |
| No. 4, 22 January, 38 (3 bis) | [5](https://visor.cehm.org.mx/assets/docx/fondos/jzd/VII-3/2/106/1/VII-3.2.106.1.0005.jpg) · [110](https://visor.cehm.org.mx/assets/docx/fondos/jzd/VII-3/2/110/1/VII-3.2.110.1.0001.jpg) · [Ministry decipherment 107](https://visor.cehm.org.mx/assets/docx/fondos/jzd/VII-3/2/107/1/VII-3.2.107.1.0001.jpg) | [Spanish](reading_no4.md) · [English](translation_no4.md) · [extraction](decryption_no4.txt) | 108/108, existing decipherment |

No. 3 totals **279/292** word occurrences across two copies of one message. Each word containing brackets counts as one hole even if a proposed correction makes sense. The counts use the reading audit’s letter runs. Santa Anna is two words and the superscript abbreviation for por is rendered pr. as one. Initials count individually. No. 4 and filler are excluded. Of the 279, 179 use only unchanged first-pass cells, 58 touch a revised cell within the first 63 positions or their verso reuse, and 42 need the fitted end of the grille. Crossing a boundary into that end counts as depending on it. These are reading counts, not predictions of unseen words.

## Key recovered based on adjacent plaintext

The same locations across 15 rows give connected Spanish in an irregular order. A fixed numbered grille with intervening cover text explains this pattern. The [key](key.tsv) records an inferred route in scan coordinates. Neither the template nor the numbers on its apertures survive in the material inspected. The lower-right figures read 63 on page 5, 7 on page 2 and 5 on page 4. The last two sheets restart at position 1.

1. Pair page 5 with the [transcription](ref107_clear.txt) of 107. For comparison, shorten Sr to S, expand the second Gral to general, and replace Boston y Cincinati with Boston y en Cincinnati. After folding accents and removing nonletters, the reference grows from 471 to 476 letters. Two exact parses using distinct cells take 63 and 64 cells. The shorter one gives the observed stop and fixes the first 63 positions.
2. Transfer that order without re-fitting to the first transcriptions. In a row, assign the closest unused cell and position first, within 90 pixels. All 63 positions get cells on each recto. For example, the duplicate opens with No cabe du | da en que se tra | baja fuer | te | mente contra. Some raw matches drop parts of split cells or include filler.
3. A trial extension selected eleven cells from the duplicate, grouped them into blocks and tested 24 orders with the verso opening as context. This **failed** on the other copy. Its table is retained solely to reproduce the failed trial.
4. Compare both copies after checking their cell divisions and handwriting. After Navarro, the duplicate has already reached Sr. Enriqu. At the other end the original continues on its verso with do de esa el Sr. Palmier[i/y]. Pair unused cells in the same row, allowing each cell once. At each step require the shorter string to be a prefix of the longer. Only one complete path joins these anchors at either 45 or 90 pixels, allowing i or y at the last letter. It uses 14 pairs without specifying the number in advance. For example, Ri | vera in one copy overlaps Ri | ve | ra in the other. The path ends at position 77. This uniqueness depends on the collation and the chosen anchors.

## Controls and limits

The first transcriptions and the initial key were fixed locally in that order. The sheets had been seen during transcription and earlier work on fragments. The original had already been scored through position 63 before the extension trial. There was no public freeze or separate reference text for No. 3. The filenames containing “blind” refer only to the local experiment.

For the rectos the comparison uses 10,000 shuffles of the same cells. The original run inadvertently used the default order 5 model trained with spaces on input stripped of spaces. The order 4 repeat uses an unspaced training alphabet. Counts include ties.

| First-pass cells | Default order 5, z and count | Order 4, z and count | Spanish split words, count at least tied |
|---|---|---|---|
| Page 1, 1–63 | +5.71, 0 | +6.97, 0 | 7 joins, 0 |
| Page 3, 1–63 | +6.01, 0 | +5.43, 0 | 4 joins, 5 |
| Page 3, trial 64–74 alone | +0.11, 4,634 | +0.27, 4,021 | 2 joins, 555 |

Enumerating the short versos gives order 4 ranks of 565/5,040 and 64/120. The strength lies in the rectos. Applying the fitted order to the two raw tails yields a longest common substring of 20 letters. After collation it is 86. The [post hoc comparison](full77_collated_eval.json) shuffles the same paired cells together and tops out at 27. It omits the work of choosing, ordering and revising cells, so it cannot establish a probability for the reconstruction.

Run `python3 targets/arroyo1865/check_order.py` from the repository root to check the alignment, transfer, controls and reconstruction. The original local es-gutenberg.txt corpus had SHA-256 `5872b0a6ffcf62e2c9d48ecc9109b55e83978472a20dfc83ce365f37bba68e04`. The [replay](replay.py) uses the collated sheets, with filler retained. The substitution validator is inapplicable to a transposition. The physical pages, the [changes](collation_diff.tsv) and the two different divisions of the message are the checks on the reading.

## Transcription doubts

- Page 1, slots 8–9 and page 3, slot 9 — read: n | unca es and nunca es. Checked: image, decode, transcription. The initial upstrokes and the small separate es at the right are hard to divide. Flag nunca in the duplicate and es in the original.
- Page 1, row 8 — read: baja aquí, then a separate y. Checked: image, decode, transcription. The visible y falls between positions 19 and 39. Page 5 ends the corresponding cell near x670. The duplicate’s vario[s] lacks a certain plural ending.
- Page 3, slots 35, 37–38 — read: Sar[d] and otr[os]. Checked: image, decode, transcription. The duplicate and 107 have Sard. The first line looks like otr before os on row 4. The exact join remains doubtful.
- Both copies, slot 46 — read: [?días]. Checked: image, decode, transcription. Both first passes give dice. The syntax suggests días, but the letter forms do not settle it.
- Pages 1 and 3, slots 70–74 — read: [?Guibliesa] and J. de [?Binier]. Checked: image, decode, transcription. The breaks differ but the handwriting is similar. Both surnames remain tentative in both copies.
- Page 4, slot 2 — read: [?Palmieri]. Checked: image, decode, transcription. The final downstroke resembles y, against i in the duplicate. Preserve Palmiery in the extraction.
- Page 2, slots 4–5 — read: V. [?E]. Checked: image, decode, transcription. Faint vertical strokes frame the cells and the cover uses V. E. The second letter is ambiguous. The writer and date of the pencil marks are unknown.

## Remaining gaps

- Letter shapes and joins listed above, including the two surnames and the page 2 address — blocker: illegible. Comparing both impressions leaves the flagged letters unresolved.
- The missing final letter in Sar[d] — blocker: no-key-material. The copy has no visible d at this position. The other witness supplies it.

## Escalation

- [x] siblings — Compared the two enclosures with covers 108–110 and the adjacent Ministry record.
- [x] clear-pages — 107 reads No. 4. No clear parallel for No. 3 was located in the inspected material.
- [n/a] known-keys — No period template tied to these sheets was located.
- [x] print — See [the search record](PRIOR_ART.md), including the unsearched text of the 2019 book.
- [x] key-rebuild — Compared the shifted divisions after the failed trial extension.
- [x] retry — Rechecked doubtful joins and the verso endings against the images and retained unresolved marks.

## Credit and AI disclosure

Craig Vander Galien directed the work. Daniel Bourdeau’s catalogue supplied the lead. The unidentified Ministry decipherer supplied the clear text of No. 4. Gemini transcribed the sheets, recovered the route and ran the initial controls. OpenAI Codex checked the scans, repeated the tests, reconstructed the ending and revised the readings and counts. All model reviews were internal.
