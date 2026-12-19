# Magnus Stenbock (prisoner in Copenhagen) to Princess Ulrika Eleonora, 1714: a Swedish chancery nomenclator with period interlinear decipherment (Riksarkivet K 255, A0073659)

Status: decoded, not read (K1710 CV-syllable grid applied in `key_k1710_hybrid.tsv` and replayed on held-out 178V/192H and `stenbock1713` petition via `verify_replay.py`; full 40-page image alignment of the 837 doubtful `?` period-gloss words remains open)

Stockholm, Riksarkivet, Kungliga arkiv, *Skrivelser till Ulrika Eleonora d.y. i kvart*, SE/RA/710003/02/007/d/2/K 255 (IIIF `https://lbiiif.riksarkivet.se/arkis!A0073659/manifest`, 313 images), images 168-209: letters of Field Marshal Magnus Stenbock, prisoner of the Danes in Copenhagen, to Princess Ulrika Eleonora (*Stormächtigste Allernådigste Princesse*, *Edert Kongl. Höghet*), 1714 (e.g. *Copenhagen d. 8. Februarij 1714* on 181, *17. aprilis 1714* on 192 left), written in numbers with clear words mixed in. A period hand has written the decipherment between the lines over almost all of it. French enclosures on 178 right - 180 and 207 right - 209. No images are published here; link the Riksarkivet viewer.

**Original deposit:** Viktor Kvant (GitHub Precatio, with AI agents), issue #1314, 5 Dec 2026, Zenodo 10.5281/zenodo.24869566 (CC BY 4.0), data files in `research/kvant_zenodo_2026-12-05/stenbock1714/`. Maintainer replay (11 Dec 2026): `replay/replay_stenbock1714.py` (`192H` similarity `0.7119` vs 20 nulls max `0.2675`; 3,322/5,904 = 56.3% exact word fit, 4,125 = 69.9% near; identified `stade1710` `K1710` CV-syllable grid `99-182` and Brice Dudout's `stenbock1713` petition as the same codebook family).

## 17 Dec 2026 update: K1710 syllable-grid integration (`key_k1710_hybrid.tsv`), held-out word audit, and blind `stenbock1713` petition check

- **Syllable-block fix (`key_k1710_hybrid.tsv`, 516 entries, zero fitting on held-out `178V` or `192H`):** Replaces the EM single-letter truncations in `31-304` (e.g. `101 b -> bi`, `121 g -> gi`, `142 l -> lu`, `150 n -> ni`, `168-172 s -> sa/se/si/so/su`, `175 t -> ti`, `274 h -> lig`) with `targets/stade1710/key.tsv` (`K1710`) while preserving attested Stenbock/Bender letters where K1710 has unknown `?51/?56/?58` and keeping `572 = god` rather than K1710's uncertain `gärna?`. Also corrects 11 EM-truncated word stems from K1710 (`337 allt`, `531 fall`, `590 Hannover`, `591 Hans`, `596 Herr`, `597 Hertzog`, `655 Kriegs`, `718 mindre`, `950 stand`, `997 till`, `1026 ut`).
- **Held-out gate lift (`verify_replay.py`, deterministic):**
  - **Gate A (`178V`, held out):** `141/146` groups in key; similarity **`0.7839`** (up from `0.7722`; 20 shuffled-key nulls max `0.4310`); **`87/122 (71.3%)`** exact word matches and **`100/122 (82.0%)`** near matches (up from `82` exact / `97` near; 28 gloss words carry transcriber `?`).
  - **Gate B (`192H`, held out):** `365/376` groups in key; similarity **`0.7298`** (up from `0.7119`; 20 shuffled-key nulls max `0.2527`); **`86/157 (54.8%)`** exact word matches and **`120/157 (76.4%)`** near matches (up from `83` exact / `109` near; 16 gloss words carry transcriber `?`).
  - **Word-level audit table (`count_heldout_178V_192H.tsv`):** All 279 words of held-out `178V` and `192H` recorded with character match counts and transcriber `?` flags.
- **Full Swedish corpus word fit (training included):** `3,443 / 5,904` (**58.3%**, +121 exact words over old EM) exact and `4,307 / 5,904` (**73.0%**, +182 near words over old EM) near; `837` (14.2%) gloss words carry transcriber `?`.
- **Blind coverage on Stenbock's 1 May 1714 petition (`targets/stenbock1713/dudout/petition_groups.tsv`):** `key_k1710_hybrid.tsv` covers **`1,113 / 1,175 (94.7%)`** cipher groups completely blind, including **`+438`** groups previously marked non-`'S'` (uncertain/open) in `petition_groups.tsv`, achieving `sv17 bpt = 3.878` vs 100 shuffled-key nulls `4.532 +/- 0.168` (`min 4.149`, **`z = +3.90`**, 100/100 nulls).

## Prior art
- The letters carry their own contemporary interlinear decipherment (1714); `first_break: false`.
- `targets/stade1710` (`K1710`), `targets/bender1712`, and the petition in `targets/stenbock1713` belong to the same Swedish Royal Chancery nomenclator family.

## Transcription doubts
All transcriptions in `research/kvant_zenodo_2026-12-05/stenbock1714/D_corpus` were produced by two AI vision passes adjudicated to corpus D; only page `192` row ends/starts were spot-checked on the image during the 11 Dec 2026 replay.

- page 192, left row ends 1-4 and right row starts 1-7 - read: as in corpus D; checked: image (A0073659_00192, 11 Dec 2026), decode; all agree, `1?9` (left row 4) remains doubtful on the scan.
- remaining `?` marks on cipher groups (2-3% per page) and 837 `?`-marked period-gloss words across the 40 Swedish pages - read: kept with `?` flags in corpus D and `count_heldout_178V_192H.tsv`; checked: decode; full image verification against A0073659 scans not yet done.

## Remaining gaps
- Full page-by-page word alignment and image audit of the 837 `?`-marked period-gloss words across all 40 Swedish pages of K 255 (held-out 178V and 192H are now audited in `count_heldout_178V_192H.tsv`) - blocker: workable; requires image-by-image verification against Riksarkivet A0073659 scans.
- Whether Stenbock's 1 May 1714 petition in `targets/stenbock1713` should be updated with `key_k1710_hybrid.tsv` (1,113/1,175 = 94.7% blind group coverage) - blocker: workable; left to the maintainers and contributor of `stenbock1713`.
- Prior art check in Malmstrom 1901, Loenbom, DECODE, and Lasry - blocker: not-attempted.

## Escalation
- [x] siblings: `stade1710` (`K1710`), `bender1712`, and the `stenbock1713` petition confirmed as one Swedish Chancery nomenclator family.
- [x] clear-pages: contemporary interlinear decipherment present on the pages; French enclosures noted.
- [x] known-keys: K1710 CV-syllable grid (`31-304`) and 11 word-stem fixes applied in `key_k1710_hybrid.tsv`, lifting both held-out gates (`178V` `0.7839`, `192H` `0.7298`) and covering 94.7% of `stenbock1713` petition groups blind.
- [x] key-rebuild: deterministic `key_k1710_hybrid.tsv` (516 entries) built and verified via `verify_replay.py`.
- [x] retry: `verify_replay.py` reproduces all held-out metrics and writes/verifies `count_heldout_178V_192H.tsv`.
- [ ] print: Malmstrom 1901 and Loenbom not searched.

## Credits
Viktor Kvant (Precatio), with AI agents: original transcription of K 255 (`corpus D`), EM key, held-out gates, final-line audit (Zenodo 10.5281/zenodo.24869566, 5 Dec 2026), and 17 Dec 2026 K1710 syllable-grid integration (`key_k1710_hybrid.tsv`), held-out word audit (`count_heldout_178V_192H.tsv`), and blind `stenbock1713` petition benchmark (`verify_replay.py`). Maintainer replay (11 Dec 2026): `replay/replay_stenbock1714.py`, initial word-fit audit, and sibling comparisons with `stade1710` and `stenbock1713`.
