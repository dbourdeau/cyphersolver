# A letter on Mantua and Guastalla, about 1685 (Benasque, Alcort D/0086)

Status: read in part, open avenues. 303 of 319 words (0.9498, just under 95%); 6 numbers for words have no value yet.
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
- P2_L03, an overwritten number after 22 91 - read: left out; checked: image, second transcription; 21 in both new copies, with a doubt mark. It would give *per essersi il duca ingelosito*. Open.
- P1_L09, 102 21 102 3 - read: virvi; checked: image (contributor), decode; perhaps *ivi*.
- P1_L11 peblicamente, P1_L12 soldatasche, P2_L01 que - read: as written; checked: image (contributor), decode; *que* for *qui* also in D/0040.
- P1_L13 and P1_L15, right edge - read: 62 and 47 cut off; checked: image (contributor), decode (*li* and *di* are wanted); left as ? in the transcription.
- P2_L02-03, precasaperesse with a blot - read: as written; checked: image, decode; *per caso sapesse* is likely.

## Remaining gaps

- 111, 121, 165, 169, 199, 211 - blocker: workable (see Open avenues)
- slips, cut-off numbers and the unclear places above - blocker: illegible (one copy)

Guesses, not counted: 111 *perché* (also in D/0047 and D/0051), 165 *Elettore*, 199 *Modena*, 211 *presidio*, 121 *sua*; 169 *esse* (*essere ingoiati*).

178 *Guastalla*, 187 *Italia*, 196 *Milano* and 213 *questo* are now counted. They come from the sense of D/0047 and D/0051, given alike by two solvers who did not see this letter (`second_look_2712/`). Without them the count is 297 of 319 (93.1%).

## Open avenues

D/0047 and D/0051 are copied and decoded in `second_look_2712/`, but not yet compared with their decipherments of the time, D/0048 and D/0054. That would confirm or correct the four words above and settle 111. The other five open numbers do not occur in them.

## Escalation

- [x] siblings: D/0040 and D/0043, with their decipherments, have the same table and give six words
- [x] clear-pages: none in the piece
- [x] known-keys: D/0042 does not fit; the table of 1683 does
- [x] print: no edition known
- [ ] key-rebuild: letters and syllables complete; four words taken from the sense of D/0047 and D/0051; their decipherments are still to be compared
- [x] retry: the open words tried in their places in the alphabet

## Provenance and licence

Transcription, key, reading and first translation: Lance Skarada with Antigravity (Gemini), issue #2953, CC BY 4.0 (github.com/lskarada/code-breaking). Six code words from Brice Dudout's guastalla1683. The review added these words, counted again and revised the translation. Second copy and four more code words: Brice Dudout with Claude agents, 27 December 2026.
