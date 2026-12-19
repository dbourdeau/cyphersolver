# Radiogram 48, closing groups: "I continue reporting in cipher number 49"

**Rafael Urdaneta to Relaciones, Santiago, late June 1947.** Catalogue 5020. Decoded, not read.

Status: no write-up (decoded, not read: six words, three read from the dealba1948 tables and three restored, too short for a page).

The seven groups at the foot of PDF p. 188 (f. 123) are `FOKUZ RALIS BECOX FABOR LAMOT GAMEL TABEN`. They follow the clear sentence ending ARMAMENTOS and read *[Continúo] [informando] en cifrado número [49]*, then the end marker TABEN. The message points to radiogram no. 49 (30 June 1947, pp. 190–198), which sends the United Press questionnaire material in code. The cipher run carries no news of its own.

## How the reading was made

The code is alphabetical within sections. Every value comes from the code tables of [dealba1948](../dealba1948/worksheets.tsv) (Craig Vander Galien with Codex, #2076) and the worksheets of no. 49 (pp. 196–198), applied by script (see [the method](#method)).

| Group | Reading | Grade | Basis |
|---|---|---|---|
| BECOX | EN | read | Direct value, pp. 198 and 217. |
| FABOR | CIFRADO | read | Worksheet value (pp. 485/489). Bounds FABOK *ciertos* and FACIK 52. |
| LAMOT | NUMERO | read | Worksheet value (pp. 216, 485/489). |
| FOKUZ | CONTINUO | restored | Between FOKUB *continua* and FOLAK *contra*. A pencilled note on the page begins "continuo". |
| RALIS | INFORMANDO | restored | Between RALIN *infórmame* and RALOM *informar*. The pencilled note reads "informando". |
| GAMEL | 49 | restored | After GAMEK = 48 (p. 196) and before GAMIK *cuarto*. The pencilled note reads "Nº 49". |
| TABEN | [end marker] | read | Not a dictionary word. See below. |

**TABEN.** The group ends the cipher text on 36 pages of the volume (count from a local OCR pass, not a transcription), always just before the signature. The clear draft on p. 306 (radiogram 83, 13 September 1947) types "ATENTAMENTE TABEN" with TABEN underlined. The worksheet on p. 573 (no. 149) gives ATENTAMENTE = JORAG, then TABEN alone. It has no value to look up, like MOKER in dealba1948, which appears on 23 pages of the same volume, including pp. 186 and 199. Whether the two markers differ in role is not established.

**Pencilled note.** Under the last line a clerk wrote, in my reading of the scan, "continuo informando en cifrado Nº 49". It agrees with the three restorations. It was read after the code bounds had been seen, so it is a check on the reading, not a blind test.

## Method

[apply.py](apply.py) sorted the dealba1948 and no. 49 pairs (with the pairs read from no. 49 in [pairs_49.tsv](pairs_49.tsv)) and printed the two neighbours of each group. Nothing was held out: with seven groups and a table that already existed, no measurement against witnesses was possible. This is a reading, not a validated key.

## Transcription doubts

- 6 (GAMEL), last letter - read: GAMEL. Checked: image (900 dpi crop). The show-through of the reverse "firma del remitente" overprints the end of the group. L is read; GAMEK, the value 48, is not excluded by the ink alone. The pencilled "Nº 49" and the sort order favour GAMEL.
- 7 (TABEN), third letter - read: TABEN. Checked: image (900 dpi crop), 35 other occurrences by OCR. B is preferred to R. TAREN would sort after 24 and before *verdadero*. No alternative gives a word.
- none for the other five groups: sharp type.

## Remaining gaps

- Exact numeral at GAMEL - blocker: open-codes. No worksheet gives 49. The reading rests on the order after GAMEK and on the pencilled note.
- TABEN versus MOKER - blocker: open-codes. The role of each end marker is not shown.

## Escalation

- [x] siblings - Compared radiogram no. 49 and its worksheets, and the dealba1948 tables.
- [x] clear-pages - Read the pencilled note and the clear drafts that carry TABEN (p. 306).
- [x] known-keys - Applied the same-file values. No separate codebook surfaced.
- [x] print - See [the search record](PRIOR_ART.md).
- [x] key-rebuild - Not needed beyond the sorted lookup.
