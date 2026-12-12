# Deutschlandsberg postcard, 29 July 1901: rules fixed before any decoding

Written 11 Dec 2026, before the transcription is frozen and before any value is assigned to a sign.

## Target

Picture postcard "Gruß aus Deutsch-Landsberg" (Kunstverlag H. Kölz, Wien-Graz, Nr. 1440), posted at Deutsch-Landsberg on 29 July 1901, delivered in Vienna on 30 July 1901, addressed to Herrn Henry B..., Künstler, Wien II, Ausstellungsstraße 142, signed in clear "sendet Ihnen Amalia Lang" (to be checked). Four lines of a sign script in the right margin of the picture side.

Scans: Wikimedia Commons, "Deutschlandsberg um 1895 Geheimschrift Bildseite.jpg" (6556 x 4150) and "... Anschriftseite.jpg" (6564 x 4172), uploaded by Josef Moser, CC0. The address side has no cipher.

Cyphersolver catalogue 5506 and 7264 (the same card entered twice). No target, pull request, issue or branch on it there on 11 Dec 2026 (whole-repository grep for Deutschlandsberg and Deutsch-Landsberg: catalogue and sweep files only).

## Transcription

1. Two readers work blind from `pack/` (five overlapping pieces of the margin at twice size, and `pack/BRIEF.md`). They are not told a language or any guess about the content. They describe each sign by its strokes and dots.
2. Where A and B give the same first reading, that is the text. Where they differ, a third blind reader C decides (C was started on all four lines before A or B had reported, to save time, and is consulted only where A and B differ); the reading two of three give is the text and the other is kept as an alternative. If all three differ, A's first reading is the text and the others are alternatives. A second reading any reader offers in braces is kept as an alternative.
3. Word gaps: a gap two readers give is a gap.
4. The text is frozen and its SHA-256 recorded here before decoding. Nothing in the frozen file changes afterwards.

## Solving

- Held-out part: line R4. The key is worked out from R1 to R3 only. R4 is then decoded with that key.
- A sign of R4 that never occurs in R1 to R3 has no value from the text. If the key from R1 to R3 follows a regular layout (letters in alphabet order over the cells of a grid, as in the pigpen family), the layout may supply the value, and the count is given both with and without such signs.
- Held-out test passes if every word of R4 but one reads as a German word in a continuous sense with the key from R1 to R3.
- Controls: `permutation_z_key` (the key's values shuffled among the signs) on the whole text, and a matched control for whatever search is used.

## Counting (Cyphersolver's rule, CONVENTIONS.md section 7)

- Unit: the cipher word. Every word on the card's margin is a cipher word.
- A word reads if its signs, as frozen, decode to a word of the sentence. An alternative reading (one a blind reader gave) may be taken and is listed in `edits.tsv` as `alt`.
- A one-sign slip of the writer inside a word whose other signs read counts as read and is listed as `slip`; the count is also given with no slip counted. A whole word that is one sign, or a word that needs a sign supplied or dropped, is a hole. A word resting on a sign no reader could classify is a hole.
- Bar: 95% of words. Under it the result is partial.

## Label

"Deciphered" only if the bar is met and a search for the plaintext in print and on the web finds no earlier reading. If an earlier reading turns up, "Verified".

## Added 11 Dec 2026, before the text was frozen

Reader B's file was the first to arrive, and I read it: its first, last-but-one and third-line words repeat a six-sign pattern. I assigned no values in any file and changed nothing in any reading. The rules below were written after that look and before A, C, D or E had reported.

- **Dots, a second pass.** The first brief records only how many dots a sign has. Two further blind readers (D and E) work from numbered cut-outs of every sign (`crops/`, made by `work/segment.py`, `segment2.py` and `crops.py` from ink blobs, not from any reading) and record shape, number of dots and where each dot sits. The frozen text keeps the dot position as an annotation, so that a script in which position matters can still be read. Merging positions is a separate, stated step.
- **Shape and dot count** are settled by all readers who gave a reading for that sign (A, B, C in running text; D, E by cut-out): the reading most of them give is the text, every other reading is an alternative. A tie goes to the running-text readers.
- **If A, B and C disagree on how many signs a word has,** the cut-outs decide the number of signs (one cut-out, one sign, except where D and E both say a cut-out holds two, or none).
- **A dot the decoding wants and the readers did not give** (or the reverse) is not called a slip of the writer unless every reader agrees on what is drawn there and the image is plain. Where the readers were divided, the reading is an alternative (`alt`) if one of them gave it and a hole if none did. These are listed apart and the count is given with and without them.
- **Umlauts and ß.** A German writer may spell ä, ö, ü, ß as one sign each, as ae/oe/ue/ss, or as bare a/o/u/s. All three count as the word.
- **Direction.** The text is read left to right with the card turned a quarter-turn clockwise. If that does not read, right to left is tried before anything is concluded.

## Frozen, 11 Dec 2026, 09:56 CST

`work/consolidate.py` applied the rules above to the five readers' files: 159 signs in 30 words (R1 7, R2 11, R3 7, R4 5), 119 signs unanimous, 40 with at least one alternative. SHA-256 of every reader's file and of the frozen text is in `FROZEN.sha256`:

- `transcription.tsv` 42406089651cfbfd8f2e3c11af900437148d351f0d23269fb576fd8a2858c391
- `transcription.txt` a4fb76a9a0dec59ad62e6ad1589cf7e67b23f64b90bb50ace29c647ba2e2a91f

No value had been written for any sign when this was recorded.
