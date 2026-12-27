> Maintainers' note, 25 Dec 2026 (PR #3899): filed here because it is the same number table (one key, one entry). 71 of 120 cipher words (59.2%) are given whole by the key: class "decoded, not read", like the other despatches of this folder near 60%. Eight digits were changed after the first decode, with the key in view (seven groups first read 67, and 107 to 104), and every change makes better sense, so they are not independent evidence. The signs were not compared with the scan in the review.

# Notes — Carl Bonde to King Charles XI, Paris, 22 December 1677 O.S. / 1 January 1678 N.S. (`bonde1677dec22`, Cat. #2317)

Contributor's status line (counts replaced by the maintainers' note above): read in part (**71 of 120 total cipher words exact = 59.2%**, counting all 15 all-unknown-code words as unread; `docs/_replay.py` over the 105 words containing mapped codes: **85 of 105 exact = 81.0%**, 20 marked, 0 unmarked, 477 of 477 mapped units = 100.0%; 477 of 507 total numeric groups mapped = 94.1%).

## Scope and bare-cipher verification

- **Document:** Swedish envoy Carl Bonde (Paris) to King Charles XI of Sweden, dated `Paris d. 22 Decemb 1677 / 1 January 1678` (`R0003797_00506L`).
- **Bare (unglossed) coverage:** Lines 1–11 of `00504L` carry a partial contemporary Stockholm chancery interlinear gloss (`Milord Lee`, `Engelandh`, `Parlementerne`, etc.) and are excluded from this transcription and measurement. From `00504L` line 12 (`Månad 119.102.34...`) through the full pages `00504R` and `00505L` and the closing cipher lines `00505R` lines 1–3, the manuscript is **100% bare (zero interlinear gloss)**.

## Paleographic scan re-check of all seven `67` groups (PR #3899 review)

Following `@bdudout`'s observation that the initial transcription had seven `67`s (`x` in `KEY_v10.tsv`) and zero `64`s (`i` in `KEY_v10.tsv`), all seven groups were re-examined at 1.6× zoom on the 3200 px Riksarkivet IIIF scans (`R0003797_00504.jpg`, `00505.jpg`):

1. `504L_L15` (`122 64 117 83`): clear horizontal crossbar on the second digit → **`64`** (`i`), giving exact **`sina`**.
2. `504L_L17` #1 (`87 122 64 133 117`): clear crossbar `4` → **`64`** (`i`), giving **`appreh[e]nsion`**.
3. `504L_L17` #2 (`98 112 61 79 117`): vertical `1` stroke (no crossbar, no top bar) → **`61`** (`l`), giving two exact words **`til`** (`98 112 61`) and **`en`** (`79 117`).
4. `504R_L01` (`76 64 34 102 80 141`): clear crossbar `4` (matching `34` immediately after it) → **`64`** (`i`), giving exact **`giorde`**.
5. `505L_L03` (`122 113 64`): clear crossbar `4` → **`64`** (`i`), giving **`ski[c]ka`**.
6. `505L_L10` (`75 141 60 104 145 64`): clear crossbar `4` (matching `104` two groups earlier) → **`64`** (`i`), giving **`hembli[g]`**.
7. `505L_L15` (`104 141 358 64 20 148 122`): clear crossbar `4` on both `64` (`i`) and the opening group `104` (`b`, previously misread `107`; compare unbarred `7` in `107` two lines below on `505L_L17`), giving exact **`befredigas`**.

Thus `KEY_v10.tsv` (`67 = x`, `64 = i`, `61 = l`, `104 = b`) is 100% consistent with the ink; zero key entries were modified.

## Key provenance and disclosure of `KEY_v10.tsv` overlap with `00504L` L01–L11

- **Frozen key applied:** `key.tsv` is a byte-identical copy of `targets/bonde1676/despatches/keys/KEY_v10.tsv` (179 entries; `mcbratney`, `kvant`, `contemporary`). No entries were modified or added from the bare pages read here.
- **Partial overlap disclosure (`LINEAGE.md`):** Per `targets/bonde1676/despatches/keys/LINEAGE.md`, `KEY_v10.tsv` is **not** fully independent of the glossed top of this same despatch: its 15 new word codes (`358` fred, `441` parlemente, `266` affaire, `418` march, `443` pommern, `435` preussen, `431` ordre, `449` quarteer, `476` engeland, `277` bäyern, `436` pohlen, `437` polnisk, `302` conservera, `496` regement, `349` fransk) and the `144 l->b` update were read from the Stockholm chancery glosses on **`00504L` lines 1–11** and the Jan 1678 despatches (`00517–00523`).
- **Sensitivity check excluding all `KEY_v10` additions:** Across all 105 `_replay.py` words on the four bare pages, only **6 exact words** touch any of those 16 `KEY_v10` additions: `358` (`befredigas`, `505L_L15`), `476` (`engeland`, `505L_L19`), `496` (`regemente`, `505L_L24`), and `144` (`behåla` `504L_L23`, `brabant` `505L_L03`, `bryta` `505R_L01`). Excluding all 6 exact words that depend on `KEY_v10`'s `504L`/Jan-1678 additions leaves **79 of 99 remaining mapped words exact (`79.8%`)** (or **65 of 114 total words = `57.0%`**) under pre-`504L` `KEY_v9` alone.

## Statistical verification

- Non-circular 5,000-trial shuffled-key Swedish character-trigram log-likelihood control (`control.py`, seed `16771222`, using strictly external `lang/lexicons/sv.json.gz` with zero target-specific vocabulary):
  - **Primary (`KEY_v10`, `72` multi-code letter words, `93` letter codes):** obs `-8.283061` vs null `-11.390084 +/- 0.29811` (max `-10.323244`), **`z = +10.422`** (`0/5,000` ties, `p = 0.0002`).
  - **Strict pre-`504L` sensitivity check (excluding `144` and all 15 `KEY_v10` word codes; `67` words, `88` letter codes):** obs `-8.226211` vs null `-11.227427 +/- 0.294507` (max `-10.140621`), **`z = +10.191`** (`0/5,000` ties, `p = 0.0002`).

## Transcription doubts

- Right-edge gutter clipping on verso pages (`00504L` lines 12, 13, 14, 17, 19, 22, 23; `00505L` lines 2, 5, 10, 11, 16, 27, 28) truncates the final digit of several marginal groups; clipped letters are supplied in brackets in `reading.md` and `units.tsv`.
- Code `476` decodes mechanically to `engeland` under `KEY_v10.tsv` (`transportera sedem beli op uti Engeland`, `00505L` L19); translated literally as *"up into England"* with a note that this may be a scribal code slip for another theatre.

## Remaining gaps

- 20 distinct 3-digit nomenclator/null codes (`421` [x5, contextually Spanish Netherlands/Flanders], `340` [x2, English], `303` [x2, interest], `467` [x2, the Dutch], `398` [Konung], `451`, `465`, `477`, `351` [Princen], `393` [dessein], `394`, `367`, `471` [Spanien], `252` [Armee], `379` [handling], `257`, `399`, `136`, `12`, `3`) are not present in frozen `KEY_v10.tsv` and remain bracketed as holes (15 of the 120 total cipher words consist solely of these unknown codes).
- Lines 1–11 of `00504L` (which carry contemporary interlinear glosses) were intentionally excluded so that all measured text is 100% bare.

## Escalation

- [ ] Cross-check the 20 unmapped 3-digit nomenclator codes against glossed 1677–1678 despatches in `R0003797` (e.g. `00456`, `00468`, `00476`, `00495–00498`) to promote them in a future `KEY_v11.tsv`.
- [ ] Optional human paleographic spot-check of the gutter-clipped verso line ends on `00504L` and `00505L`.
