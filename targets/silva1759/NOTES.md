# Manuel da Silva SJ to Pedro Barredo SJ, coded letter of orders, certified copy, Tellicherry 1759 (BNP PBA. 614, ff. 33r-34v)

Status: in progress. Attempted, not broken: full four-page diplomatic transcription (`ff. 33r-34v`), seven-section code-route tests, Bernardo de Angelis (RAH) and BNP COD. 10566//3 comparisons, and matched synthetic positive controls contributed by impossiblebearclaw (8 Dec 2026, follow-up to issue #1493 and round-23 review).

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
  - **Standard 1-to-1 monoalphabetic substitution:** At `N_full = 143`, Portuguese synthetic controls reach `64.4%` mean char accuracy (max `100.0%`; at `N_tokens = 207`, `60.1%` mean, max `100.0%`), proving solver recovery power; real `ff. 33r-34v` streams fail to separate (`z = +1.83` at 143, `+2.15` at 207). Standard monoalphabetic Portuguese substitution is ruled out with proven synthetic recovery power (Latin monoalphabetic shows partial power: `29.3%` mean, max `98.6%` at 143; real `z = -5.14`). At `N_train = 84`, power is marginal (`32.7%` PT, `21.1%` LA).
  - **9-symbol compressed monoalphabetic (`1..9`):** Synthetic mean char accuracy is `12.4%-14.6%` (PT) and `9.3%-14.3%` (LA) at `N = 84` and `143` -> **underdetermined** (annealer lacks recovery power).
  - **Matched-cardinality homophonic (`K = 61` at `N_tokens = 207`):** Synthetic mean char accuracy is `12.9%` (PT) and `7.7%` (LA) -> **underdetermined** (`3.4` tokens/type, below unicity).

## Recorded authenticity hypotheses (open, not settled)
- Issue #1493 raised three hypotheses for future archival check: (1) Goa Jesuits were confined from 26 Sept 1759, before the 2 Dec 1759 Tellicherry certificate (though an enclosed letter could predate the arrests); (2) Portuguese India was split into Goa and Malabar provinces after 1601 (though "Província da Índia" appears in the BNP catalogue); (3) clear references to Pombal's circle (`Cunhado de Seb.m Joze`), `Monita`, and `D. J. 5. Rex` appear alongside the cipher. Following round-23 review, these remain unverified hypotheses and the target is kept open as `not read` / `not solved`.

## Remaining gaps
- External codebook / nomenclator key for the 29 indexed clauses - blocker: no-key-material; no key in PBA. 614, de Angelis (Marino 2023) does not match, and Monita Secreta (#59382) has 0 incipit hits
- BNP COD. 10566//3 (Faro college 1759 *Cifra de Nomes antigos*) - blocker: needs-physical-access; confirmed in BNP Horizon catalogue, not digitised on BND

## Escalation
- [ ] siblings: other cipher items in PBA. 614 and the Pombalina Jesuit papers not opened
- [x] clear-pages: full clear framing text on ff. 33r, 34r, 34v transcribed; confirms clause indexing (`Letra D (vide Maim)`, `Letras I B (vide Goa)`, `Letra E (vide Lx.a)`)
- [x] known-keys: Bernardo de Angelis RAH key compared via Marino (2023) (no match); BNP COD. 10566//3 checked in BNP Horizon/BND (not digitised, needs-physical-access)
- [x] print: Monita Secreta (Project Gutenberg #59382), Marino (2023), and Jesuit catalogues searched (no match)
- [x] key-rebuild: full 7-section catchword-as-plaintext tests and matched synthetic positive controls run (monoalphabetic Portuguese ruled out at N=143/207; 9-symbol compressed and 61-type homophonic underdetermined)
- [x] retry: dual-pass (Pass A forward, Pass B reverse) + 6x reconciliation completed across all four pages

## Transcription doubts
- `f. 33r` l. 4 (`Sanctos` vs `Secretos`): read: Sanctos; checked: image (6x crop), decode (n/a - not solved), transcription (Pass A and Pass B agree)
- `f. 33r` `M04` (`/ 51` vs `751`, `dan Hus` vs `dant lus`): read: / 51 dan Hus; checked: image (4x crop), decode (n/a - not solved), transcription (Pass A, Pass B, and MR02 parallel)
- `f. 33v` `GR01` (`97932` vs `97952`): read: 97932; checked: image (4x crop), decode (n/a - not solved), transcription (Pass A and Pass B agree)
- `f. 33v` `L03` (`D. J. 5. Rex` vs `D. F. 5. Rex` vs `D. F. 3. Rex`): read: D. J. 5. Rex; checked: image (4x crop), decode (n/a - not solved), transcription (Pass A vs Pass B)
- `f. 33v` `L_right` (`Lowas Civitatis` vs `Loxas`/`Locas`): read: Lowas Civitatis; checked: image (4x crop), decode (n/a - not solved), transcription (Pass A and Pass B agree)
- `f. 33v` `F02` (`Factum fuit` vs `Fretum fuit`): read: Factum fuit; checked: image (6x crop), decode (n/a - not solved), transcription (Pass A vs Pass B)
- `f. 34r` `H04` (`Nect` vs `Neet` vs `Vect`): read: Nect; checked: image (6x crop), decode (n/a - not solved), transcription (Pass A vs Pass B)
- `f. 34r` `I01-I02` (`F P Fg` / `P V 2 nei Lg`): read: F P Fg 3 2 V and P V 2 nei Lg 63; checked: image (6x crop), decode (n/a - not solved), transcription (Pass A vs Pass B)
- `f. 34v` Velloso certificate (`S.r Lute Gor de Maim` vs `Luiz Gordi`): read: S.r Lute Gor de Maim; checked: image (6x crop), decode (n/a - not solved), transcription (Pass A and Pass B agree)
