# Prior-art search — `kopp1920no717` (SALAMBO Key 68: catalogues 6634 and 6637)

Targets:
- **Catalogue 6634**: Berlin to Chicherin (Moscow), Funkspruch no. 717 of 10 December 1920 (relayed 11/12; catalogue date 12 Dec), indicator `68752` (752 cells), CAW-WBH NDWP Division II, `I.301.8.660`, part 5, PDF pp. 90–91 (Toruń 57/3, fol. 651).
- **Catalogue 6637**: Berlin to Chicherin (Moscow, for Lezhava), Funkspruch no. 696 of 9 December 1920 (relayed 10/12), indicator `68226` (226 cells), CAW-WBH NDWP Division II, `I.301.8.660`, part 5, PDF p. 98 middle (Toruń 5063, fol. 658).

## Sources searched (2026-12-27 and 2026-12-28)

| Source | Query / check | Result |
|---|---|---|
| Cyphersolver repository (`upstream/main` `6c8abc958b`, all key, order, replay, and notes files) | Extracted 315 unique permutations (24 of width 24; 154 of widths 25–45) and compared Key 68 against every width-24 permutation across all 8 dihedral/inverse orientations × 24 rotations × 24 value shifts (4,608 symmetries per key) and all wider-key projections; searched for `6634`, `6637`, `68752`, `68226`, `Key 68` | **0 matches** to Key 68 (maximum accidental position overlap 7/24; maximum directed adjacency 6/23; maximum wider projection 4/23). Preceding wire `targets/kopp1920ind95766` (cat. 12115, no. 716, Key 95, width 21, #3759) explicitly notes that `68752` below it was not looked at. |
| Cyphersolver open catalogue and `research/` sweep notes (`wbh_a`, `wbh_d`, `wbh660_05`) | Searched for `6634`, `6637`, `68752`, `68226` | Both `6634` and `6637` listed as `open` with no prior transcription or decipherment; `wbh_a` transcripts `r45`/`r46` explicitly note `68752` on p. 91 was "not transcribed". |
| CAW-WBH `I.301.8.660/5` scans (pp. 76–140) | Inspected pages around pp. 90–91 and p. 98 | No contemporary Polish Cipher Bureau decipherment or key sheet survives on or beside either wire. |
| *Dokumenty vneshnei politiki SSSR* (`DVP SSSR`, Vols. II & III, Moscow 1958–1959, full OCR texts) | Searched dates `9–12 декабря 1920`, dispatches `717` / `696`, names `Эйдук`, `Телеки`, `Карольи`, `Нансен`, `Лежава`, `Соломон`, and decoded phrases (`профессору Нансену`, `крайними репрессиями`, `наличность кассы`) | **0 hits** for either telegram text. Related published notes establish context only: Vol. II Doc. 357 (pp. 539–541), Vol. III Docs. 41 (pp. 89–90), 55 (pp. 117–118), 164 (pp. 310–311), 174 (pp. 325–326), 241 (pp. 439–440), 265 (pp. 476–477), and endnote 22 (pp. 666–667). |
| Google Books volume feed (`https://www.google.com/books/feeds/volumes`, sequential queries, 2026-12-28) | `"среди этих десяти человек" "племянник"`, `"профессору Нансену" "венгерского правительства"`, `"крайними репрессиями" "венгерским народным комиссарам"`, `"возвратились мои агенты" "Восточной Пруссии"`, `"немедленно выеду в Москву" "Эйдук"`, `"Лежаве" "Соломону" "миллионов марок"`, `"наличность кассы" "Копп"`, `"Копп" "717" "декабря 1920"`, `"Копп" "696" "декабря 1920"`, `"Эйдук" "Телеки" "Кароли" 1920`, `"Nowik" "717" "Kopp"`, `"salambo" "68752" OR "10484" OR "68226"` | All HTTP 200; **0 exact matches** to either dispatch. |
| Polish print index (`PRINT_INDEX.tsv`), DECODE, Cryptiana (Tomokiyo), `ww1ciphers.com` (its Soviet lists, 1919–1922, opened again in review on 28 December 2026: no reading of this radiogram in the list of transposition messages), Zenodo, GitHub, public web searches | Checked for `6634`, `6637`, `68752`, `68226`, and decoded Russian phrases | No prior decipherment, key, or printed text located. |

## Unchecked archives (why `prior_solution.exists` stays `"unknown"`)

- UK National Archives `HW 12` (GC&CS diplomatic decrypts, December 1920) — offline, not digitized.
- Moscow archives (AVP RF / RGASPI outgoing or received file copies of Berlin nos. 696 and 717) — offline, unchecked.
- Unindexed print volumes (Polish and Russian archival monographs not full-text indexed online).
