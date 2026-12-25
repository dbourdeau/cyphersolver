# Notes — Wolfenbüttel Cod. Guelf. 80.4 Aug. 8°, f. 105r (Cat. #3897)

Status: read in part (48/48 cipher signs mapped = 100.0%, 47/48 exact = 97.9%, 6/9 cipher words exact + 3 marked = 0 silent diffs; uses unchanged `targets/wolfenbuettel80/key.tsv`).

## Relation to `targets/wolfenbuettel80/NOTES.md`

`targets/wolfenbuettel80/NOTES.md` already noted preliminary readings of seven words on f. 105r (`mercuricm`, `sulphurem`, `salem`, `fiat` [suggested], `solum`, `arso`, `sulpur`) while keeping f. 105r outside that record as Catalogue `#3897`. This target is therefore **not** a first break (`first_break: false`, `prior_solution.exists: "partial"`). The new contributions here are:
1. Reading `L05c` (`y V 6 K T D` + curved `-ur` abbreviation with overbar) as **`soluit[ur]`** ("is dissolved", previously `s?lui?t`).
2. Re-inspecting the 4th sign of `L04b` on HAB image `00221.jpg` at high zoom (`solem` vs `solum` — see Transcription doubts below).
3. Providing a complete diplomatic transcription (`transcription.txt`), mechanical replay (`replay.py`, `0.0%` unmarked), and 5,000-trial Latin lexicon control (`control.py`).

## Statistical control (`control.py`)

Evaluated within-word Latin 3-gram log-probability strictly from the repository's shared Latin lexicon `lang/lexicons/la.json.gz` (31 trigram windows across the 9 cipher groups, 13 distinct signs):
- **Real key (`targets/wolfenbuettel80/key.tsv`):** `-8.326796` nats/3-gram.
- **5,000 random 1-to-1 assignments into the 23-letter Latin alphabet:** mean `-15.096576`, sd `1.343545`, max `-9.792782`, **`z = +5.04`**, **`0/5,000`** ties (`p = 0.0002`).

## Transcription doubts

- **L04b `solem` vs `solum` (`y V 6 4 7` vs `y V 6 K 7`)**: Re-inspection of HAB image `00221.jpg` at high zoom shows the 4th glyph is genuinely ambiguous between an open-top `4` (`e`, cf. `e[t]` on L05) and a crossed-bar `K` (`u`, cf. `sulpur` on L06 and `soluit` on L05; contrast the more rounded `4` in `salem` directly above on L03). Grammatically, *fiat* normally takes the nominative (*fiat solum*, matching the preliminary `solum` in `targets/wolfenbuettel80/NOTES.md`), whereas *fiat : solem* ("let there be [made] gold") would require accusative-for-nominative or an implied verb across the colon. The transcription retains `4` (`solem`), with `K` (`solum`) flagged as an equally plausible alternative.
- **L01 `mercuri[u]m` (`7 4 B 2 K B T 2 7`)**: The penultimate glyph lacks the clear horizontal crossbar of `K` (`u`) and reads `2` (`c`), yielding literal `mercuricm`; marked `mercuri[u]m` in `reading.md`.
- **L05b `e[t]` (`4`)**: Stands beside a dark ink smudge; the cipher glyph `4` (`e`) is clear, while the second letter or abbreviation stroke of `et` is obscured by the smudge.
- **L05c `soluit[ur]` (`y V 6 K T D` + `-ur`)**: The six cipher signs `y V 6 K T D` (`soluit`) are clear; the final mark with an overbar is a standard medieval Latin `-ur` abbreviation rather than cipher letters.
- **Clear-text tail of L04 and L06**: The faded clear-text Latin words after `solem`/`solum` on L04 and after `albus et` on L06 are heavily abraded on the leaf; they are outside the cipher groups.

## Remaining gaps

- Paleographic ambiguity on L04b sign 4 (`4` = `e` `solem` vs `K` = `u` `solum`) and two faded clear-text words at the right ends of lines 4 and 6 - blocker: `illegible` (abraded ink on single witness `00221.jpg`).

## Escalation

- [x] Full-resolution HAB scan `00221.jpg` (f. 105r) downloaded and re-inspected at high zoom alongside `00218.jpg` (f. 103v), including L04b sign 4 (`solem` vs `solum`).
- [x] Verified unchanged `targets/wolfenbuettel80/key.tsv` reproduces 47/48 signs with 0 silent replay diffs and passes 5,000-trial non-circular Latin control (`lang/lexicons/la.json.gz`, `z = +5.04`, `0/5,000` ties).
