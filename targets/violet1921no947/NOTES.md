# VIOLET no. 947, Berlin to Moscow, 7 January 1921

Status: in progress (read in part, 60% of words exact; below the 80% open-avenues tier, so not written up yet).

The report attributes a postponement of the Entente decision to the
Polish government and discusses the Paris agenda, the Riga negotiations
and the Soviet victory over Wrangel. The dispatch header gives serial
947 and the Berlin relay 76 W200. Kopp signs the station copy and the
decoded body opens “From Lapinsky.” The internal “number [forty?]-two”
is separate from the service serial. [Article](WRITEUP.md)
· [Russian](6712/reading-ru.md) · [English](6712/translation-en.md)

The message goes on in radiogram 948, `kopp1921no948` (catalogue 12136, Jacob Houtrouw, issue #3768).

## Cipher witnesses

The Central Military Archive of the Military Historical Bureau in
Warsaw holds both cipher copies in Division II records I.301.8.660, part 7.
The lower dispatch on PDF p. 6, f. 846, is a typescript with 174 written
groups and 864 letters. The Toruń station copy is on PDF pp. 16–18,
ff. 856–858. The station transcription was frozen before comparison
with the typescript. Its page files retain line breaks, uncertain
letters and crossed-out writing. The typescript is presented in
group order with editorial line breaks. Both have the dispatch number
and relay heading. The station copy supplies further written groups
and a differing closing-check reading. The relationship between the
two copies remains open. [All four source leaves](sources.tsv)
· [Cold witness alignment](evidence/alignment-cold.tsv)
· [Locations of the disputed groups](evidence/loci.tsv)

The winning trial, B, inserts a fully masked five-slot group near
p. 16 line 10 and uses one of the two adjacent `EEGUI`-like groups at
p. 17 lines 10–11. Trial A skips the p. 16 slot and retains both
p. 17 groups. The 902-position variant skips both, and the 912-position
variant retains both. Each has its own map. The literal transcriptions
and experimental filled alternatives remain available. Neither the
typed `47907` nor the station’s `4[2/7]907` (2 favored) independently settles
the transmitted length. [B's map](evidence/map-907-b.tsv)
· [A's map](evidence/map-907-a.tsv)
· [902-position map](evidence/map-902-neither.tsv)
· [912-position map](evidence/map-912-both.tsv)

## Fit and verification

The fit uses a single ragged transposition across 28 columns, with
32 complete rows and eleven cells on the last row. The array in
`key.json` associates each plaintext column with its zero-based
wire block. Applying the order gives the unedited projected letters
and masks. The inverse reproduces every cell of trial B. Nineteen
equal-budget shuffled refits retain the mask positions and letter
frequencies. At the selected width and witness construction, the observed
fit scored 1.17249 and the highest shuffled fit scored −0.190642.
Selection used the whole dispatch and earlier trials. The shuffles
are a diagnostic comparison at one chosen geometry and give no
selection-adjusted significance or holdout. [Key](key.json)
· [Recorded fit and position map](evidence/fit-record.json)
· [Equal-budget scores](evidence/search/scores.tsv)

| Input and pass | Recorded outcome |
| --- | --- |
| Continuous 864-letter typescript | Best width 27 at 0.2137, only 0.0113 above the stronger shuffled comparator on that search’s scoring scale. It missed the planned margin and gave no connected clauses. |
| Initial padded 907-position typescript | Trial maximum −0.170828 at width 32. A shuffled fit reaches −0.159941. |
| 907 A, 902 and 912 at the shorter budget | Best real scores −0.0536331, 0.253365 and −0.133598, respectively. None supplied a comparably sustained reading. |
| 907 B, shorter width-28 run | 0.431242. It motivated the longer run. |
| Width-28, longer B run | 1.17249 with 19 equal-budget shuffles below it. |

The selected-width retests of A and 902 also fell short. The alternative
streams, jobs and filtered logs are in [search evidence](evidence/search/).
Early comparisons and the final control use their stated budgets.
[First-pass result](evidence/search/6712.result.txt)
· [Initial scores](evidence/search/initial-scores.tsv)
· [Four-reconstruction screen](evidence/search/second-scores.tsv)
· [Intermediate width-28 tests](evidence/search/phase2-scores.tsv)
· [Final raw fits](evidence/search/final-scores.tsv)

## How much reads

The 110 proposed lexical spans include repetitions. If the three emended office and government abbreviations are counted as additional holes, the figure is 66/113. Sixty-six require
zero letter changes under the declared normalized Roman spelling,
40 are restorations and four are conjectures. The 44 latter spans
are holes in the strict lexical count. Separately, three of eight
protocol spans are exact, three abbreviations need supplied letters,
19 isolated `X` have unassigned function and a stranded `T` is not
assigned to a word. The unedited grid preserves every one of the 16
masked positions. The strict Latin and mechanically transliterated
Cyrillic files add word breaks only. The edited reading retains
brackets and open alternatives. [Strict Latin](6712/strict-latin.txt)
· [Strict Cyrillic](6712/strict-ru.txt)
· [Word ledger](evidence/ALIGNMENT.tsv)
· [Ambiguity tests](evidence/ALTERNATIVE_RESULTS.tsv)

“Verbatim” and “in advance” each take three edits at positions 67–74.
“Little” and “new” each take three at 202–206. “Polish–French” and
“only French” each take three at 428–444. The text leaves these
choices open. The proposed internal number forty-two requires
two edits to its first word. The name Wrangel requires three.
[Edited text](6712/reading-ru.md) · [Translation](6712/translation-en.md)

## Transcription doubts

- AXHTTN TPOT (p. 6 groups 41–42) - read: AXHTT NTPOT in the trial; checked: image, decode, transcription; the same written ten letters are repartitioned.
- ILAUL / XARE-like cluster (p. 16 line 10) - read: one masked additional slot in trial B; checked: image, decode, transcription; its five-slot assignment remains a trial.
- UOJM / IIJI? (p. 6 group 70, p. 17 line 1) - read: IIJI? in the trial; checked: image, decode, transcription; independent station reading shows five apparent positions and the last letter is open.
- EEGUI-like pair (p. 17 line 11) - read: one group in B, both in A; checked: image, decode, transcription; the apparent repetition may belong to the original reception.
- MN?OP, T?NKT, AT?DX, LZA??, SI??? and terminal PQ / PG - read: masks or stated alternatives; checked: image, decode, transcription; the detailed locations and shorter/longer group readings remain in the locus table.

## Remaining gaps

- Original cipher body, length and closing check - blocker: workable; the 864-position typescript and Toruń station sheets leave the p. 16 extra slot, p. 17 repeated group and closing 4[2/7]907 unresolved. Settled only by an independent reception or sender copy, or by a further witness of the same wire; a search of other archive copies is still open.
- Masked cells, overwritten clusters and several nonmatching groups - blocker: illegible; the photographs and parallel witness were collated. Preserve 16 question marks, the 19 unassigned X cells and the stray T. Their presence in the fitted stream does not establish their transmitted function.
- Opening wording, the Entente qualifier, the French treaties clause and other edited spans - blocker: workable; several readings tie under the fixed fit. These are restorations, not missing material: a cleaner parallel text, a contemporary decipherment, or a further blind test of the tied readings could distinguish the alternatives and test the remaining restorations.

## Escalation

- [x] siblings — Compared the typescript and the Toruń copy, including the heading of the next dispatch where the station copy ends. The earlier VIOLET 812 repeat and the December dispatch in the adjacent leaf are separate.
- [x] clear-pages — Read the indicators, headings, closing, signature and page transition. None supplies same-message plaintext.
- [x] known-keys — The earlier 21-column family transfer missed. Applied the published no. 812 order unchanged to 947’s 864-position and 907-B inputs. It reproduced its own 6714 text and gave zero of four comparison anchors on either 947 input. The open no. 658 proposal’s order is outside the pinned sources used here. [Diagnostic](evidence/sibling-transfer.txt)
- [x] print — The saved vetting records the checked diplomatic and cryptographic sources. The British intercept and Soviet file possibilities remain open.
- [x] key-rebuild — Screened competing trial lengths, then refitted the selected width and witness construction without a crib.
- [x] retry — Revisited the disagreements on the images and measured the leading Russian alternatives under the unchanged order.

## Replay and credit

Run `python3 -B replay.py` from this folder. It checks four witness
constructions, the winning permutation and inverse, the masking,
the word and protocol counts, the two strict displays and the twelve
edit comparisons. The recorded search can also be rebuilt from repository
language sources, NumPy and a C++17 compiler. For the no. 812 transfer,
run `python3 -IB sibling_check.py /path/to/cyphersolver`. [Search replay](evidence/search/REPLAY.md)
· [Prior work and credits](PRIOR_ART.md)

The source is the public archive PDF. The package contains text and
source references. Andrew Beling with AI agents contributed the
collation, fitted order and partial reading. Daniel Bourdeau identified
the catalogue case. tttzqw with Gemini 4 Carbon supplied earlier
transposition methods and language resources used in the work.
