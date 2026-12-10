# Manuel da Silva SJ to Pedro Barredo SJ, coded letter of orders, certified copy, Tellicherry 1759 (BNP PBA. 614, ff. 33r-34v)

Status: in progress. Attempted, not broken: full four-page diplomatic transcription (`ff. 33r-34v`), seven-section code-route tests, Bernardo de Angelis (RAH) and BNP COD. 10566//3 comparisons, filed tokenisation and control script (`token_streams.tsv`, `reproduce_controls.py`), contributed by impossiblebearclaw (issue #1493, PRs #1515 and #1611). Controls re-run in round 30: figures reproduce, but at matched cardinality they are underdetermined, so there is no negative result; transcription not checked against the scans (round-24 and round-30 reviews below).

Catalogue 2261. Built on the merged #1505 baseline (`NOTES.md`, `profile.json`).

## Source
- Lisbon, Biblioteca Nacional de Portugal, Colecção Pombalina, PBA. 614 ("Cartas diversas"), ff. [33r-34v], BND native master scans `pba-614_0067.jpg` to `pba-614_0070.jpg` (plus boundary leaves `0066` and `0071`; https://bndigital.bnportugal.gov.pt/records/item/298116-cartas-diversas; purl https://purl.pt/48742; `frames.tsv`). The original is "sem acesso"; microfilm F.R. 1174.
- BNP catalogue: "Cópia de uma carta em cifra, escrita pelo padre Manuel da Silva, provincial da Província da Índia, dirigida ao padre Pedro Barredo, certificada por João Lourenço Veloso e Taylor".
- Copy certified at Tellicherry, 2 Dec 1759, by João Lourenço Velloso as a true copy of a letter found inside another delivered by P. José de Andrade for `S.r Lute Gor de Maim` (BNP catalogue reads "Luiz Gordi" at Mahim); English attestation by Wm Taylor, Secry, 2 Jan 1760.

## Full diplomatic transcription and layout (`transcription_v1.txt`, `diplomatic_rows.tsv`)
- All four pages (`ff. 33r-34v`) were transcribed from 4x native-master crops via two isolated zero-context passes (Pass A forward `f. 33r -> f. 34v`, Pass B reverse `f. 34v -> f. 33r`) and reconciled on 6x crops.
- Clear framing text opens `Por Sanctos enteresses de nossa Sagrada Religiaõ` (f. 33r, line 4; earlier `Secretos` reading corrected on 6x crop) and closes with references to specific section/margin-letter clauses (`Letra D (vide Maim)`, `Letras I B (vide Goa)`, `Letra E (vide Lx.a)`), `Cunhado de Seb.m Joze nosso amigo, e rappas`, and signature `Manoel da Silva Provincial / P. da India C. de J.`.
- Seven cipher sections across 29 main lines plus two right-hand blocks: `Maim` (9 lines), `Maim Reverso` (7 lines headed `Pro Reverço ad Conversum`), `Goa` (6 lines + 2-line right block), `Lx.a` (5 lines), `Franca` (3 lines, right note `Ludovicus - 142 / Prova`), `Hispanha` (4 lines, right note `anno ... 1757 / Et erit Ipsa Prova in O`), `Inglaterra` (2 lines, right note `Vide Literam - O - in G e tandem L Prova eam / Dem 3`).
- Total main-line non-zero digits: `N_full = 143` (`N_train = 84` in the earlier four-section slice); full atomic stream across the 29 main lines: `N_tokens = 207` (`61` distinct types).

## Code-route and external Jesuit key comparisons
- **Catchwords as plaintext (all 7 sections):** Zero exact repeated catchwords across the 29 main lines (cognate pairs: `Vt fiat`/`Fiat`, `Ad faciendum`/`Faciendum`, `Disponere`/`Dispositum`, `Factum`/`Factum fuit`, `D. J. 5. Rex`/`Rege`/`Regina`/`Princeps`) and only one repeated multi-digit group (`53` in `M07` and `I01`). Correlations between left-hand code expressions and right-hand Latin catchwords are near zero: `r(digit_count, catchword_len) = -0.0535` (2/29 exact), `r(digit_count, catchword_vowels) = -0.0364`, `r(digit_sum, catchword_a1z26) = -0.0295`, mod-9 matches 4/29 (expected random 3.2).
- **Bernardo de Angelis RAH key (*Cifra nova Indiae Orientalis*, 1601):** Examined via Giuseppe Marino (2023), *Hispania* 83(274), e036. De Angelis uses a 4-to-6-row polyalphabetic 2-digit numerical table (`41..49, 51..59, 61..62`) over a 20-letter alphabet plus a semantic cover-word dictionary (`Francia = Phocas`, `Lyon = Fides`) and a sample ciphertext headed `Prova` (ARSI, FG, 678/21/2). That structure does not match `PBA. 614`; Marino's `Prova` also indicates that in Jesuit cipher practice `Prova` denotes a sample/verification block rather than an arithmetic checksum.
- **BNP `COD. 10566//3`:** Confirmed in BNP Horizon catalogue as *"Cifra de Nomes antigos que se achou no Collegio da Cid[ad]e de Faro no Livro do Registo das Cartas dos Jesuitas em 1759"*. No public scan exists on BND (`needs-physical-access` in Lisbon); by title it is an antique-pseudonym name dictionary rather than a mixed digit/infix-Latin table.

## Matched synthetic positive controls (20 Portuguese + 20 Latin passages)
- Same order-4 LM simulated annealer (`pt-modern`, `la-letters`) run on 20 Portuguese and 20 Latin passages matched to `N_train = 84`, `N_full = 143`, and `N_tokens = 207` (`K_obs = 61`), alongside 20 shuffled-ciphertext negative controls:
  - **Standard 1-to-1 monoalphabetic substitution:** At `N_full = 143`, Portuguese synthetic controls reach `64.4%` mean char accuracy (max `100.0%`; at `N_tokens = 207`, `60.1%` mean, max `100.0%`), proving solver recovery power; real `ff. 33r-34v` streams fail to separate (`z = +1.83` at 143, `+2.15` at 207). A 1-to-1 Portuguese substitution is made unlikely, not ruled out (reported figures, not re-run; see round-24 review) (Latin monoalphabetic shows partial power: `29.3%` mean, max `98.6%` at 143; real `z = -5.14`). At `N_train = 84`, power is marginal (`32.7%` PT, `21.1%` LA).
  - **9-symbol compressed monoalphabetic (`1..9`):** Synthetic mean char accuracy is `12.4%-14.6%` (PT) and `9.3%-14.3%` (LA) at `N = 84` and `143` -> **underdetermined** (annealer lacks recovery power).
  - **Matched-cardinality homophonic (`K = 61` at `N_tokens = 207`):** Synthetic mean char accuracy is `12.9%` (PT) and `7.7%` (LA) -> **underdetermined** (`3.4` tokens/type, below unicity).

## Recorded authenticity hypotheses (open, not settled)
- Issue #1493 raised three hypotheses for future archival check: (1) Goa Jesuits were confined from 26 Sept 1759, before the 2 Dec 1759 Tellicherry certificate (though an enclosed letter could predate the arrests); (2) Portuguese India was split into Goa and Malabar provinces after 1601 (though "Província da Índia" appears in the BNP catalogue); (3) clear references to Pombal's circle (`Cunhado de Seb.m Joze`), `Monita`, and `D. J. 5. Rex` appear alongside the cipher. Following round-23 review, these remain unverified hypotheses and the target is kept open as `not read` / `not solved`.

## Contributed findings (issue #1493, impossiblebearclaw)

### Layout
- Clear framing text, opening "Por Secretos enteresses de nossa Sagrada Religiao" (f. 33r, line 4); clear phrases near the close include "Cunhado de Sebam Joze nosso amigo, e rappaz", "Letra E (vide Lx.a)", "Monita" and "D. J. 5. Rex".
- Seven cipher sections headed Maim, Maim Reverso, Goa, Lx.a, Franca, Hispanha, Inglaterra (the catalogue entry lists Maim, Goa, Hispanha, Inglaterra, Franca).
- Mixed channels: runs of zeros ("000"), digits 1-9, Latin cover words, some split with a digit inside (tant[5]um, Pan[3]dim), marginal capitals, and arithmetic "Prova" blocks.
- Cross-block parallels: Maim line M04 "/ 51 dan Ilus" against Maim Reverso MR02 "... dant llas / dant lus"; the six marginal letters of Goa (I P M O N B) recur permuted in the margin of Lx.a L01.

### Tests (training slice: framing text plus Maim, Maim Reverso, Goa, Lx.a; Franca, Hispanha and Inglaterra held back and not tested)
- Substitution / homophonic / polyalphabetic annealing on the 84 non-zero digits of 20 lines, order-4 letter models: Portuguese -2.571 against a shuffled-ciphertext best of -2.511 (z = +0.78), Latin -1.132 against -1.037 (z = +0.60). No signal.
- Digit infixes in the Latin words: no consistent offset, syllable or word-length rule.
- Acrostics and capitals (EDHIXFGAC, IPMONB, NMSBPOI, S8R8E, NVRAFDVR): no Portuguese or Latin word in either direction or under any of 26 Caesar shifts.
- "Prova" checks by casting out nines and subset sums: no match (Maim digit sum 133 against Maim Reverso 126; Goa 132 against its Prova 83; no subset of the Goa line sums gives 734 or 724).
- Monita Secreta as a book: the Latin phrases and 14 of 19 catchwords do not occur in the Project Gutenberg text (#59382).

### Authenticity questions raised by the contributor
1. The Goa Jesuits were confined from late September 1759, before the copy was certified on 2 Dec 1759.
2. Jesuit India was divided into the provinces of Goa and Malabar; "Provincia da India" and the names Pedro Barredo and José de Andrade were not found in the Jesuit catalogues the contributor searched.
3. Clear words naming Pombal's circle ("Cunhado de Sebam Joze"), "Monita" and "D. J. 5. Rex" sit among the cipher, which the contributor reads as a sign of an anti-Jesuit fabrication.
Conclusion offered: either a code that needs a lost key, or a Pombaline fabrication made to look like a Jesuit directive.

## Review (8 Dec 2026, round 23)
- **No negative result yet.** README Conventions require a matched control for a negative result (a synthetic text of the same length, alphabet and design that the same solver recovers); the controls here are shuffled ciphertext, which show only that the real stream scores no better than its own shuffle. 84 digits is also too short for a substitution attack to be expected to succeed, so the null says little. The digit stream also leaves out the zeros and the words, which the layout suggests are part of the system.
- **Code, not substitution, is the open hypothesis.** The catalogue's description (a margin letter, a run of numerals and syllables, then a Latin catchword per line) reads like a code or nomenclator; the untested route is the one in the catalogue's `verify` field: whether the Latin catchwords are the plaintext of each line, and comparison with BNP COD. 10566//3 (a Jesuit "Cifra de nomes" from the Faro college, 1759) and the Bernardo de Angelis Jesuit East Indies key at the RAH Madrid. Neither was tried.
- **The authenticity points are not checked here and are not decisive.** (1) A letter certified as found inside another letter could have been written and sent before the Goa arrests; the date of writing is not on record here. (2) "Província da Índia" is how the BNP catalogue names the province; whether it is a contemporary usage was not checked. (3) Clear words among cipher are common in letters of the period. None of this was verified against sources in this review, and the target is not closed as "not a cipher" or as a forgery on this evidence.
- **Outcome:** not solved, attempt open. Nothing is closed: no transcription is filed, three sections are untested, the key candidates are untried. The catalogue entry stays as it is (open).

## Review (8 Dec 2026, round 24, PR #1515)
- **Restored record.** The PR rewrote this file and `profile.json` from scratch and dropped the round-1 contributed findings, the round-23 review and five solution steps; they are restored above and in `profile.json` (solution steps are append-only).
- **Transcription.** `transcription_v1.txt` (852 tokens, 411 distinct, measured) and `diplomatic_rows.tsv` are filed, LLM from the images in two passes; no human review. Not checked against the scans here: the BND image host is refused by this session's proxy. The 143 non-zero digits of the 29 main lines reproduce from the TSV; the quoted stream of 207 tokens over 61 types does not (a plain split of the digit and cover-word fields gives 149 tokens, 89 types), so `distinct_symbols` is left unknown until the tokenisation is filed. Small mismatches between the two files (F03 `876341502` in the transcription, `8763415 2` in the TSV) should be settled on the image.
- **Controls.** The matched synthetic controls are the right design, but no solver, corpus or control script was filed, so the figures are reported, not reproduced, and `verification` stays `none`. With 60-64% mean recovery a third or more of matched controls also fail, so the real stream's failure lowers, but does not rule out, a 1-to-1 Portuguese substitution; and the layout (margin letters cited from the clear text as "Letra D (vide Maim)", "Letras I B (vide Goa)", "Letra E (vide Lx.a)"; catchwords; Prova blocks) points to a code, on which substitution tests say little. The 9-symbol and 61-type homophonic tests are underdetermined, as the contributor says.
- **Code route.** Catchword-as-plaintext tests are negative and recorded. The de Angelis comparison is from Marino's published description, not the RAH key itself; it rules out a structural match only.
- **System fields** set without evidence (homophones, nomenclator, nulls, word division "false"/"kept") are reset to unknown.
- **Outcome:** not solved, attempt open. Not closed: the sibling cipher items in PBA. 614 are unopened, the control code is not filed, and the clause-reference reading of the clear text (what "Letra D" in Maim says) is not worked out.


## Remaining gaps
- External codebook / nomenclator key for the 29 indexed clauses (`ff. 33r-34v`; `ff. 31-32` immediately preceding `f. 33r` were physically removed from `PBA. 614`, removal slip on `pba-614_0065-0066`) - blocker: no-key-material; no key in `PBA. 614`, de Angelis (Marino 2023) does not match, and *Monita Secreta* (`#59382`) has 0 incipit hits
- `BNP COD. 10566//3` (Faro college 1759 *Cifra de Nomes antigos*) and Catalogue `#2267` (`BNP COD. 2356`, Goa Vedor da Fazenda 1745-49) - blocker: needs-physical-access; confirmed in BNP Horizon catalogue, not digitised on BND
- Independent second-reader check of `transcription_v1.txt` / `diplomatic_rows.tsv` against the BND scans - blocker: not-attempted (contributor checked `pba-614_0063..0073` directly; BND image host is refused by the review session's proxy)

## Escalation
- [x] siblings: full 443-folio `PBA. 614` `CONTEM` (`bib/catbnp/2069015`), neighboring BND scans (`ff. 4r, 15r, 30, 31-32, 35v-36r`), BNP Horizon `Pombalina + cifra` (`RESMAN`), and Catalogue `#2267` (`COD. 2356`) checked; `PBA. 614` `ff. 33r-34v` is the sole `PBA.` cipher record, and `pba-614_0065` immediately before `f. 33r` is a removal slip (`Foi retirado um documento / fl. 31-32`)
- [x] clear-pages: full clear framing text on `ff. 33r, 34r, 34v` transcribed; clause references (`Letra D (vide Maim)`, `Letras I B (vide Goa)`, `Letra E (vide Lx.a)`) mapped to exact rows `M02`, `G01`/`G06`, and `L05`
- [x] known-keys: Bernardo de Angelis RAH key compared via Marino (2023) (no match); `BNP COD. 10566//3` checked in BNP Horizon/BND (not digitised, `needs-physical-access`)
- [x] print: *Monita Secreta* (Project Gutenberg `#59382`), Marino (2023), and Jesuit catalogues searched (no match)
- [x] key-rebuild: deterministic `token_streams.tsv` and portable `reproduce_controls.py` (`j/y` full corpus alphabet) filed; 20 PT + 20 LA matched controls run on both `plain_149` (`149/89`) and `decomposed_207` (`207/61`) plus `143`/`84` digits; full `Maim <-> Maim Reverso` interleaved alignment documented
- [x] internal lever: `Maim` <-> `Maim Reverso` symbol-by-symbol transformation (`27 == 27` digit count parity, `M06` `+` <-> `MR03` `001`, `MR04` `Z`) and all 4 internal `Vide Literam` / `Prova` pointers (`8`, `B`, `O`, `G`/`L`/`Dem 3`) tested quantitatively (post-#1623 follow-up below; no deterministic rule)
- [x] retry: dual-pass (`Pass A` forward, `Pass B` reverse), 6x reconciliation, and 12x crops (`F03`, `M06`, `MR03`) completed across all four pages

## Transcription doubts
- `f. 33r` l. 4 (`Sanctos` vs `Secretos`): read: Sanctos; checked: image (6x crop), decode (n/a - not solved), transcription (Pass A and Pass B agree)
- `f. 33r` `M04` (`/ 51` vs `751`, `dan Hus` vs `dant lus`): read: / 51 dan Hus (baseline TSV) / 751 dant lus (visual alternative); checked: image (`pba-614_0067.jpg` direct check shows a horizontal top bar on `751` unlike `/` in `M01`/`M08`, and a `t-l` ligature `dant lus` matching spaced `dant lus` in `MR02`), decode (n/a - not solved), transcription (baseline `diplomatic_rows.tsv` kept unchanged so `token_streams.tsv` stays reproducible)
- `f. 33r` `M06` (`J` prefix and `+` separator): read: J Das 97 + 8 at 5; checked: image (12x crop), decode (n/a - not solved), transcription (graphic prefix `J` and cross `+` omitted from `latin_cover_tokens` / `nonzero_digits` in `diplomatic_rows.tsv`, consistent with `/`, `//`, `)`, `int`)
- `f. 33r` `M06` `+` against `MR03` `001` (round-30 review): read: `+` in `M06` / `001` in `MR03`; checked: image (`pba-614_0067.jpg` direct check confirms cross `+` in `M06` aligns with `001` in `MR03`), decode (n/a - not solved), transcription (open whether `+` is a separator or a zero-group substitute; counting `001`'s `1` gives `27 == 27` non-zero digit parity with `Maim`)
- `f. 33r` `MR04` leading `Z` (round-30 review): read: `Z`; checked: image (`pba-614_0067.jpg` direct check confirms a clear capital `Z`, matching the margin letter of `M04`, parallel to `MR01` opening with `E_bar` from `M01`), decode (n/a - not solved), transcription (open why `M04`'s margin letter opens `MR04` ahead of `M08`'s clause)
- `pba-614_0066` (round-30 review): read: blank blue-ruled verso of removal slip `pba-614_0065`; checked: image (direct check of `0065` `765x437` and `0066` `766x443` confirms both are recto and blank verso of the same inserted removal slip for `ff. 31-32`), decode (n/a), transcription (`frames.tsv` updated to include `0065` and relabel `0066` accurately)
- `f. 33r` `MR03` (`001` vs `ool`): read: 97 Das 001 8 at inf 5 ( 8 ) non 6 R 00; checked: image (12x crop), decode (n/a - not solved), transcription (kept in `zero_blocks` in `diplomatic_rows.tsv`; block row excluded from 29-main-line `token_streams.tsv`)
- `f. 33v` `GR01` (`97932` vs `97952`): read: 97932; checked: image (4x crop), decode (n/a - not solved), transcription (Pass A and Pass B agree)
- `f. 33v` `L03` (`D. J. 5. Rex` vs `D. F. 5. Rex` vs `D. F. 3. Rex`): read: D. J. 5. Rex; checked: image (4x crop), decode (n/a - not solved), transcription (Pass A vs Pass B)
- `f. 33v` `L_right` (`Lowas Civitatis` vs `Loxas`/`Locas`): read: Lowas Civitatis; checked: image (4x crop), decode (n/a - not solved), transcription (Pass A and Pass B agree)
- `f. 33v` `F02` (`Factum fuit` vs `Fretum fuit`): read: Factum fuit; checked: image (6x crop), decode (n/a - not solved), transcription (Pass A vs Pass B)
- `f. 33v` `F03` (`876341502` vs `8763415 2`): read: 876341502 (continuous run with internal `0`/`inf` loop between `5` and `2`); checked: image (12x crop), decode (n/a - not solved), transcription (`diplomatic_rows.tsv` extracts internal `0` into `zero_blocks` leaving flanking non-zero runs `8763415` and `2` in `nonzero_digits`)
- `f. 34r` `H04` (`Nect` vs `Neet` vs `Vect`): read: Nect; checked: image (6x crop), decode (n/a - not solved), transcription (Pass A vs Pass B)
- `f. 34r` `I01-I02` (`F P Fg` / `P V 2 nei Lg`): read: F P Fg 3 2 V and P V 2 nei Lg 63; checked: image (6x crop), decode (n/a - not solved), transcription (Pass A vs Pass B)
- `f. 34v` Velloso certificate (`S.r Lute Gor de Maim` vs `Luiz Gordi`): read: S.r Lute Gor de Maim; checked: image (6x crop), decode (n/a - not solved), transcription (Pass A and Pass B agree)

## Follow-up (9 Dec 2026, impossiblebearclaw)

### 12x paleographic settlement (`F03`, `M06`, `MR03`)
- `F03` (`12x` crop of `pba-614_0068.jpg`): written continuously as `876341502 inf 863` with an internal `0`/`inf` loop between `5` and `2`; `diplomatic_rows.tsv` extracts that `0` into `zero_blocks` (`0 inf`) and records the flanking non-zero runs `8763415` and `2` in `nonzero_digits`, reconciling `transcription_v1.txt`, `diplomatic_rows.tsv`, and `token_streams.tsv` cleanly.
- `M06` and `MR03` (`12x` crops of `pba-614_0067.jpg`): confirm `J` is a graphic prefix mark and `+` is a cross separator in `M06`, and `001` in `MR03` sits inside the `Maim Reverso` block (not part of the 29-main-line `token_streams.tsv`).

### Complete `Maim` (`M01-M09`) <-> `Maim Reverso` (`MR01-MR07`) interleaved alignment
- `MR01` = odd lines `M01` + `M03` + `M05`: `E_bar 5 1 inf` <- `/ 2 5 1 0`; `361 Cong` <- `// 361 Cong`; `48 last lus` <- `int 48 tas 2 lui` (dropping infixed `2`).
- `MR02` = even lines `M02` (`Letra D (vide Maim)`) + `M04`: `8 9 00 cit 112 000` <- `) 8 9 cit 112`; `500 inf dant lus` <- `/ 51 dan Hus` (confirming `Hus` in `M04` is a copyist misreading of `t lus`).
- `MR03` = `M06` + `M09`: `97 Das 001 8 at inf 5` <- `J Das 97 + 8 at 5`; `( 8 ) non 6 R 00` <- `int 8 ) non 6 R 5 4`.
- `MR04` = `M08`: `Z 0 1 0 Seda 8 V 2 - 2 2 - 5 2` <- `/ 1 1 0 Sed 8 V`.
- `MR05-MR07` = exact margin-letter sequence `E D H Z X F G / A / C` of `M01-M09` (`M07` omitted from `MR01-MR04`).
- This internal parallel establishes three structural facts without altering `#1521` system unknowns: (a) right-hand catchwords (`Vt fiat`, `periculum`, etc.) are omitted when clauses serialize into `Maim Reverso`, (b) `00` / `000` / `inf` vary between parallel copies of the same clause (`M02`/`MR02`, `M04`/`MR02`), and (c) token order (`Das 97` <-> `97 Das`) and infixed digits (`tas 2 lui` <-> `last lus`) shift across parallel copies.

### Deterministic tokenization and reproducible synthetic controls (`token_streams.tsv`, `reproduce_controls.py`)
- `reproduce_controls.py` (portable relative `lang/` discovery, zero hardcoded Windows paths, dynamic full corpus alphabet including `j` and `y`: `pt-modern` 26 letters, `la-letters` 21 letters) deterministically derives `plain_149` (`149/89` = `1.67` tok/type), `decomposed_207` (`207/61` = `3.39` tok/type), `nz_digits_143` (`143/9`), and `nz_digits_train_84` (`84/9`) from `diplomatic_rows.tsv`.
- By pigeonhole principle, `K = 89` (`plain_149`) and `K = 61` (`decomposed_207`) exceed 1-to-1 single-letter cardinality (`26` PT / `21` LA).
- Seeded `20 PT + 20 LA` matched synthetic controls (`>= 80%` accuracy pass rate, mean/median/min/max, vs 20 shuffled negative controls):
  - `plain_149`: PT 1-to-1 `8/20` (`40%`, mean `0.571`, median `0.584`, max `1.000`, real `z = -1.55`); PT homophonic `K=89` `0/20` (mean `0.092`, underdetermined); LA 1-to-1 `7/20` (mean `0.473`, real `z = -3.01`), LA homophonic `0/20` (mean `0.076`).
  - `decomposed_207`: PT 1-to-1 `9/20` (`45%`, mean `0.657`, median `0.732`, max `1.000`, real `z = +0.74`); PT homophonic `K=61` `0/20` (mean `0.161`, underdetermined); LA 1-to-1 `13/20` (`65%`, mean `0.725`, median `0.988`, max `1.000`, real `z = +1.04`), LA homophonic `0/20` (mean `0.104`).
  - `nz_digits_143`: PT 1-to-1 `5/20` (`25%`, mean `0.489`, median `0.420`, real `z = +2.86`); LA 1-to-1 `8/20` (`40%`, mean `0.500`, real `z = +0.35`); 9-symbol compressed `0/20` (PT mean `0.131`, LA mean `0.098`, underdetermined).
  - Partial-power 1-to-1 controls make simple 1-to-1 substitution unlikely on these streams (not ruled out); homophonic (`K=89/61`) and 9-symbol compressed models remain underdetermined.

### `PBA. 614`, Pombalina (`PBA.`) Jesuit sweep, Catalogue `#2267` (`COD. 2356`), and clear-text clause references
- Full 443-folio `PBA. 614` `CONTEM` (`bib/catbnp/2069015`) and BNP Horizon `Pombalina + cifra` (`RESMAN`) list `PBA. 614` `ff. 33r-34v` as the sole `PBA.` cipher record; neighboring BND scans (`ff. 4r, 15r, 30, 35v-36r`) are clear French/Italian letters, and `pba-614_0065` immediately before `f. 33r` is a removal slip: `Foi retirado um documento / fl. 31-32`.
- Catalogue `#2267` (`BNP COD. 2356`, Vedor da Fazenda of Goa, 1745-49, bib `2103014`) is not digitised on BND (`needs-physical-access`) and is Crown fiscal correspondence rather than Jesuit orders.
- Clear-text clause references on `ff. 34r-34v` map to exact rows: `Letra D (vide Maim)` -> `M02` (`periculum`, frigate dispatch/cargo), `Letras I B (vide Goa)` -> `G01` (`Disponere`) and `G06` (`Profine`, immediate orders), `Letra E (vide Lx.a)` -> `L05` (`Ultimo`, Lisbon project, confirming `L05` margin `E`). All `6/6` right-hand `Vide Literam` pointers target external symbols absent from `ff. 33r-34v`.

## Review (9 Dec 2026, round 30, PR #1611)
- **Reproduced.** `python targets/silva1759/reproduce_controls.py --full` (39 s here) gives every figure in the follow-up exactly, and `token_streams.tsv` rebuilds from `diplomatic_rows.tsv` (`149/89`, `207/61`, `143/9`, `84/9`). The 207 / 61 stream of round 24 is now explained: multi-digit groups split into single digits plus the cover-word tokens.
- **What the controls show.** The 1-to-1 controls encipher Portuguese or Latin passages of the same length, which gives 18-22 cipher types, while the real streams have 89, 61 and 9 types. They are matched in length only. A 1-to-1 letter substitution of these streams is excluded by cardinality alone (89 and 61 types are too many for 21-26 letters, 9 too few), so the 1-to-1 pass rates (25-65%) carry no weight on this document. The cardinality-matched controls (homophonic `K = 89` / `61`, 9-symbol compressed) recover `0/20`: substitution tests here are underdetermined and give no negative result. The bijective search starts from the top-K corpus letters and can never assign a letter outside them, a small bias in favour of the controls. `nz_digits_143` scores above its own shuffles (PT `z = +2.86`), which shows the digit order is not random, not that it is language.
- **F03.** The transcription (`876341502`) and the TSV (`8763415` + `2`, the `0` moved to `zero_blocks`) agree under the TSV's convention of moving every zero into `zero_blocks` (as `500` in `MR02` becomes `5` + `00`). The convention splits one written group into two tokens in `plain_149`, so the `149/89` counts depend on it. The 12x crops are enlargements of the same native pixels as the 4x and 6x crops, read by an LLM; not checked here.
- **Maim / Maim Reverso.** The alignment checks against `diplomatic_rows.tsv` and is the first internal parallel on the target: clauses recur without their catchwords, with zeros and token order changed. It is recorded as an observation on an unreviewed LLM transcription. That `M04` `Hus` is a copyist's slip for `t lus` is one explanation; a misreading in the transcription is another. Two doubts added (`M06` `+` against `MR03` `001`; `MR04` leading `Z`).
- **Clause references.** `Letra D (vide Maim)` -> `M02`, `Letras I B (vide Goa)` -> `G01`, `G06`, `Letra E (vide Lx.a)` -> `L05` check against the margin letters. The glosses (frigate, immediate orders, Lisbon project) come from the clear sentences around each reference, not from the code rows. "All 6/6 `Vide Literam` pointers target external symbols" is not supported: `inf in 8` can point to margin `8` (`L02`, `L04`) and `O in G e tandem L` to margins `G` (`M07`) and `L` (`H01`).
- **Sibling sweep.** The 443-folio `CONTEM` sweep, the neighbouring scans and the removal slip are recorded as the contributor's report; the BND host is refused by this session's proxy, so none of it was seen here, and `frames.tsv` labels `pba-614_0066` `f. 32v`, which does not fit two removed folios ending at f. 32 (doubt added). The removed document at ff. 31-32 is a lead for the key or the covering letter, not a finding that the key was there.
- **Scripts.** `reproduce_controls.py --full` no longer writes `data/stage08_controls_repro.json` into the repository by default (it prints, or writes to `--out-json`). `verify_2261.py` no longer freezes the text of `NOTES.md` and `profile.json` or the system fields: those are maintainer-edited records, and the freeze would have blocked this review's status line. It keeps the hash check on the data files and the append-only check on `solution[:11]`; `NOTES.md` and `profile.json` are dropped from `SHA256SUMS.txt`.
- **Outcome:** not solved, attempt open. Not closed: the transcription has no second reader, and the `Maim` / `Maim Reverso` parallel is an internal lever not yet used.

## Follow-up (9 Dec 2026, post-#1623, impossiblebearclaw)

### Foliation settlement (`pba-614_0063` to `0073`) and `frames.tsv`
- Direct inspection of BND native scans `pba-614_0063.jpg` to `pba-614_0073.jpg` (recorded in `outcome.human_check` and `frames.tsv`) settles the foliation around `ff. 33r-34v`:
  - `0063`–`0064` (`1089x1320`, `1068x1311`): penciled `30` = `ff. 30r-30v`, French Austro-Russian/Ottoman manifesto (`fin de 1783`).
  - `0065`–`0066` (`765x437`, `766x443`): recto (`Foi retirado um documento / fl. 31-32`) and blank verso of the same blue-ruled archival removal slip (replacing the earlier mislabel `f. 32v` on `0066`).
  - `0067`–`0070`: penciled `33` = `ff. 33r-34v` (the coded Silva–Barredo letter).
  - `0071`–`0072` (`1174x1869`, `1164x1841`): penciled `35` = `ff. 35r-35v`, Italian letter from Fr. Giacinto di S.ta Teresa (Carmelite Vicar Provincial of Persia), `Suratte a 28 Gennaro 1760`.
  - `0073` (`1174x1814`): penciled `36` = `f. 36r`, French letter headed `a Maij [Mahe] ce 27. juin 1760`, addressed to `Monsieur le Comte de Ega Vice Roy de Goa` and signed `Louet` — directly identifying `S.r Lute Gor de Maim` in Velloso's `f. 34v` certificate as Governor Louet of Mahe (*Maim*).

### `Maim` <-> `Maim Reverso` transformation table and `27 == 27` digit parity
- Direct inspection of `pba-614_0067.jpg` confirms: (1) `M04`'s first glyph after `Z —` carries a horizontal top bar (`751`, unlike `/` in `M01`/`M08`) and a `t-l` ligature (`dant lus`) matching `MR02` (baseline `diplomatic_rows.tsv` tokenization is kept unchanged so `token_streams.tsv` stays reproducible); (2) `M06` `+` aligns with `MR03` `001`; (3) `MR04` opens with a clear capital `Z` (the margin letter of `M04`, parallel to `MR01` opening with `E_bar` from `M01`).
- Clause-by-clause transformation (`M01..M09` excluding `M07` -> `MR01..MR04`):
  - `MR01` (`7` non-zero digits) <- `M01` (`/` -> `E_bar`, drops `2`, `0` -> `inf`) + `M03` (`361 Cong` verbatim) + `M05` (`tas 2 lui` -> `last lus`, drops infixed `2`).
  - `MR02` (`6` digits) <- `M02` (inserts `00` and `000`) + `M04` (`/ 51` or `751` -> `500 inf`, drops `1` or `7,1`).
  - `MR03` (`7` digits counting `1` in `001`; `6` without) <- `M06` (`Das 97 +` -> `97 Das 001`, inserts `inf`) + `M09` (`int 8 ) non 6 R 5 4` -> `( 8 ) non 6 R 00`, drops `5 4`).
  - `MR04` (`2` head digits + `5` tail digits `2 — 2 2 — 5 2`) <- `M08` (`/ 1 1 0 Sed 8 V` -> `Z 0 1 0 Seda 8 V`, replaces first `1` with `0`, appends `2 2 2 5 2`).
- Digit parity: `M01..M09 \ {M07}` has `27` non-zero digits under baseline `/ 51` (sum `121`, mod 9 = `4`; `28` digits / sum `128` if `M04` = `751`). `MR01..MR03` + `MR04` head has `22` digits when `001`'s `1` is counted (`21` without), and `MR04`'s trailing `2 — 2 2 — 5 2` restores `22 + 5 = 27` (`26` without `001`'s `1`). However, the total digit sum (`120` vs `121`, mod 9 = `3` vs `4`) and multiset (difference `{1, 4}` in `Maim` vs `{2, 2}` in `Maim Reverso`) do not match identically, so the `27 == 27` parity is a count match rather than an exact checksum or multiset permutation.

### Internal `Vide Literam` and `Prova` pointer tests
- All 4 right-hand notes referencing symbols that occur on `ff. 33r-34v` were tested quantitatively against their target rows:
  - `F03` (`inf in 8 / Ludovicus - 142 / Prova`) vs `L02` (margin `8`, `893`, digit sum `20`, mod 9 = `2`), `L04` (margin `8.o`, `1 5 86521`, sum `28`, mod 9 = `1`), `L02+L04` (sum `48`, mod 9 = `3`), and `Franca` `F01-F03` (sum `98`, mod 9 = `8`): `0` exact or mod-9 matches to `142` (`142 % 9 = 7`).
  - `L05` (`B. in Lowas Civitatis / Prova`) vs `G06` (margin `B`, `3 9`, sum `12`, mod 9 = `3`), `I01` (margin `B`, `3 2 53`, sum `13`, mod 9 = `4`), and `Lx.a` `L01-L05` (sum `129`, mod 9 = `3`): `G06` and `Lx.a` share mod-9 = `3` (expected random `1/9`), with no exact sum/difference rule; `L01` right note `N. M S B J / O I` shares `5/6` letters with Goa's margins `I P M O N B`.
  - `H04` (`V. in anno ... 1757 / Et erit Ipsa Prova in O`) vs `G04` (margin `O`, `2 6 26`, sum `16`, mod 9 = `7`) and `Hispanha` `H01-H04` (sum `127`, mod 9 = `1`), `1757 % 9 = 2`: no match.
  - `I02` (`O in G e tandem L Prova eam / Dem 3`) vs `G04` (`O`, sum `16`), `M07` (`G`, sum `16`, shares `53` with `I01` and is the sole `Maim` row omitted from `MR01-MR04`), `H01` (`L`, sum `27`), chain `G04+M07+H01` (sum `59`, mod 9 = `5`, mod 3 = `2`), and `Inglaterra` `I01-I02` (sum `24`, mod 9 = `6`, mod 3 = `0`): no arithmetic, mod-9, or `Dem 3` rule.

### Full-alphabet bijective swap fix in `reproduce_controls.py`
- Updated `anneal_sub(..., bijective=True)` in `reproduce_controls.py` to swap across a full permutation of `corpus_alpha` (padding active types with inactive slots so any letter in the alphabet can swap in or out, removing the top-K restriction noted in round-30 review), while keeping `--full` printing JSON to stdout by default.
- Updated seeded `20 PT + 20 LA` control figures (`>= 80%` pass threshold):
  - `plain_149` (`149/89`): PT 1-to-1 `5/20` (mean `0.460`, median `0.336`, max `1.000`, real `z = -1.55`), PT homophonic `K=89` `0/20` (mean `0.092`); LA 1-to-1 `5/20` (mean `0.431`, real `z = -3.01`), LA homophonic `K=89` `0/20` (mean `0.076`).
  - `decomposed_207` (`207/61`): PT 1-to-1 `9/20` (mean `0.613`, median `0.766`, max `1.000`, real `z = +0.74`), PT homophonic `K=61` `0/20` (mean `0.161`); LA 1-to-1 `9/20` (mean `0.566`, median `0.507`, max `1.000`, real `z = +1.04`), LA homophonic `K=61` `0/20` (mean `0.104`).
  - `nz_digits_143` (`143/9`): PT 1-to-1 `4/20` (mean `0.485`, real `z = +2.86`), 9-symbol compressed `0/20` (mean `0.131`); LA 1-to-1 `6/20` (mean `0.405`, real `z = +0.35`), 9-symbol compressed `0/20` (mean `0.098`).
  - All cardinality-matched substitution tests (`K=89`, `K=61`, `9-symbol`) remain **underdetermined** (`0/20` recovery), giving no negative result.

## Review (9 Dec 2026, round 32, PR #1637)
- **Reproduced.** `verify_2261.py` passes; `reproduce_controls.py --verify` passes; `reproduce_controls.py --full` (30 s
  here) gives every figure of the follow-up exactly (e.g. `plain_149` PT 1-to-1 5/20, mean 0.460; `decomposed_207` LA
  9/20, mean 0.566; homophonic `K = 89/61` and 9-symbol 0/20). The bijective change is correct: the key now runs over the
  whole corpus alphabet with unused slots, a swap always moves at least one active type, and the returned key is
  restricted to the stream's types. As expected it lowers the length-only 1-to-1 pass rates a little (8/20 to 5/20 on
  `plain_149` PT); the cardinality-matched controls stay at 0/20, so substitution tests remain underdetermined and there
  is still no negative result.
- **Foliation.** The relabelling of `pba-614_0065`/`0066` as the recto and blank verso of one removal slip for ff. 31-32
  fits the slip's text and removes the round-30 doubt about `f. 32v`. `frames.tsv` now lists `0063`-`0073` with sizes and
  hashes. Not seen here: the BND host is refused by this session's network proxy, so the frames, the slip and f. 36r are
  the contributor's report (a proxy refusal is not an outside blocker; the second-reader gap stays open, not blocked).
- **Louet.** Reading `S.r Lute Gor de Maim` as Louet, Governor of Mahé, from the French letter on f. 36r (`a Maij ce 27.
  juin 1760`, to the Conde da Ega, signed `Louet`) is a good identification and replaces the catalogue's "Luiz Gordi" at
  Mahim; it is the contributor's reading of a frame not seen here, and Louet's office was not checked in a reference work.
- **human_check.** The record says the contributor looked at the scans. A `human_check` is a person's comparison of a
  passage with the image without AI help; whether that holds here is not stated (the transcription itself is Gemini's).
  The record is kept with that caveat in its note; it is not a second reader of the transcription and does not close
  that gap.
- **Maim / Maim Reverso parity.** The `27 == 27` count rests on three choices made after looking: `M07` left out, the `1`
  of `001` counted, and `/ 51` rather than `751` in `M04` (with `751` it is 28). The sums (121 against 120) and the
  digit multisets differ. It is a count match with several free choices, not evidence of a rule; the contributor says as
  much. `M04` `751` / `dant lus` is a visual alternative to the baseline row and stays a doubt.
- **Vide Literam / Prova tests.** The four internal pointers were tested for sum, difference and mod-9 rules against the
  rows they can point to; none holds. With so many candidate rows and moduli a chance hit is likely (`G06` and `Lx.a`
  share mod 9 = 3), so this is a recorded negative without a control, not a ruling-out.
- **Outcome:** not solved, attempt open; `Status: in progress` kept. Open: an independent reader of the transcription,
  the key or covering letter (the removed ff. 31-32, `COD. 10566//3`), and a use of the `Maim` / `Maim Reverso` parallel
  that goes beyond counts.

