This folder holds a key of Andrea de Burgo's cipher. If you want to be a blind reader or the mapper for issue #1811, stop here.

# Andrea de Burgo's cipher of 1513–1515 (HHStA, RK Maximiliana)

Status: read in part. Using the archival syllabary key sheet `HHStA RK Maximiliana 44-4-89`, fol. 385r (`key_fol385r.tsv`), the unglossed closing cipher passage of `32-2-6`, view 16 (Milan, 2 August 1514) gives:
- **69 of 102 cipher words (67.6%; 33 holes)** both strictly unchanged from Brice Dudout's unmodified 27 December 2026 blind copy (`transcription/32-2-6_view16.txt`) and unmarked — adopted as the conservative primary `fraction_read` / `read_share` in `profile.json`;
- **78 of 102 cipher words (76.5%; 24 holes)** if the 9 words where the 27 December blind copy wrote verbatim visual `?(...)` shape descriptions for unlisted `fol. 385r` signs (`aliquorum`, `curabant`, `defuerunt`, `quesiuerunt`, `quod`, `se`, `Paulus`, `sententia`, `confusione`) are accepted;
- **95 of 102 cipher words exact (93.1%; 7 strict holes)** in the key-open reconciled transcription (`transcription/32-2-6_view16_fol385r.txt`, 97 of 102 = 95.1% with two 1-letter scribe/key-table marks `Co[l]omnam` and `pr[a]ticam`, 100 of 102 = 98.0% with all five marked words; 368 of 376 cipher tokens mapped, 97.9%).

`29-3-19` (view 4, 10 lines) stays `decoded, not read` as left by Brice Dudout on 27 December 2026.

Readers who take part in the blind run on `32-1-4` (registry issue #1811) should not open this folder first: it holds values for the same cipher.

## Archival Key Sheet (`HHStA RK Maximiliana 44-4-89`, fol. 385r)

Earlier work on Andrea de Burgo's 1510–1515 cipher (`targets/maximiliana1510/key_deburgo.md`, October 2026; `targets/deburgo1513/key.tsv`, 27 December 2026, Brice Dudout) treated the system as a homophonic letter substitution in which vowels were freely omitted.

On 29 December 2026, an archival key sheet for Andrea de Burgo was located in the same Vienna archive series:
- **Shelfmark:** Österreichisches Staatsarchiv, Haus-, Hof- und Staatsarchiv (HHStA), Reichskanzlei, Maximiliana 44-4-89, **fol. 385r** (`https://www.archivinformationssystem.at/detail.aspx?ID=1814312`, scan 01).
- **Heading on fol. 385r** (19th-century archival hand, reconstructed from a deciphered dispatch): *"Schlüssel zu den Chiffren im Briefe des Andrea del Burgo an Bischof von Gurk Matthäus Lang 1513 November 25."*
- **Structure revealed by fol. 385r (156 entries across 5 columns):** The cipher is a **full CV-syllabary** (`ba/be/bi/bo/bu`, `ca/ce/ci/co/cu`, `da/de/di/do/du`, `fe/fi/fo/fu/fac`, `ha/he/hi/hu`, `la/le/li/lo/lu`, `ma/me/mi/mo/mu`, `na/ne/ni/no/nu`, `pa/pe/pi/po/pu/per/pre/pri`, `ra/re/ri/ro/ru`, `sa/se/si/so/su/sce/sci/sta/ste/sti/sto/stu/stra/stru`, `ta/te/ti/to/tu/ter/tra/tre/tri/tur`, `ud/um`) plus single-letter homophones, doubled-consonant signs (`cc, dd, ff, ll, nn, rr, ss, tt`), nulls (`nichts`: `opo`, `bb`, `z`, `tt`, `solus`, `mille`), and nomenclator signs and cover words (`⊞ = pro`, `q̈₃ = Caesar`, `It = Galli`, `sss = oratores`, `alpha = Helvetii`, `fnd = reverendissima dominatio vestra`, `PH = orator`, `equum = Francie`, `ṽ = rex Arragonum`, `subtiliter = Galli (?)`, `galli = pax (?)`, `vet = cardinalis`, `12 = hoc`, `cesar = Roma`).
- What previously looked like five or six homophones per consonant in `key.tsv` are in fact the consonant alone plus its five CV syllables (`+ = b`, `o' = ba`, `Δ = be`, `φ = bi`, `3 = bo`, `θ = bu`; `c = da`, `r = de`, `s = di`, `t = do`, `x = du`, `+o = d`).
- `key_fol385r.tsv` (163 rows) maps **157** `fol. 385r` rows (covering all 156 entries on fol. 385r — including `l`, attested on fol. 385r col. 1 row 18 as `cri` and in `33-2-29` as `cre`, and splitting col. 3 row 12 into `hb`/`hz` — onto `LEGEND2` shape labels while separating shape pairs that `LEGEND2` had merged: `Xlo = lo` vs `x = du`, `threeplus = hu` vs `three = bo`, `psi_tra = tra` vs `psi = tu`, `qo = ti` vs `oto = sci`, `bu_sign = bu` vs `theta = l`, plus `fu_sign = fu` and `tur_sign = tur`), alongside **6** externally attested signs from the contemporary clear copies of `33-2-29` and `32-2-6` view 15 already in this folder (`ttw = ru`, `cbars = ss`, `wbar = u`, `qm = rum`, `qflag = quod`, `lozenge = matrimonium`). Zero signs are fitted from the target passage `32-2-6` view 16; the two unlisted signs on view 16 (`?(st)` on L10 and `?(13)` on L12) stay honestly open.

## Documents

| Item | AIS ID | Date and route | Use here |
|---|---|---|---|
| `44-4-89`, fol. 385r | 1814312 | 19th-century archival key sheet for Andrea de Burgo to Matthäus Lang (25 Nov 1513) | Archival key source (`key_fol385r.tsv`) |
| `33-2-29` | 4628612 | Brussels, Jan 1515; Andrea de Burgo -> Maximilian I (clear copy on views 13–21) | Original key source (`key.tsv`, 27 Dec 2026) and held-out Test 1 |
| `32-2-6`, view 16 | 4622394 | Milan, 2 Aug 1514; Andrea de Burgo -> Maximilian I (clear extract stops at view 15; view 16 unglossed) | Held-out Test 2 (view 15); **view 16 deciphered (`reading_32-2-6_view16.md`, `translation_32-2-6_view16.md`)** |
| `29-3-19`, view 4 | 4602080 | Milan, 14 Jul 1513; Andrea de Burgo -> [Matthäus Lang] (10 lines copied blind 27 Dec 2026; faint glosses on views 9–12) | Retained as `decoded, not read` (Brice Dudout's frozen files untouched) |
| `32-2-20` | 4622408 | 1514; cipher with clear text on neighbouring views | Not worked on |

## Decipherment of `32-2-6`, view 16 (Milan, 2 August 1514)

The unglossed closing cipher passage of `32-2-6` (view 16, 15 lines, immediately following the clear Latin paragraph *"Pecunia stipendij exercitus Cremensis ... tota reperta fuit contra omnem spem"*) is decoded mechanically by `scripts/decode_fol385r.py` from `transcription/32-2-6_view16_fol385r.txt`. Every difference from Brice Dudout's 27 December 2026 blind copy (`transcription/32-2-6_view16.txt`) is logged in `transcription/32-2-6_view16_diff.tsv` (331 of 376 cipher tokens identical; 45 non-clear cipher token diffs across 43 logged rows, plus the clear-text merge `ct /maximus/` -> `/et maxime/`).

- **Content:** Immediately after reporting that August pay for the army besieging Crema had been raised from the private funds of the Milanese conservators and finance deputies, de Burgo reports that certain people tried to disrupt (`curabant illam expeditionem turbare`) and impede the expedition, disregarding word that the Emperor's councillor *d. Gaspar Interer* [Kaspar Winzerer?], together with `[...olomeo]` of Villachiara and *d. Prospero Colonna*, had taken up a secret negotiation (*praticam inituri*) with *d. Renzo [da Ceri]*, Venetian commander in Crema, who rebuffed them by refusing a safe-conduct on the suspicion that the Emperor meant to keep Crema for himself rather than hand it over to the Duke of Milan. Once clarified, especially by the latest letters of *Paulus de Laude*, affairs turned out well (*ex sententia Ma. V. res bene et ex uoto successit*), to the confusion of the "evil spirits" (*malorum spirituum*) who wanted the Emperor's standard removed so they themselves could seize the Duchy of Milan (*ut ipsi possent occupare hunc statum*).
- **Word counts (`scripts/count.py`) and blind second copy (`transcription/32-2-6_view16_blind2.txt`):**
  - **69 of 102 cipher words (67.6%; 33 holes)** are both strictly unchanged from the unmodified 27 December 2026 blind copy (`transcription/32-2-6_view16.txt`) and unmarked in `reading_32-2-6_view16.md`.
  - **78 of 102 cipher words (76.5%; 24 holes)** if the 9 words whose only diff is a verbatim visual `?(...)` description in the 27 December blind copy (`aliquorum`, `curabant`, `defuerunt`, `quesiuerunt`, `quod`, `se`, `Paulus`, `sententia`, `confusione`) are counted as read.
  - **95 of 102 cipher words (93.1%; 7 strict holes)** in the key-open reconciled copy (`transcription/32-2-6_view16_fol385r.txt`; 97/102 = 95.1% with two 1-letter marks `Co[l]omnam` and `pr[a]ticam`, 100/102 = 98.0% with all five marked words; 368/376 cipher tokens mapped, 97.9%).
  - On 29 December 2026, a fresh keyless blind second copy (`transcription/32-2-6_view16_blind2.txt`) was made by a read-only agent given only three cropped grayscale strips of AIS scan 16 (`SIZE=200`) and a pure text-only visual shape legend (no key, no plaintext, no worked examples of the scribe's hand). It independently confirmed `qm` (`aliquorum`, `malorum`), `qflag` (`quod`), `X8` (`uoluisset`, `Paulus`), `dt2` (`uoluisset`, `successit`, `possent`), `o7` (`se`), `boxplus` (`Prosperum`), and `adag` (`uilla`). However, it did **not** independently confirm the finer key-open re-reads (`qo` vs `q=` in `impedire`, `c`/`e` vs `C:` in `Crema`/`Cremam`, `sl` vs `beta` in `uoto`, `three` vs `threeplus` in `hunc`, `x` vs `Xlo` in `loco`/`malorum`, `ob` vs `ib` in `inituri`/`intellecta`/`ipsi`, `four` in `Laude`, `tur_sign` in `turbare`, or final `b6` in `Prosperum`). Because those fine distinctions are not reliably separable without the key on the `SIZE=200` scan, **`69 of 102 (67.6%)`** is recorded as the primary conservative `fraction_read` / `read_share` in `profile.json`, alongside `78/102 (76.5%)` and `95/102 (93.1%)`.

## Tests and verification

### Pre-registered tests of 27 December 2026 (`key_v1.tsv`, `key_v2.tsv`, `key.tsv`, Brice Dudout)

Each criterion was written and hashed before its measure, on a local machine and without an outside timestamp. Pass meant a score of at least 0.85 and at least 0.30 above the best of 200 shuffled keys (and `z >= 5` for Test A). The score is the share of decoded letters that match the clear text in one alignment.

| Test | Page | Result | Best shuffled key | Verdict |
|---|---|---|---|---|
| 1 | `33-2-29` view 5, 14 lines, same letter as the key | 0.912 (387 letters) | 0.540 | **pass** |
| 2 | `32-2-6` view 15, 20 lines, another letter, August 1514 | 0.834 (511 letters) | 0.546 | **fail**, just under both limits |
| A | `29-3-19` view 4, 10 lines, letter pairs only, no clear text | -2.875 per letter, z 3.2 | -2.949 | **fail**: above all 200 shuffled keys, but z 5 was required |

- In all three tests the signs were copied by an agent that had neither the key nor the clear text.
- With the second copy of the clear text, Test 1 gives 0.920 (run later, not the registered result).
- `key.tsv` changes one value and adds seven after the tests; on the page of Test 2 it gives 0.835 (not a test: that page taught the seven), indicating the limit there is mainly the blind copy of the signs.
- Departure from the 27 December protocol: it said `29-3-19` would be read only if Test A passed. It was inspected anyway because the notes of the time agree with the key in many places; for this reason `draft_words.md` remains a list of proposals, not a reading.

### Checks on the archival syllabary key (`key_fol385r.tsv`, 29 December 2026)

1. **Held-out clear-text tests on Brice Dudout's unmodified 27 December 2026 blind transcriptions (same 0.85 / +0.30 pass bar):**
   - **Test 1 (`33-2-29` view 5 vs clear copy):** `key_fol385r.tsv` scores **0.9199 on 537 decoded letters** (best of 200 shuffled keys `0.5947`, margin `+0.3252`; **pass**).
   - **Test 2 (`32-2-6` view 15 vs clear extract):** On the unmodified 27 December blind copy, `key_fol385r.tsv` scores **0.8069 on 725 decoded letters** (best of 200 shuffled keys `0.5974`, margin `+0.2095`; **fail**, below both the `0.85` bar and the `+0.30` margin). Part of the drop reflects `LEGEND2` label merges in the 27 December copy (`Xlo = lo` with `x = du`, `psi_tra = tra` with `psi = tu`, `ib = i` with `ob = po`, and `o7/9 = se` with `nine = com`), plus genuine blind-copy errors on that page.
2. **Statistical validation (`docs/_validate.py`, model `la-letters`):** `validation.tsv` covers `32-2-6` view 16 (`32-2-6_view16_fol385r.txt`): 368 read tokens (8 unread), 81 types (4.54 tokens/type), 523 letters, **0.0% polyphony**; reading `-2.156` vs random keys `-4.523` (`z = 7.9, p = 0.005`, n = 200) and shuffled refit `-2.607` (`z = 6.7`, n = 6); power `-2.473`. **Verdict: `pass`.**
3. **Key replay (`docs/_replay.py deburgo1513 --check`):** Reproduces all 15 lines of `32-2-6` view 16 (`transcription/32-2-6_view16_fol385r.txt` -> `reading_32-2-6_view16.md`) with **0 silent and 0 dropped differences (0.0% unmarked)** (`replay.tsv`, `replay.json`).
4. **Prior work preserved (27 December 2026, Brice Dudout):** All 27 of Brice Dudout's frozen files in `MANIFEST.sha256` (`key.tsv`, `decode.py`, `decryption.txt`, `decryption_frozen_key.txt`, `draft_words.md`, `tests/`, `clear/`, `transcription/*.txt`) are kept byte-identical.

## Transcription doubts

- `?(fold)`, `?(faded)`, `8` (for `8-`), `~~`, `ox`, `?(st)`, `?(13)` (`32-2-6` view 16, L1, L5, L6, L10, L12) - read: `[..]n[..]dia`, `ce[..]tmoolomeo`, `Co[l]omnam`, `acce[p]erunt`, `pr[a]ticam`, `i[st]a`, `[scri]psit` (all 7 counted as strict holes); checked: image, decode, transcription; direct check of AIS scan 16 (`SIZE=200`) and diff against Brice Dudout's 27 Dec 2026 blind copy (`transcription/32-2-6_view16_diff.tsv`) confirm a horizontal fold crease at L1, faded ink at L5, an omitted crossbar on `8-` (`o` for `lu`) and a manuscript strikeout `~~` at L6, `ox = pri` for `pra` at L6, and two unlisted signs `?(st)` (L10) and `?(13)` (L12).
- 26 further unmarked words on `32-2-6` view 16 (9 touched only by verbatim `?(...)` descriptions in the 27 Dec blind copy; 17 touched by `LEGEND2` splits or single-symbol re-reads) - read: as in `reading_32-2-6_view16.md`, but excluded from the primary blind-copy count (`69 of 102 = 67.6%`, or `78 of 102 = 76.5%` accepting verbatim `?(...)` descriptions) because the second keyless blind copy (`transcription/32-2-6_view16_blind2.txt`) did not independently confirm the finer stroke distinctions (`qo/q=`, `c/C:`, `sl/beta`, `three/threeplus`, `x/Xlo`, `ob/ib`, `Laude`, `turbare`, `Prosperum` end); checked: image, two blind copies, decode.

## Remaining gaps

- `32-2-6` view 16, 26 words changed from the 27 December blind copy (17 relabellings/splits + 9 verbatim `?(...)` descriptions) - blocker: illegible / needs-better-images; on the `SIZE=200` scan (`1180 x 1488` px), fine pairs such as `c`/`C:`, `x`/`Xlo`, `three`/`threeplus`, `ob`/`ib`, `sl`/`beta`, and `qo`/`q=` were not reliably separated blind; higher-resolution Vienna scans and a trained visual-exemplar blind copy would settle them.
- `32-2-6` view 16, L1 `[..]n[..]dia` and L5 `ce[..]tmoolomeo` - blocker: illegible; horizontal fold crease (L1) and faded ink (L5); higher-resolution or raking-light imaging of the Vienna leaf would settle both.
- `32-2-6` view 16, L6 `acce[p]erunt` - blocker: illegible; writer's own strikeout on the leaf.
- `32-2-6` view 16, L6 `Co[l]omnam` and `pr[a]ticam` - blocker: open-codes; omitted crossbar on `8-` (scribal slip) and `ox = pri` used for `pra` (no `pra` row on fol. 385r); both kept honestly marked and counted as strict holes.
- `32-2-6` view 16, L10 `?(st)` (`i[st]a`) and L12 `?(13)` (`[scri]psit`) - blocker: open-codes; neither sign appears on fol. 385r; a glossed occurrence in another de Burgo dispatch would settle them.
- `29-3-19`, all cipher passages - blocker: illegible; stains and ink from the other side; the signs need two blind copies from better images.

## Escalation

- [x] siblings: Checked neighbouring Vienna Maximiliana dispatches of Andrea de Burgo (`33-2-29`, `32-2-6`, `29-3-19`) and located the archival syllabary key sheet in the same series (`HHStA RK Maximiliana 44-4-89`, fol. 385r, AIS ID `1814312`).
- [x] clear-pages: Checked all clear leaves and clear extracts in `33-2-29` (views 13–21 clear copy), `32-2-6` (views 6–10 clear extract stops before view 16), and `29-3-19` (faint partial glosses on views 9–12).
- [x] known-keys: Checked against `targets/maximiliana1510/key_deburgo.md`, Brice Dudout's `key.tsv` (27 Dec 2026), and the archival key sheet `HHStA RK Maximiliana 44-4-89` fol. 385r (`key_fol385r.tsv`).
- [x] print: Searched catalogues and printed editions (27 and 29 Dec 2026; DECODE not consulted); no earlier reading found for `32-2-6` view 16 or `29-3-19`.
- [x] key-rebuild: Full archival syllabary key `key_fol385r.tsv` (163 rows) transcribed from fol. 385r and clear copies of `33-2-29` and `32-2-6` view 15; two unlisted view 16 signs (`?(st)`, `?(13)`) remain honestly open pending external glossed attestation.
- [x] retry: Checked every sign of `32-2-6` view 16 against AIS scan 16 (`SIZE=200`), logged all 43 diff rows from Brice Dudout's 27 Dec 2026 blind copy in `transcription/32-2-6_view16_diff.tsv`, and made a fresh keyless blind second copy (`transcription/32-2-6_view16_blind2.txt`), adopting the conservative blind-unchanged count (`69 of 102 = 67.6%`) as the primary figure.

## Who read it before

- **19th-century HHStA archivist:** Reconstructed the syllabary key sheet in `AT-OeStA/HHStA RK Maximiliana 44-4-89`, fol. 385r, from Andrea de Burgo's letter of 25 November 1513 to Matthäus Lang.
- **Brice Dudout (27 December 2026):** First work on `33-2-29`, `32-2-6`, and `29-3-19` in this repository (`targets/deburgo1513/`), blind transcriptions, consonant-only key (`key.tsv`), pre-registered tests, and draft word proposals (`draft_words.md`).
- **No earlier reading found** for `32-2-6` view 16 or `29-3-19` in the catalogues and editions searched (27 and 29 December 2026; DECODE not consulted).

## Provenance

- Images: Österreichisches Staatsarchiv, Haus-, Hof- und Staatsarchiv (HHStA), Vienna, public AIS viewer (`archivinformationssystem.at`, IDs `1814312`, `4622394`, `4602080`, `4628612`); no archive images are committed here.
- Archival key transcription (`key_fol385r.tsv`), image-checked and second blind transcriptions of `32-2-6` view 16 (`transcription/32-2-6_view16_fol385r.txt`, `transcription/32-2-6_view16_diff.tsv`, `transcription/32-2-6_view16_blind2.txt`), mechanical decoder (`scripts/decode_fol385r.py`), counter (`scripts/count.py`), reading, translation, replay, and validation: AI agents for Andrew Beling, 29 December 2026, building on Brice Dudout's 27 December 2026 foundation. No person has checked the new work against the images.
