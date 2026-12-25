> Maintainers' note, 25 Dec 2026 (PR #3801): filed here because it is the same alphabet (one key, one entry). 6 of 9 cipher words (66.7%) are given whole by the key. One sign was changed on the scan (HAB image 00221, line 4): the fourth sign is the crossed 2 (u), the same sign as in *sulphurem*, *sulpur* and *soluit*, and not the 4 of *salem*. The word is *solum*, as `targets/wolfenbuettel80/NOTES.md` had it, and not *solem*.

# Notes — Wolfenbüttel Cod. Guelf. 80.4 Aug. 8°, f. 105r (Cat. #3897)

Contributor's status line (counts replaced by the maintainers' note above): read in part (48/48 cipher signs mapped = 100.0%, 47/48 exact = 97.9%, 6/9 cipher words exact + 3 marked = 0 silent diffs; uses unchanged `targets/wolfenbuettel80/key.tsv`).

## Relation to `targets/wolfenbuettel80/NOTES.md`

`targets/wolfenbuettel80/NOTES.md` already noted preliminary readings of seven words on f. 105r (`mercuricm`, `sulphurem`, `salem`, `fiat` [suggested], `solum`, `arso`, `sulpur`) while keeping f. 105r outside that record as Catalogue `#3897`. This target is therefore **not** a first break (`first_break: false`, `prior_solution.exists: "partial"`). The new contributions here are:
1. Reading `L05c` (`y V 6 K T D` + curved `-ur` abbreviation with overbar) as **`soluit[ur]`** ("is dissolved", previously `s?lui?t`).
2. (Withdrawn at review: the PR read `L04b` as `solem`; the scan gives `solum`, the reading already in the parent folder.)
3. Providing a complete diplomatic transcription (`transcription.txt`), mechanical replay (`replay.py`, `0.0%` unmarked), and 5,000-trial Latin lexicon control (`control.py`).

## Statistical control (`control.py`)

Evaluated within-word Latin 3-gram log-probability strictly from the repository's shared Latin lexicon `lang/lexicons/la.json.gz` (31 trigram windows across the 9 cipher groups, 13 distinct signs):
- **Real key (`targets/wolfenbuettel80/key.tsv`):** `-8.307424` nats/3-gram.
- **5,000 random 1-to-1 assignments into the 23-letter Latin alphabet:** mean `-15.089376`, sd `1.386832`, max `-9.842568`, **`z = +4.89`** (rerun with `solum`), **`0/5,000`** ties (`p = 0.0002`).

## Transcription doubts

- **L04b `solum` (`y V 6 K 7`)**: read: `K`; checked: image, decode. The PR had `4` (`solem`). On HAB image `00221.jpg` the fourth sign has the cross-stroke of `K` as in `sulphurem`, `sulpur` and `soluit`; the `4` of `salem` one line above is a different shape. Settled at review as `K`.
- **L01 `mercuri[u]m` (`7 4 B 2 K B T 2 7`)**: The penultimate glyph lacks the clear horizontal crossbar of `K` (`u`) and reads `2` (`c`), yielding literal `mercuricm`; marked `mercuri[u]m` in `reading.md`.
- **L05b `e[t]` (`4`)**: Stands beside a dark ink smudge; the cipher glyph `4` (`e`) is clear, while the second letter or abbreviation stroke of `et` is obscured by the smudge.
- **L05c `soluit[ur]` (`y V 6 K T D` + `-ur`)**: The six cipher signs `y V 6 K T D` (`soluit`) are clear; the final mark with an overbar is a standard medieval Latin `-ur` abbreviation rather than cipher letters.
- **Clear-text tail of L04 and L06**: The faded clear-text Latin words after `solem`/`solum` on L04 and after `albus et` on L06 are heavily abraded on the leaf; they are outside the cipher groups.

## Remaining gaps

- `mercuri[u]m`, `e[t]` and `soluit[ur]`: one sign, a smudge and an abbreviation that the key does not give - blocker: `illegible`.
- Two faded clear-text words at the right ends of lines 4 and 6 - blocker: `illegible` (abraded ink on single witness `00221.jpg`).

## Escalation

- [x] Full-resolution HAB scan `00221.jpg` (f. 105r) downloaded and re-inspected at high zoom alongside `00218.jpg` (f. 103v).
- [x] Verified unchanged `targets/wolfenbuettel80/key.tsv` reproduces 47/48 signs with 0 silent replay diffs and passes 5,000-trial non-circular Latin control (`lang/lexicons/la.json.gz`, `z = +4.89`, `0/5,000` ties).
