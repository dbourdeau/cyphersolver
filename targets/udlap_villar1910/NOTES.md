# udlap_villar1910: Porfirio Díaz to General Lauro Villar, Matamoros, 27 July 1910

Status: decoded, not read. The test fixed beforehand failed; the words below come from a table completed after it.

**Count: 8 of 12 cipher words straight from the key (54 of 59 groups have a value).** The table as it was measured gives 4 of 12.
Four words have a letter that only the sense suggests. The period decipherment rule of PR #4889 changes nothing here: folio 2672 has no gloss
and no clear copy is known to us.

[key](key.tsv) · [reading](texts/2672_reading.md) · [transcription](texts/2672_transcription.txt) · [word by word](words.tsv) ·
[glossed witness](witnesses.tsv) · [sources](sources.tsv) · [hashes](freeze.hash.txt)

> Recibi la carta de Ud. de este mes. Como **favor especial** agradeceré á Ud se sirva **suspender por ahora su pro[y]ectado [v]ia[g]e
> [h]asta que [y]o le** avise.

Bold = in cipher; [ ] = letter not given by the key. Díaz asks Villar to put off a journey until further notice. Which journey is not said.

## The documents

Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales, *Archivo Porfirio Díaz, Telegramas 1910*.
No image is copied here; the record pages are in [sources.tsv](sources.tsv).

- **2672**, 27 July 1910: 59 groups of one or two digits among words in clear, no gloss. The text published in the UDLAP record skips the cipher groups.
- **4448**, 16 November 1910, Díaz to Villar: 77 groups; 75 have a pencil letter of the time under them. It builds the table.

The glosses of 4448, with the clear words of the sheet, give: *Recibi su carta del nueve =* **go[.]ernador tamaulipas me dijo que** *Procuraria* **que de
candidatura** *a que Ud. se refiere y otra que* **el tenia se hiciera una seleccionand[.]** *Personal*. In the two places marked [.] no letter is
visible under the group. Of its 14 cipher words, 12 are written out in full by the glosses; *seleccionando* is completed by the key (45 = o),
*gobernador* is not.

## The key

A letter owns a run of neighbouring numbers. **It is the key of [berriozabal1896](../berriozabal1896/NOTES.md)**, read by Tarruck Wheeler with Claude (issue #3564):
the 25 numbers that the glosses of 4448 and his table have in common all have the same letter (`python control.py`). The extract of that
key in `reyes1901/key_1896.tsv` also agrees (10 of 10); among the other tables compared, the best has 6 of 34. So a key in use in September 1896 between Berriozábal and
Reyes was still in use in 1910 between Díaz and Villar. We found this after the measurement.

| Basis in `key.tsv` | Numbers |
|---|---|
| gloss of 4448 | 33 |
| gloss of 4448, reread after the measurement | 22 = h |
| taken from berriozabal1896 after the measurement | 24 = f, 29 = p, 44 = o, 60 = v |
| kept out of the key, suggested by the sense only | 16 = y, 17 = y, 19 = g or j, 23 = h |

**The number 19.** It stands in *go[19]ernador* on 4448, where b is expected and no pencil letter is visible, and in *via[19]e* on 2672. 18 = g in 4448, and in
[huerta1901](../huerta1901/key.tsv), another key laid out in runs, 18 and 20 share one letter. So 19 = g is likely: the telegram would have
the old spelling *viage*, and *gogernador* in 4448 would be a slip of the cipher clerk, which would explain why nothing was written under it. This is a
hypothesis. No number has two different glosses in 4448.

## The measurement: failed

Criterion hashed before the transcription: on the last two lines of 2672 (26 groups), with a table made of the glosses of 4448 only, the share S of groups
that fall in a chain of Spanish words with at least one word of five letters or more must be at least 0.85 **and** at least 0.30 above the best of 200
tables with shuffled letters. A group without a value counts as wrong. S measures agreement with the language: there is no clear text to compare with.

| | S | Best of 200 | Required | |
|---|---|---|---|---|
| last two lines (decisive) | 0.0000 (0 of 26) | 0.1923 | 0.85, and 0.30 above | **not reached** |
| whole sheet (secondary) | 0.1356 (8 of 59) | 0.2203 | - | below the best shuffled table |

One measurement was made, and the verdict stands. The cause, seen afterwards: ten of the 59 groups have no gloss in 4448, five of them in the last two lines, and they fall
inside *proyectado*, *viage*, *hasta* and *yo*, so that no word of five letters is left whole there. With 22 = h and the values of 1896 the
whole sheet goes to 0.4576 (best shuffled 0.1864) and the last two lines stay at 0. That figure is a diagnosis, not a second test.

What supports the table is therefore not this test but the 25 equal letters out of 25 with a key rebuilt from another telegram, by another person.

## How it was made

1. Two AI agents copied both sheets without seeing each other's work: 59 of 59 groups, 77 of 77 groups and all pencil letters identical. One had glimpsed scraps of the site's summary beside 4448.
2. One place was settled on the image before decoding: line 5 of 2672, a blotted group (kept and counted, `##`) and a retouched 9.
3. Measurement, then comparison with the key tables of the repository.
4. The letter under 22 was reread by a third agent that saw five unlabelled crops: h, medium to low confidence, unlike the others. Both copyists had written n; the words *hiciera* and *ahora* ask for h.
5. Another agent of ours had tried the sheet earlier with values drawn from 4448 and from the sense. Its result was opened after the measurement: same sentence, with *viaje*.

All readings are by Claude models. No person has checked them against the images.

## Transcription doubts

- ## (2672, line 5, place 10) - read: no value; checked: image; blotted, probably struck out, first digit 6; 60 or 61 (v) would fit
- 9? (2672, line 5, place 11) - read: i; checked: image, decode; retouched, 7 possible
- 22 (4448, line 6, place 7) - read: h; checked: image, decode; first copied as n
- 10? (4448, line 6, place 3) - read: i; checked: image, decode; second digit smudged, 18 possible
- 58? (4448, line 5, place 5) - read: t; checked: image, decode; at the dark edge, 55 or 56 possible

## Remaining gaps

- 16, 17, 19, 23 without a value - blocker: workable; other telegrams between Díaz and Villar in the same collection were not opened and may have glosses
- the blotted group of 2672 - blocker: illegible

## Prior work

Looked up on 31 December 2026 (main at a89f48747d3): *Villar*, *udlap* and the folio numbers 4448 and 2672 in `catalogue.json`, `research/` and `targets/`, and in the
pull requests. No entry for these two telegrams. The UDLAP record of 2672 gives the clear words only. Not checked: DECODE, HCPortal, Cryptiana,
Narváez (2019), Mexican newspapers and printed editions.

## Credit

- The clerk who wrote the letters under folio 4448 in 1910.
- UDLAP, Sala de Archivos y Colecciones Especiales: the digitised telegrams.
- Tarruck Wheeler: the key of berriozabal1896, four values of which are used here.
- Brice Dudout, with Claude agents (31 December 2026): transcription, table, measurement.
