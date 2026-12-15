# Prior-art search record

Prior-art searches were conducted through **2026-12-06** across cipher catalogues, open repositories, Zenodo deposits, and Swedish historical literature. No earlier pairing of `87–89` with `85–86`, Swedish-with-diacritics reading under System A, or decipherment of the `88R12–89R05` continuation was found. Priority remains provisional pending any unindexed 19th-century print edition.

## 1. Cyphersolver catalogue and K 259 target (`dbourdeau/cyphersolver`)

- **Catalogue entry 1616** (commit `5ce87c119813ab5c8b9beecd3783d1792a9be8b0`): lists `90R–93L` (read in part, no period clear found) and `87–89` (*"not system A, unidentified, unread"*).
- **Brice Dudout's inventory and PR `#759`:** `targets/duben1764/NOTES.md`, `INVENTORY_chiffer1.md`, `sysA_1616/letter90/c87L_first3lines_test.txt`, and `decode_87L_first3lines_key_c01.txt`. Dudout correctly listed `85–86` as *"Swedish clear text 'Nyheter från Finland', headed 'Chiffer n:o 1'"* and transcribed the first three lines of `87L`. Applying `key_c01` to those three lines emitted short Swedish strings (`ut an`, `s va r`), but because the test sought French, Dudout concluded that `87–89` was not System A and never connected it to `85–86`.
- **Issues and PRs through `#1387` (2026-12-06):** Searched all open PRs, the 40 most recent issues/PRs, and targeted queries (`duben`, `1616`, `450`, `Lovisa`, `A0073297`, `Finland`, `87-89`, `Ehrensvard`, `Ramsai`, `"K 259"`). Relevant items (`#477`, `#541`, `#759`, `#1009`, `#1022`, `#1160`, `#1215`, `#1313`) contain no reading or pairing of `87–89`.

## 2. Independent Zenodo reconstructions

- **Viktor Kvant (2026-12-05):** Checked `zenodo.24869522` (*Zero-Seed Reconstruction of C. W. von Düben's Ciphers No. 1 and No. 2*) and `zenodo.24869535` (Frederick II). Inspection of `plan_c1_locked.md` and `c1_avkodning_k259.txt` in `24869522` confirms Kvant worked strictly on the French letters (`96–99`, `101–103`, `105–110`, `112–117`) and did not treat `85–89`.

## 3. Printed historical editions and web searches

- **Fritz Arnheim (1891):** Printed extracts of Lovisa Ulrika's French correspondence (including March 1764 and November 1765 letters in K 259), not the Swedish Finland report `85–89`.
- **Web and archival phrase searches:** Exact-phrase queries for `"Nyheter från Finland"` (with Ehrensvärd / Ramsay / Lovisa Ulrika / K 259), `"Borgmästaren Forsell"`, `"Biörnberg" "Stora bandet"`, `"omstöpning af alt"`, `"komma på min syndiga"`, `"Vid Genomresan här i landet"`, `"hattar och mössor äro misnögde"`, and `"A0073297"` with `85–89` returned general biographical and historical background only and no published edition or decipherment of `85–89`.

## What would overturn novelty

An earlier printed Swedish historical edition (for example in an unindexed 19th-century volume of *Historiska handlingar* or a regional Finnish/Sveaborg monograph) printing `85–86` together with the `88R12–89R05` continuation, or an external decipherment of `87–89` predating 2026-12-06.
