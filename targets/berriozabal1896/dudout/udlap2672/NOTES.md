# UDLAP folio 2672: Porfirio Díaz to General Lauro Villar, Matamoros, 27 July 1910

Status: read. 12 cipher words, 0 holes, counted with the clear minute of the same telegram, UDLAP [folio 2649](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=2649&period=1910-07) (rule of issue #4889).
The test fixed beforehand failed, and that result stands (see "The measurement").

**Count: 12 of 12 cipher words: 8 straight from the key (54 of 59 groups have a value), 4 completed with the minute.** The table as it was
measured gives 4 of 12. Folio 2672 itself has no gloss. The text was already in the archive in clear: this folder brings the cipher sheet, the table and the comparison.

[key](key.tsv) · [reading](../../texts/2672_reading.md) · [translation](../../texts/2672_translation.md) · [transcription](../../texts/2672_transcription.txt) · [word by word](words.tsv) ·
[glossed witness](witnesses.tsv) · [sources](sources.tsv) · [hashes](freeze.hash.txt)

> Recibi la carta de Ud. de este mes. Como **favor especial** agradeceré á Ud se sirva **suspender por ahora su pro[y]ectado [v]ia[g]e
> [h]asta que [y]o le** avise.

Bold = in cipher; [ ] = letter not given by the key; the minute has the word. Díaz asks Villar to put off a journey until further notice. Which journey is not said.

## The documents

Universidad de las Américas Puebla (UDLAP), Sala de Archivos y Colecciones Especiales, *Archivo Porfirio Díaz, Telegramas 1910*.
No image is copied here; the record pages are in [sources.tsv](sources.tsv).

- **2672**, 27 July 1910: 59 groups of one or two digits among words in clear, no gloss. The text published in the UDLAP record skips the cipher groups.
- **4448**, 16 November 1910, Díaz to Villar: 77 groups; 75 have a pencil letter of the time under them. It builds the table.
- **2649**, 27 July 1910: the clear minute, addressed in the UDLAP record to "Trevino y al Gral. Villar" ([its text](../../texts/2672_contemporary.txt)).
  [trevino1910](../../../trevino1910/NOTES.md) (Andrew Beling, PR #5221) had already identified it as the draft of folio 2671, the same telegram sent in another
  key to General Treviño. Folio 2671 reads there: *suspender por ahora su proyectado viage hasta que yo le avise*.

The glosses of 4448, with the clear words of the sheet, give: *Recibi su carta del nueve =* **go[.]ernador tamaulipas me dijo que** *Procuraria* **que de
candidatura** *a que Ud. se refiere y otra que* **el tenia se hiciera una seleccionand[.]** *Personal*. In the two places marked [.] no letter is
visible under the group. Of its 14 cipher words, 12 are written out in full by the glosses; *seleccionando* is completed by the key (45 = o),
*gobernador* is not.

## The clear minute (folio 2649)

We found the minute after the reading was written. An earlier version of these notes said that no clear copy was known; that was wrong. The words of our reading
are those of the minute, in the same order. The record prints *viaje* where the cipher has a *g* (19), and has no full stop after *mes*. The comparison was
not blind and is not a held-out test. Only the record text of 2649 was read here, not its image.

## The key

A letter owns a run of neighbouring numbers. **It is the key of [berriozabal1896](../../NOTES.md)**, read by Tarruck Wheeler with Claude (issue #3564):
the 25 numbers that the glosses of 4448 and his table have in common all have the same letter (`python control.py`). The extract of that
key in `targets/reyes1901/key_1896.tsv` also agrees (10 of 10); among the other tables compared, the best has 6 of 34. So a key in use in September 1896 between Berriozábal and
Reyes was still in use in 1910 between Díaz and Villar. We found this after the measurement.

| Basis in `key.tsv` | Numbers |
|---|---|
| gloss of 4448 | 33 |
| gloss of 4448, reread after the measurement | 22 = h |
| taken from berriozabal1896 after the measurement | 24 = f, 29 = p, 44 = o, 60 = v |
| not in `key.tsv`: glossed pairs of folios 4516 (PR #5666) and 3796 (PR #5667) | 19 = g |
| not in `key.tsv`: clear minute, folio 2649, each seen once | 16 = y, 17 = y, 23 = h |

**The number 19.** It stands in *go[19]ernador* on 4448, where b is expected and no pencil letter is visible, and in *via[19]e* on 2672. 18 = g in 4448, and in
[huerta1901](../../../huerta1901/key.tsv), another key laid out in runs, 18 and 20 share one letter. **19 = g** is now given by two other telegrams from
Díaz to Villar: *vigilancia* on folio 4516 (PR #5666) and *gestión* on folio 3796 (PR #5667), each time in the pencil letters and in the UDLAP text. So 2672 has the old spelling
*viage*, as folio 2671 does. That *gogernador* in 4448 is a slip of the cipher clerk, which would explain why nothing was written under it, stays a
hypothesis. No number has two different glosses in 4448.

**16, 17 and 23.** The minute has *proyectado*, *yo* and *hasta* at these places, which supports 16 = y, 17 = y and 23 = h. 22 = h is the neighbour of 23, and the minute
has *ahora* there too. Each of the three numbers is seen once.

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

- `##` (2672, line 5, place 10) - read: no value; checked: image; blotted, probably struck out, first digit 6; 60 or 61 (v) would fit
- 9? (2672, line 5, place 11) - read: i; checked: image, decode; retouched, 7 possible
- 22 (4448, line 6, place 7) - read: h; checked: image, decode; first copied as n
- 10? (4448, line 6, place 3) - read: i; checked: image, decode; second digit smudged, 18 possible
- 58? (4448, line 5, place 5) - read: t; checked: image, decode; at the dark edge, 55 or 56 possible

## Remaining gaps

No cipher word is open. What remains concerns the table:

- 16 = y, 17 = y, 23 = h - blocker: workable; supported by the clear minute (folio 2649) only, each number seen once; another Díaz-Villar telegram with glosses would confirm them. 19 = g is settled by folios 4516 (PR #5666) and 3796 (PR #5667)
- the blotted group of 2672 - blocker: illegible; the minute has *viaje* there, so the group stands for v or was struck out

## Escalation

- [x] siblings: other Díaz-Villar telegrams of the collection opened: folio 4448 (glossed, builds the table), 4516 (PR #5666) and 3796 (PR #5667); 19 = g comes from the last two
- [x] clear-pages: folio 2649 is the clear minute, cited in targets/trevino1910 (Andrew Beling, PR #5221); its record text was read, not its image
- [x] known-keys: the table compared with the key tables of this repository; berriozabal1896 agrees in 25 of 25 numbers in common
- [ ] print: Narváez (2019), Mexican newspapers and printed editions not checked; nor DECODE, HCPortal and Cryptiana
- [x] key-rebuild: table built from the glosses of 4448, four values added from berriozabal1896; 16, 17 and 23 rest on the minute
- [x] retry: the four words with an open number and the blotted group compared with the minute; no word is left unread

## Prior work

Looked up on 31 December 2026 (main at a89f48747d3): *Villar*, *udlap* and the folio numbers 4448 and 2672 in `catalogue.json`, `research/` and `targets/`, and in the
pull requests. No entry for these two telegrams under those numbers, and we missed the minute: [trevino1910](../../../trevino1910/NOTES.md) (Andrew Beling, PR #5221) cites folio 2649 as
the clear draft of folio 2671, whose published text is the same sentence. So the text of 2672 existed in clear in the archive and in the UDLAP record of 2649, and its
twin 2671 was already published here. The UDLAP record of 2672 gives the clear words only. Not checked: DECODE, HCPortal, Cryptiana,
Narváez (2019), Mexican newspapers and printed editions.

## Credit

- The clerk who wrote the letters under folio 4448 in 1910.
- UDLAP, Sala de Archivos y Colecciones Especiales: the digitised telegrams.
- Andrew Beling: folio 2649 identified as the clear draft of folio 2671, and the reading of 2671 (`targets/trevino1910`, PR #5221).
- Tarruck Wheeler: the key of berriozabal1896, four values of which are used here.
- Brice Dudout, with Claude agents (31 December 2026): transcription, table, measurement.
