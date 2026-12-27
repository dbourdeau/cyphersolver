# capponi1486: Piero Capponi to Lorenzo de' Medici, League camp, 22 June 1486 (ASF MAP XLIII doc. 8; catalogue 2554)

Status: read in part (complete 4-page letter transcribed and decoded: all 79 cipher lines + 10 clear lines, 4,981 cipher tokens; 1,055 of about 1,161 cipher words stand as written = 90.9%; `pos_031` reaches 95.7% strict `read`, while `pos_030` 88.2%, `pos_032` 92.8%, and show-through-heavy `pos_033` 71.8% remain `read in part`).
Originally filed 10 Dec 2026 from PR #1715 / #1733 by Viktor Kvant (@Precatio) covering 13 lines (143/179 = 79.9%); expanded 26 Dec 2026 to all four pages using ASF Gabbrielli vol. 1 Key 21 (`gabbrielli_58-25`) and two additional doc. 13 gloss attestations.

## Document

Archivio di Stato di Firenze, Mediceo avanti il Principato, filza XLIII, doc. 8 (cc. 18r–19v; image positions 30–33 on the ASF MAP viewer, id 56217): Piero Capponi, Florentine *commissario generale* with the League army in the Barons' War, to Lorenzo de' Medici, dated from the camp at Procaccino near Rome, 22 June 1486 (*Lettere di Lorenzo* IX, ed. Butters, cites `"P. Capponi a Lorenzo, 22 giugno, MAP, XLIII, 8"`). The complete letter comprises 79 cipher lines (4,981 cipher tokens) and 10 clear-text lines (opening salutation on `pos_030` L01, Naples news and cipher note on `pos_032` L04–L12/L15, and closing/signature on `pos_033` L05–L08), with no contemporary decipherment on the leaves (catalogue entry 2554).

Sisters in the same filza and the same sign set: doc. 6 (`pos_024`–`pos_026`, 7 June 1486) and doc. 13 (`pos_048`–`pos_049`), both glossed between the lines at the time and printed from their glosses by Pontieri; doc. 3 also glossed.

## History of the work

- 11 Nov 2026, the project (`trackB wave37`): 22 signs rebuilt from doc. 13; control on doc. 6 matched its gloss on 511 of 561 letters.
- 14–25 Nov 2026, Malcolm McBratney (Code Breaking project; PR #1178): key rebuilt from the glosses of docs 3 and 6; decode of doc. 8 scored 54.3% strict (591 of 1,088) with a separate judge, under his 65% line, never filed; identified the key as **Gabbrielli key 21** (ASF, Gabbrielli key volume of the Dieci di Balìa vol. 1, Ilardi reel 58 frame 58-25, 1486).
- 10 Dec 2026, Viktor Kvant (PR #1715, PR #1733, issue #1716): 32-entry gloss key (`key.tsv`, `gloss_evidence.tsv`), RFC 3161 held-out H1 on `pos_031` lines 1–6 validated (`0.6505` vs `0.2720`, `0/200`), and initial transcription/reading of 13 lines (`143/179 = 79.9%` strict after round 34 review).
- 26 Dec 2026, Viktor Kvant: reconciled the full alphabet and nulls against Gabbrielli key 21 (`frame 58-25`) plus two additional doc. 13 (`pos_048`) glosses, re-verified the original 13 lines (`143/179 = 79.9%` → **`192/200 = 96.0%` strict**), and transcribed, decoded, and translated all remaining lines across `pos_030`–`pos_033` (79 cipher lines, 4,981 tokens, `0` replay mismatches).

## Key reconciliation and explicit corrections (`key_full.tsv`)

Original `key.tsv` and `verification/` are preserved untouched so that `verify_replay.py` and `tools/holdout/check.py capponi1486` remain intact. The complete key `key_full.tsv` (43 entries: 40 valued signs + 3 nulls, 0 context-inferred entries) records the following explicit additions and corrections relative to `key.tsv`:

1. **`C = t` (correcting prior `c = z` in `key.tsv`):** Confirmed by Gabbrielli key 21 col. T row 2 and doc. 6 glosses (*amicitia*, *reputatione* — Italian *-ti-* rather than *z*). Resolves *promectono* (`pos_030` L07), *esercito* (`pos_031` L04), *contenterei* (`pos_031` L06), *questa* (`pos_031` L08), *tra*, *tucto*, *strecta*, and *et* throughout all four pages.
2. **`a = b` (and cursive variant `b_f = b`):** Gabbrielli key 21 col. B row 2. Resolves *obseruare*, *potrebe*, *dorebe*, *farebe*, *habiate*, *habiamo*, *sarebe* (previously misread *sareate*), *bonbarda*, and *buoni*.
3. **`M = l`:** Gabbrielli key 21 col. L row 2 (distinct from `u = ll` in `key.tsv`). Resolves *mile* (previously *miaf*), *queli*/*quela*/*quelo*, *dela*, *ale*, *dala*, and *inteligentia*.
4. **`S_I2` / `I = i`:** Gabbrielli key 21 col. I row 2 cursive loop/wavy `i`. Resolves *orsini*, *esercito*, *indispositione*, *riferito*, *conditioni*, and *martedi*.
5. **`S_DIV` (`÷`) = `nn`:** Contemporary interlinear gloss in doc. 13 (`pos_048`, bottom line: `1 z = 8 q || ÷ ω` glossed *si farano*). Resolves the previously unvalued division-like sign on `pos_030` L05 (*ne hanno*) and L16 (*si haranno*).
6. **`S_DUCA` (`5 z`) = `duca` (Alfonso, Duke of Calabria):** Contemporary interlinear gloss in doc. 13 (`pos_048`, L08: `· 5 z ·` directly under *Il .S. Duca di Calabria*), consistently bracketed by Gabbrielli nulls on `pos_030` L10, L18, L21 and `pos_031` L17.
7. **Explicit nulls (`N_33`, `N_100`, `S_TTT` = `ππ`/`TTT`):** Gabbrielli key 21 *Nulle* row, directly observed flanking `S_DUCA`, opening `pos_031` L11 (`S_TTT N_33 N_100`), and throughout `pos_032`–`pos_033`.
8. **`6` (`s`) vs `S_CIR` (`Θ = papa`):** Re-checking `pos_030` L07 at high magnification showed that the sign previously transcribed as `S_CIR` (*papa*) is `6` (`s`), giving *orsini promectono cose che non le posono poi obseruare pero lorenzo* (100% resolved); genuine `S_CIR` (*papa*) occurs on `pos_031` L12, L15, `pos_032` L14, and `pos_033` L04.

## Verification

- **Original H1 holdout preserved:** `verify_replay.py` reports `MISMATCHES: 0` and `tools/holdout/check.py capponi1486` reports `valid` (RFC 3161 token `2026-12-10T13:05:34Z`, H1 score `0.6505` vs `0.2720`, `0/200`).
- **Full 4-page replay (`verify_replay_full.py`):** Replays `key_full.tsv` across all 79 cipher lines (`transcription_full.txt`, 4,981 tokens) against `decryption_full_pos_030.txt`–`033.txt` with **`0` mismatches** (`4,956/4,981 = 99.50%` tokens mapped), and matches `50/50` spelled Italian anchors vs `0/200` shuffled-alphabet controls (`verify_replay_full.py` — note: because the key was already established from sister glosses and Gabbrielli key 21, this is a full-text replay and key-fit verification rather than a new blind holdout).
- **Per-page word counts (strict `W` / total cipher words):**
  - Original 13 lines (`pos_030` L04–L08 + `pos_031` L01–L08): **`192/200 = 96.0%`** strict (up from `143/179 = 79.9%`).
  - `pos_030` (27 cipher lines): **`358/406 = 88.2%`** strict (contributor's count: 386 words, 25 holes; the unread places hold 212 signs, about 45 words).
  - `pos_031` (27 cipher lines): **`376/393 = 95.7%`** strict (`382/393 = 97.2%` incl. 6 minor slips, 11 holes) — **`state: "read"`**.
  - `pos_032` (20 cipher + 7 clear lines): **`270/291 = 92.8%`** strict (`281/291 = 96.6%` incl. 11 minor slips, 10 holes).
  - `pos_033` (5 cipher + 3 clear lines): **`51/71 = 71.8%`** strict (`52/71 = 73.2%` incl. 1 slip, 19 holes — heaviest show-through from `pos_032` L01–L03).
  - **All 4 pages combined (79 cipher lines):** **`1,055/1,161 = 90.9%`** strict (about `85` holes and 21 minor slips).

## Transcription doubts

All transcriptions in both the original 13-line filing and the 26 Dec 2026 full 4-page expansion were produced by AI vision sessions on the public 1272-px ASF MAP IIIF images; **no independent human palaeographer has checked the images**, and the newly transcribed lines (`pos_030` L01–L03/L09–L27, `pos_031` L09–L27, `pos_032`, `pos_033`) were transcribed in single-session AI strip passes rather than dual blind passes.

- `e` / `c` (`9` / `5`) and `z` / `S_EQ` (`z` / `=`) throughout - read: as `transcription_full.txt`; checked: image, decode; Capponi's rapid `z` flattens toward `=`, and crescent `9`/`5` remain the highest-confusion pair (21 of 51 blind disagreements on the original H1 lines).
- `q` (`r`) vs `q_n` (`n`) in *non*, *ascanio*, *pontano*, *uengono*, *riescono* - read: `q_n = n` (Gabbrielli key 21 col. N row 2 straight stem); checked: image, decode, external key; still awaits independent human second-eye confirmation of stem curvature.
- `pos_030` L01–L03, L05 (blotted 20-sign span), L08 (13-sign bleed-through span) - read: left as `[...]` in `reading_full_pos_030.txt`; checked: image, decode; ink show-through and blotting obscure glyph shapes at 1272 px.
- `pos_032` L01 (`alsoniedicaudbo`), L15 (brown stain over `idest [S_BPLUS]`), L16 (`ionho[?]auto`), L19 (`ri[?]erise`), L23 (`ogendere` for *ofendere* — looped ink slip in original) - read: transcribed literally in `transcription_full.txt`; checked: image, decode; stain and scribal loops leave single glyphs uncertain.
- `pos_033` L01–L04 (`tespstaoo...`, `cansisiconsa...`, `fegiapa...`) - read: left as `[...]` in `reading_full_pos_033.txt`; checked: image, decode; severe two-way show-through directly behind `pos_032` L01–L03 prevents reliable separation of foreground strokes from mirror-reversed verso ink.
- Seven rare signs (`S_K`, `S_EF`, `S_OBAR_DEG`, `S_ODOT`, `S_BPLUS`, `S_OCURL`, `S_NOM5`) - read: kept as distinct unvalued placeholders in `transcription_full.txt` and `[...]` in readings; checked: image, decode, external key; none appears on the alphabetic grid of Gabbrielli key 21.

## Remaining gaps

- `pos_033` lines 1–4 and `pos_030` lines 1–3, 5, 8 (bleed-through and blotted passages, about 65 words in all) - blocker: illegible; two-way recto/verso ink bleed and local staining on the 1272-px ASF IIIF scans prevent recovery without higher-resolution or multispectral imaging.
- Seven unvalued signs (`S_K` on `pos_030` L06/L16; `S_EF` on `pos_030` L17 and `pos_031` L19; `S_OBAR_DEG` on `pos_032` L18 and `pos_033` L04; `S_ODOT` on `pos_032` L17; `S_BPLUS` on `pos_032` L15/L25; `S_OCURL` on `pos_032` L25; `S_NOM5` on `pos_033` L03) - blocker: needs-physical-access; absent from Gabbrielli key 21's alphabetic columns and the glossed passages of docs 6 and 13 examined so far; likely nomenclator codes requiring the full archival nomenclator sheet or additional glossed MAP XLIII sister letters.

## Escalation

- [x] siblings: docs 6 and 13 (glossed) gave the 32-entry core key plus two newly harvested doc. 13 gloss entries (`S_DIV = nn`, `S_DUCA = duca`); doc. 3 used by McBratney; docs 10, 12, 14 use different keys (entries 2555–2557; docs 4 and 14 are in `targets/capponi1486june`).
- [x] clear-pages: transcribed all 10 clear-text lines of doc. 8 (`pos_030` L01 salutation, `pos_032` L04–L12/L15 Naples news and cipher note, `pos_033` L05–L08 closing and Procaccino dateline) and confirmed `pos_033` lower half contains only mirror show-through plus address/docket.
- [x] known-keys: compared sign by sign against ASF Gabbrielli vol. 1 key 21 (Ilardi reel 58 frame 58-25, Yale Dataverse `doi:10.60600/YU/XKVOWE`, CC0), recovering `a=b`, `C=t`, `M=l`, `S_I2/I=i`, `q_n=n`, `S_TRI=e`, and nulls `N_33`, `N_100`, `S_TTT`.
- [x] print: searched, no edition of doc. 8 found. *Lettere di Lorenzo* IX cites doc. 8's dateline only; Pontieri prints only the glossed sister letters; archival inspection of remaining MAP XLIII folios could identify the 7 unvalued nomenclator signs.
- [x] key-rebuild: unified all 40 valued signs and 3 nulls in `key_full.tsv` with 0 context-inferred entries and 0 mechanical replay mismatches across all 79 cipher lines.
- [x] retry: re-verified all 13 originally filed lines at zoomed strip resolution (79.9% → 96.0% strict) and completed transcription, mechanical decode, diplomatic reading, and English translation across all four pages (`pos_030`–`pos_033`).

## Credits

Viktor Kvant (gloss key from docs 6 and 13, RFC 3161 held-out H1, initial 13-line reading in PR #1715/#1733, and complete 4-page 79-line transcription, Gabbrielli key 21 reconciliation, reading, and translation); Malcolm McBratney (earlier gloss key, unfiled doc. 8 decode at 54.3%, identification of Gabbrielli key 21); the contemporary glosses of MAP XLIII docs 6 and 13 and ASF Gabbrielli vol. 1 key 21.

## Files

- Original H1 package (preserved untouched): `key.tsv`, `gloss_evidence.tsv`, `transcription.txt`, `reading_words.tsv`, `relabel_checks.md`, `verify_replay.py`, `README.md`, `verification/`, `decryption_pos_030.txt`, `decryption_pos_031.txt`, `reading_pos_030.txt`, `reading_pos_031.txt`, `translation_pos_030_en.txt`, `translation_pos_031_en.txt`.
- Full 4-page package (26 Dec 2026): `key_full.tsv`, `transcription_full.txt`, `decryption_full_pos_030.txt`–`033.txt`, `reading_full_pos_030.txt`–`033.txt`, `translation_full_pos_030_en.txt`–`033_en.txt`, `verify_replay_full.py`.
