# dorffler1682 (p418): Simon Dörffler to King Charles XI of Sweden, Warsaw, 14 January 1689, images 418 right and 419 left (Riksarkivet 19/102, catalogue 1773)

**Status:** read in part with the known original Riksarkivet key (`key.tsv`, transcribed by Mike German / Steps Ventures, CC BY 4.0) and `key_corrections.tsv` (223 *wie*, 225 *wir*), byte for byte the files of `targets/dorffler1682/`. One cipher passage of 8 physical lines (`R00`-`R04` on 418 right, `L01`-`L03` on 419 left), 134 code groups (73 distinct, the two clipped groups counted by their visible digits), 38 cipher words: 35 read (one with a one-digit slip counted as read), 3 holes (the opening and two groups clipped at the binding). Read share **35 of 38 (0.921)**. `decryption_1689-01-14.txt` is the deterministic output of `decode.py`.

## Document & provenance

- **Sender / recipient:** Simon Dörffler (Swedish resident in Poland) to King Charles XI.
- **Date & place:** Warsaw, 14 January 1689 (`Warschau d. 14 Jan. 1689` on `R0003596_00419` right).
- **Archive:** Riksarkivet, *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`), images `00418` (cipher at the foot of the right-hand page) and `00419` (top of the left-hand page). IIIF manifest <https://lbiiif.riksarkivet.se/arkis!R0003596/manifest>; Public Domain Mark; no image committed.
- **Contemporary witness:** a Stockholm chancery interlinear decipherment stands above the cipher lines; the contributor consulted it, so the reading is not blind.

## Credits and history

- Numeric transcription, decoding and reading: Jakub Frąckiewicz (KubaFracek), issue #2692 (18 Dec 2026), AI-assisted (OpenAI Codex for the comparison with the ledger and the Python replay), the gloss and the key known; no person checked the scans.
- Round 16 review (18 Dec 2026): the issue's groups decoded with this key reproduce its raw output; the full-size IIIF images (3896 x 2696 and 3898 x 2710 px) checked at 2-4x: `L02` g2 is `77` and `L03` g4 is `151` (the issue had `47` and `157` and proposed them as repairs); `10~` and `9~` are clipped at the binding; the date is on 419 right. Mike German's one-pass transcription (`research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`, half `p0418R` lines 26-35 and `p0419L` lines 0-4) already held these digits and the gloss; the passage had not been decoded or read in this repository.
- Prior print: none known; not searched beyond the repository.
