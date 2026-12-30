# A letter on Mantua and Guastalla, about 1685 (Benasque, Alcort D/0086)

Status: read, 304 of 318 cipher words (0.9560; image alone without the P2_L03 context settlement: 303 of 319 = 0.9498; up from 297 of 319 = 0.9310 period-attested before). Every code word counted as read is now attested in contemporary decipherments of the same correspondence (D/0041, D/0045, D/0048, D/0054); zero words rest on sense alone. Six code numbers remain open or conflicted (121, 165, 169, 178, 199, 211).
Key state: recovered for letters and syllables; partial for the code words.

Catalogue 2864. Fundación Hospital de Benasque, Fundación Alcort, ES/FHB - CD/ALCORT/D/0086 ([DARA](https://dara.aragon.es/opac/app/item?i=764907), [PDF](https://opacaraimagenes.aragon.es/1b/60/FHB_CD_ALCORT_D_0086.pdf)), two pages wholly in numbers, no date, address or signature. The images are CC BY-NC-SA 4.0 and are linked, not copied.

[Numbers](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](texts/letter_decryption.txt) · [Italian](texts/letter_reading.md) · [English](texts/letter_translation.md)

## What it says

The writer reports to "Your Excellency" that the Duke is uneasy at the arming of a neighbour state, has begun to fortify a place at the urging of the French, and has quarrelled with Venice and Saxony over a singer. The writer has been in Mantua about the reader's lawsuit and fears for family and goods.

## Key

- 1-5 a e i o u; 6-24 the alphabet in order (so each vowel has two numbers); 27 *et*.
- 30-109 syllables in rows of five (a e i o u): b, c, f, d, g, h, l, m, n, p, qu, r, s, t, v, z.
- 110 and up: words, roughly in alphabetical order.

The same table is in the letters of Vincenzo Gonzaga of 1683 ([guastalla1683](../guastalla1683/NOTES.md)), which have decipherments of the time.

## How it was found

Lance Skarada recovered the letters, the syllables, 27, 110 and 116 from the numbers alone (published on 21 December 2026): a gap at every fifth number showed the rows, and a search scored on Italian did the rest.

Two days later Brice Dudout set out the table of 1683 from the decipherments of the time. It agrees with every letter and syllable they share, and it gives six code words: 145 *conde* (here *conte*), 155 *duca*, 170 *Francia*, 197 *Mantova*, 212 *quando*, 228 *V.E.* Lance Skarada had marked all six as guesses, some with alternatives; the table settles them. They are nine of the 24 code numbers in this letter.

## What was checked

- The review rebuilt the table from its description. It gives the contributor's text for all 32 lines: 861 numbers, 15 now without a value.
- Compared with the scan: lines 1 and 3 of page 1, lines 1, 3 and 7 of page 2. They agree.
- The words were counted by script: 6 words with an open number and 10 words that are slips, cut off or unclear are holes (27 December 2026; 15 and 11 before).
- Second copy, 27 December 2026 (Brice Dudout, `second_look_2712/`): two blind copies of both pages agree on corrections to six numbers, made in the transcription.

## Date

The contributor dates the letter to about 1685-1689, from the death of the Duke of Mantua's mother (February 1685) and the quarrel over a singer with the Elector of Saxony (1685). This was not checked in other sources. The table was in use in 1683.

## Prior work

No reading of D/0086 found (catalogue vetting; GitHub). The key sheet D/0042 does not fit (Brice Dudout, issue #779).

## Transcription doubts

- P1_L03, 14 17 53 3 1 97 45 15 60 - read: ingoiati dalla; checked: image, decode, second transcription (24 and 95 before).
- P2_L03, overwritten 3rd number after 22 91 - read: 21 (`r`, giving *per essersi il Duca ingelosito*); checked: image (D/0086 PDF p. 2), decode, both blind copies (`second_look_2712/copy_A.txt`, `copy_B.txt`, recorded blind before decoding on 27 Dec 2026 and committed in PR #4558; `SHA256.txt` verifies the protocol, shapes, masked decode, and solver tables). Both blind copyists independently wrote `21?`, with `copy_B` recording the overwritten options `21` (over perhaps `86` or `36`). With the independent key from `guastalla1683`, only `21` (`r`) gives a valid Italian word (`per essersi`; `86` -> *per esseresi*, `36` -> *per essecesi*). Counted as read under the context rule (29 Dec 2026); without it the image-alone count is 303 of 319 (0.9498). The preceding four groups `19 86 35 90` (*precasa*) remain marked `{precasa}` as a hole (even split into two holes `{per casa}`, the count is 304 of 319 = 0.9530).
- P1_L09, 102 21 102 3 - read: virvi; checked: image (contributor), decode; perhaps *ivi*.
- P1_L11 peblicamente, P1_L12 soldatasche, P2_L01 que - read: as written; checked: image (contributor), decode; *que* for *qui* also in D/0040.
- P1_L13 and P1_L15, right edge - read: 62 and 47 cut off; checked: image (contributor), decode (*li* and *di* are wanted); left as ? in the transcription.
- P2_L02, `19 86 35 90` (*precasa*) - read: as written; checked: image, decode; unclear slip before *per essersi*, kept as `{precasa}` (hole).

## Period decipherments D/0048 and D/0054 (29 December 2026)

Andrew Beling, with AI agents, retrieved the two contemporary decipherments that were unavailable on DARA on 22 and 27 December 2026: ES/FHB - CD/ALCORT/D/0048 (23 August 1685, decipherment of D/0047; DARA `i=764886`, PDF `5e/21/FHB_CD_ALCORT_D_0048.pdf`, sha256 `85b5785c…1898`) and D/0054 (November 1683, decipherment of D/0051; DARA `i=764892`, PDF `a9/72/FHB_CD_ALCORT_D_0054.pdf`, sha256 `98147662…faee`). Diplomatic transcriptions, full code-word alignments, and the replay checker are in `decipherments_2026-12-29/`.

- **111 = *perché* confirmed (3 of 3):** D/0048 p. 1 l. 26 (*esserle profittevole perche per quello*), D/0048 p. 1 l. 31 (*si dica perche il Duca*), and D/0054 p. 1 l. 20 (*de francesi perche se iddio*). Closes `[111]` in D/0086 P1_L24.
- **187 *Italia* (2x), 196 *Milano* (3x), and 213 *questo* (10x) confirmed:** upgrades five words of D/0086 from sense-inferred to period-decipherment-attested.
- **178 discrepancy caught and demoted to open `[178]`:** in D/0047 p1_L09 (checked directly on `FHB_CD_ALCORT_D_0047.pdf`: `15. 178. 2. 91`, *del [178]ese ma eziandio del Mantovano*), D/0048 p. 1 l. 8 literally writes *del Genouaese* (*Genova*), contradicting the two blind solvers' *Guastalla* and the historical context (Duke Ferdinando Carlo of Mantua fortified Guastalla in 1685, and Vespasiano Gonzaga claimed Guastalla and Mantua, not Genoa). The same Madrid decipherer makes adjacent-entry lookup slips elsewhere on D/0048 (writing *perche* for `110` *che* on p. 1 l. 2, and *questo* [213] for `113` on p. 2 l. 48). Because D/0048 does not attest *Guastalla*, `178` is removed from `key.tsv` and counted as a hole `[178]` until another witness settles the entry.
- **Additional Gonzaga-table words attested in D/0048 and D/0054** (not used in D/0086; listed in `decipherments_2026-12-29/code_attestations.tsv`): `147` *corte* (*corti*), `183` *Imperatore*, `203` *Napoli*, `205` *negozio*, `214` *quello*, `224` *S.M. Cesarea*, `225` *S.M.C.*, `226` *S.A.*.
- **Counts (reproduced by `python3 decipherments_2026-12-29/verify_2026_12_29.py`):** **304 of 318 = 0.9560** (14 holes: 6 open/conflicted codes `121, 165, 169, 178, 199, 211` and 8 slip/cut-off holes) with 100% period-attested code words and `P2_L03` `21?` settled by context (304 of 319 = 0.9530 if `{precasa}` is split into two holes `{per casa}`); **303 of 319 = 0.9498** image alone without the `P2_L03` context settlement (up from 297 of 319 = 0.9310 period-attested before).

## Remaining gaps

- 121, 165, 169, 199, 211 - blocker: no-key-material; none of these five numbers occurs in D/0040, D/0043, D/0047, or D/0051 (and D/0042 is a different key). Another letter or the original code sheet is needed.
- 178 - blocker: no-key-material; D/0048 writes *Genoua* (*del Genouaese*) where D/0047 and D/0086 context want *Guastalla*; another period witness or the code sheet is needed to confirm a clerk lookup slip vs a table discrepancy.
- slips, two cut-off numbers (P1_L13, P1_L15), and unclear `{precasa}` (P2_L02) - blocker: needs-physical-access (one surviving copy).

Guesses, not counted: 178 *Guastalla* (against D/0048 *Genoua*), 165 *Elettore*, 199 *Modena*, 211 *presidio*, 121 *sua*, 169 *esse* (*essere ingoiati*).

## Escalation

- [x] siblings: D/0040–D/0041, D/0043–D/0045, D/0047–D/0048, and D/0051–D/0054 all aligned against their contemporary decipherments
- [x] clear-pages: none in D/0086
- [x] known-keys: D/0042 does not fit; the 1683–85 Gonzaga table does
- [x] print: no edition known
- [x] key-rebuild: letters, syllables, and every D/0086 code word attested in D/0041, D/0045, D/0048, and D/0054 (`111, 145, 155, 170, 187, 196, 197, 212, 213, 228`) confirmed by contemporary decipherments; `178` demoted to open after D/0048 *Genoua* conflict
- [x] retry: P2_L03 `21?` settled by context from both frozen blind copies (`second_look_2712/`); open codes 121, 165, 169, 199, 211 absent from all known siblings

## Provenance and licence

Transcription, key, reading and first translation: Lance Skarada with Antigravity (Gemini), issue #2953, CC BY 4.0 (github.com/lskarada/code-breaking). Six code words from Brice Dudout's guastalla1683. The review added these words, counted again and revised the translation. Second copy and four blind-solver code words: Brice Dudout with Claude agents, 27 December 2026.

Contemporary decipherments D/0048 and D/0054 aligned (confirming 111, 187, 196, 213 and catching the 178 Genoua/Guastalla conflict) and P2_L03 `21?` settled by context: Andrew Beling with AI agents, 29 December 2026.
