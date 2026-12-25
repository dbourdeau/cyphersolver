# Notes — Carl Bonde to King Charles XI, Paris, 22 December 1677 O.S. / 1 January 1678 N.S. (`bonde1677dec22`, Cat. #2317)

Status: read in part (**80 of 105 cipher words exact = 76.2%**, 25 marked, 0 unmarked, 477 of 477 mapped units = 100.0% via `docs/_replay.py`; secondary strict `units.tsv` count including 15 unmapped open-code-only words: 66 of 120 = 55.0%, 477 of 506 numeric groups mapped = 94.3%).

## Scope and bare-cipher verification

- **Document:** Swedish envoy Carl Bonde (Paris) to King Charles XI of Sweden, dated `Paris d. 22 Decemb 1677 / 1 January 1678` (`R0003797_00506L`).
- **Bare (unglossed) coverage:** Lines 1–11 of `00504L` carry a partial contemporary Stockholm chancery interlinear gloss (`Milord Lee`, `Engelandh`, `Parlementerne`, etc.) and are excluded from this transcription and measurement. From `00504L` line 12 (`Månad 119.102.34...`) through the full pages `00504R` and `00505L` and the closing cipher lines `00505R` lines 1–3, the manuscript is **100% bare (zero interlinear gloss)**.

## Key provenance and disclosure of `KEY_v10.tsv` overlap with `00504L` L01–L11

- **Frozen key applied:** `key.tsv` is a byte-identical copy of `targets/bonde1676/despatches/keys/KEY_v10.tsv` (179 entries; `mcbratney`, `kvant`, `contemporary`). No entries were modified or added from the bare pages read here.
- **Partial overlap disclosure (`LINEAGE.md`):** Per `targets/bonde1676/despatches/keys/LINEAGE.md`, `KEY_v10.tsv` is **not** fully independent of the glossed top of this same despatch: its 15 new word codes (`358` fred, `441` parlemente, `266` affaire, `418` march, `443` pommern, `435` preussen, `431` ordre, `449` quarteer, `476` engeland, `277` bäyern, `436` pohlen, `437` polnisk, `302` conservera, `496` regement, `349` fransk) and the `144 l->b` update were read from the Stockholm chancery glosses on **`00504L` lines 1–11** and the Jan 1678 despatches (`00517–00523`).
- **Sensitivity check excluding all `KEY_v10` additions:** Across all 105 `_replay.py` words on the four bare pages, only **5 exact words** touch any of those 16 `KEY_v10` additions: `476` (`engeland`, `505L_L19`), `496` (`regemente`, `505L_L24`), and `144` (`behåla` `504L_L23`, `brabant` `505L_L03`, `bryta` `505R_L01`); code `358` appears only in two already-marked holes (`fredzförs[l]ag` `504L_L20-21`, `[e->b]efred[x->i]gas` `505L_L15`). Excluding all 5 exact words that depend on `KEY_v10`'s `504L`/Jan-1678 additions leaves **75 of 100 remaining words exact (`75.0%`)** under pre-`504L` `KEY_v9` alone.

## Statistical verification

- Non-circular 5,000-trial shuffled-key Swedish character-trigram log-likelihood control (`control.py`, seed `16771222`, using strictly external `lang/lexicons/sv.json.gz` with zero target-specific vocabulary):
  - **Primary (`KEY_v10`, `72` multi-code letter words, `92` letter codes):** obs `-8.50205` vs null `-11.466912 +/- 0.293453` (max `-10.424035`), **`z = +10.103`** (`0/5,000` ties, `p = 0.0002`).
  - **Strict pre-`504L` sensitivity check (excluding `144` and all 15 `KEY_v10` word codes; `67` words, `87` letter codes):** obs `-8.423484` vs null `-11.313823 +/- 0.299139` (max `-10.354376`), **`z = +9.662`** (`0/5,000` ties, `p = 0.0002`).

## Transcription doubts

- Right-edge gutter clipping on verso pages (`00504L` lines 12, 13, 14, 17, 19, 22, 23; `00505L` lines 2, 5, 10, 11, 16, 27, 28) truncates the final digit of several marginal groups; clipped letters are supplied in brackets in `reading.md` and `units.tsv`.
- Code `67` is frozen as `x` in `KEY_v10.tsv`, but occurs consistently as Swedish `i` in `s[x->i]na`, `appreh[e]ns[x->i]on`, `g[x->i]orde`, `sk[x->i][c]ka`, `hembl[x->i][g]`, `[e->b]efred[x->i]gas`. Kept unchanged in `key.tsv` and marked `[x->i]` in `reading.md`.
- Code `476` decodes mechanically to `engeland` under `KEY_v10.tsv` (`transportera sedem beli op uti Engeland`, `00505L` L19), which may reflect either a nomenclator slip by Bonde's clerk or an alternate geographical referent (`Tyskland`) in context.

## Remaining gaps

- 20 distinct 3-digit nomenclator/null codes (`421` [x5, contextually Spanish Netherlands/Flanders], `340` [x2, English], `303` [x2, interest], `467` [x2, the Dutch], `398` [Konung], `451`, `465`, `477`, `351` [Princen], `393` [dessein], `394`, `367`, `471` [Spanien], `252` [Armee], `379` [handling], `257`, `399`, `136`, `12`, `3`) are not present in frozen `KEY_v10.tsv` and remain bracketed as holes.
- Lines 1–11 of `00504L` (which carry contemporary interlinear glosses) were intentionally excluded so that all measured text is 100% bare.

## Escalation

- [ ] Cross-check the 20 unmapped 3-digit nomenclator codes against glossed 1677–1678 despatches in `R0003797` (e.g. `00456`, `00468`, `00476`, `00495–00498`) to promote them in a future `KEY_v11.tsv`.
- [ ] Optional human paleographic spot-check of the gutter-clipped verso line ends on `00504L` and `00505L`.
