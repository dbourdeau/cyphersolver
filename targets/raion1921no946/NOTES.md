# Kopp’s Berlin dispatch 946

**Status — decoded, not read.** The [search rerun](search/REPLAY.md) now accompanies the fixed replay described in the archived test record. Warsaw catalogue item **6711** is an enciphered radio message from Viktor Kopp in Berlin to Georgy Chicherin in Moscow, dated **7 January 1921**. The clear copy instruction names Lezhava. The Nauen relay heading reads 9 January, 09:45. This is the upper dispatch on handwritten folio 846, CAW–WBH I.301.8.660 part 7. The following message is no. 947, and catalogue 6609 is a different no. 946. [Archive facsimile, PDF p. 6](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=6) · [Catalogue 6711](https://cyphersolver.com/solve/6711.html)

The selected twelve-column trial gives eight exact lexical matches. The longer reconstruction may report a vehicle offer and ask for a telegraphed decision. The maker, quantity and vehicle specification, full price, delivery terms and price basis remain provisional or unresolved. The price modifier `KRTDCATQ` is two edits from `TRIDCATQ` and three from `DVADCATQ`. With `SHESTQ` and the repaired thousands/francs ending, those are conditional readings of **36,000** or **26,000 francs**. [Reading](READING.md) · [Alternatives](verification/fit-alternatives.tsv)

| Measure | Count or finding |
| --- | --- |
| Source transcription | Five typed rows, 49 groups, 245 positions, one damaged cell |
| Working stream | 243 positions with two question marks. One represents source damage and one is an inserted placeholder. |
| Service figures | The heading spells the figures *dva tschetyre tri*, 243, which matches the length of the working stream. The maintainer review of #2117 (an AI agent) read this on the scan (PDF p. 6). |
| Exact words | `LEJAVE` (Лежаве), `FIRMY`, `V`, `SHESTQ`, `CENA`, `VYSOKA`, `I`, `RESHENIE` |
| Source alignment | Under the trial word boundaries, the eight matches occupy 37 of 245 source cells. The one-letter `V` and `I` depend particularly on these boundaries. The other six matches occupy 35 cells. The wire’s word count and reading share remain unknown. |
| Outside the lexical numerator | `SO` depends on the next word boundary. `STOP` is an exact framing marker. `STP` is repaired. The five X-only spans have unassigned functions. |

The fit’s partition contains 19 inferred and two conjectural word spans, one conditional lexical match and a 14-position span of unknown word count. It is unsuitable for a whole-message word denominator. [Exact spans and status](segments.tsv) · [Projected positions](projection-ledger.tsv)

## Source cells and trial

The independent ink reading agrees with the earlier body transcription at every position, including the question mark in `?OLRE`. The chosen preparation inserts a `?` after cell 64 in `ANBO`, omits source cell 130, the final T in `CONTKT`, and leaves cells 244 and 245, the final TT in `EEITT`, unplaced. The source retains every typed cell. In the projection, unresolved slot 53 is the inserted one and slot 188 comes from source damage at 16. The edit coordinates use one-based source cells. The permutation in `key.json` uses zero-based wire blocks for successive plaintext columns. [Source body](source-body.txt) · [Four provisional edits](source-to-model-edits.tsv) · [Ledger for all 245 source cells](source-ledger.tsv) · [Literal fit](cipher-projection.txt) · [Key convention](key.json)

The literal and simple deletion approaches yielded no comparable connected reading. The normalized 245-cell pass scored 0.400803 against −0.242 on a shuffled sample. It left the ending `STOPXXXET`. After comparing the earlier output, the project selected the 243-cell working stream and exchanged columns. It scored 0.78912, with zero of 99 same-width matched refits at or above it. Their maximum was −0.111772. The selection was retrospective and the controls condition on the chosen stream and width. The fixed replay covers all positions and checks the archived scores. The solver and language model are furnished separately as shared recovery equipment. [Failed attempts and controls](verification/TESTS.md) · [Frozen scores](verification/scores.tsv)

## Prior work and credit

Daniel Bourdeau and the Cyphersolver survey identified the archival record. Andrew Beling (ajbeling), with AI agents, contributed the partial ciphertext-only fit, transcription ledger and reading. The project’s independent OpenAI Sol high image reader froze all 245 positions before looking at the existing transcription and checked the service line separately. Independent readers segmented the 245- and 243-cell fitted projections. The historical comparison searched published diplomatic documents and related offers in three languages. The inspected sources supplied no earlier plaintext of this dispatch or matching offer. Point readings and uncertain model edits remain visible. The published Kopp SALAMBO and RAION comparators cover other dispatches. [Primary provenance and prior work](verification/SOURCES.md) · [Article](ARTICLE.md)

## Transcription doubts

- Source cell 16, r1g4p1 - read: `?` - checked: image, decode, transcription. A tall h-like outline crosses a low stroke. Neither impression can be assigned securely.
- Row 2 group 5 - read: four typed letters `ANBO` - checked: image, decode, transcription. The trial appends an unplaced question mark. The image supplies four cells.
- Source cell 130, r3g7p6 - read: final `T` in `CONTKT` - checked: image, decode, transcription. The six type positions are visible. The final one is unplaced in the trial.
- Source cells 244 and 245 - read: `TT` at the end of `EEITT` - checked: image, decode, transcription. Both are present in the source ledger and unplaced in the trial.
- The light letters in `HHOCE`, `YVSEC`, `KOTNS` and `XMMDQ` - read: as in the cold body with alternatives recorded - checked: image, decode, transcription. Positions and shape evidence are in the source-doubt table.
- Service count, check figures and Berlin docket - read: the visible spellings and pale alternatives in `source-service.txt` - checked: image, decode, transcription. These marks remain outside the cipher-body count.

## Remaining gaps

- Typed irregularities and unplaced letters - blocker: workable. Source damage, the inserted slot and three unplaced T letters leave the historical preparation unresolved.
- Offer, maker, amount and delivery or price basis - blocker: workable. The proposed quantities and phrases use repairs and a fourteen-slot passage remains open.
- Framing, degree adverb and reply wording - blocker: workable. The trial leaves most of the message outside the eight exact words. The request is partly repaired.
- Independent body plaintext or same-serial reply - blocker: needs-physical-access. The Soviet procurement records and British decrypt files that could provide a parallel were outside the inspected material.

## Escalation

- [ ] siblings. Compared related published Kopp dispatches and the next heading. A same-serial reply and the full related archive runs remain unexamined.
- [ ] clear-pages. The clear service data were checked. No separate body reading is known, and the corresponding archive files remain unexamined.
- [x] known-keys. The local source search identified related systems and no specific published key for this wire. The cipher-derived comparison tested literal and edited forms.
- [x] print. Checked the cited collection, printed correspondence and historical comparators for the dispatch and incoming offers.
- [x] key-rebuild. Refitted the edited stream and tested alternative image preparations, matched shuffles and competing spellings.
- [ ] retry. The unsegmented run, the original method behind the stream errors and the rest of the edited text remain open.
