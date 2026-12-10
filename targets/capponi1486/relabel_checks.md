# Relabel & Blind-Transcription Checks — Capponi 1486 (`#2554`)

## 1. Zero Context-Inferred Key Entries
All 32 entries in `key.tsv` (and all 30 entries in the frozen `verification/key_v1.tsv`) are directly attested by contemporary Medici chancery interlinear glosses in sister letters from the same archival filza (`ASF MAP filza 43`):
- **Doc 6** (`pos_024`–`pos_026`, 7 June 1486, Piero Capponi to Lorenzo de' Medici)
- **Doc 13** (`pos_048`–`pos_049`, 1486, Piero Capponi to Lorenzo de' Medici)

Every entry is replayed verbatim against `gloss_evidence.tsv` by `verify_replay.py` (`0 context-inferred entries`).

Three rare unglossed signs encountered in bare `doc 8` were **deliberately excluded** from `key.tsv` so that zero unglossed assignments enter the key:
- Small downward triangle `∇` (twice on `pos_031` L05 before `e`, contextually `et`) → left as `UNK` / `HOLE`.
- Division-like sign `÷` (`pos_030` L05) → left as `UNK` / `HOLE`.
- Cursive `k`-like sign (`pos_030` L06) → left as `UNK` / `HOLE`.

## 2. Structural Verification: Why Earlier Single-Glyph Attempts Stalled
Inspection of the glossed sister letters (`doc 6` & `doc 13`) established four structural properties that account for why earlier mono-glyph transcriptions reached only ~54%:
1. **Symmetric 2-stroke digraph letters:** `S_TO` (`t o`) = `m` (18× in glosses) and `S_OP` (`o +`) = `h` (17× in glosses) are mirror-image 2-stroke glyphs; `S_GE` (`g e` / `g +`) = `g` (12× in glosses); `S_ZZ` (`o o`) = `z` (attested in `doc 6` L07 `Lorenzo` and independently confirmed in bare `doc 8` `pos_031` L05 `Faenza`).
2. **Standalone circle `0` (`o`) is `b`, not a null:** Attested in `habbi`, `sarebe`, `absolutione`, `bagnuolo`, and confirmed in bare `doc 8` (`piombino`, `danibale`, `mirabile`).
3. **Seven confirmed homophone pairs + twin-stroke `ll`:** `a` (`8`/`S_II`), `e` (`z`/`9`), `o` (`S_OM`/`S_PI`), `u/v` (`x`/`y`), `i` (`3`/`I`), `s` (`S_LAM`/`6`, with `6` favoring geminate `ss`), `ll` (`u`, attested in `doc 13` `nella` and confirmed in bare `doc 8` `pos_031` L06 `dalla`).
4. **Positional polyphonic `q` = `n` in `non` / `ognuno`:** Attested 12× in `doc 6` & `doc 13` (`b S_OM q` 11×, `q S_OM b` 1×, `S_OM S_GE b x q S_OM` 1×) to avoid repeating `b` across `o`/`u`. In `key.tsv`, `q` keeps its primary value `r` (`52×` in glosses); occurrences of `b S_OM q` / `q S_OM b` = `non` in `reading_words.tsv` are transparently tagged `W_typo` rather than silently overridden.

## 3. Independent Blind Transcriptions (Pre-Decryption)

### A. Holdout Passage `pos_031` L01–L06 (`H1`, 100% Unopened Prior to Freeze)
Two isolated blind transcribers (Reader A and Reader B) transcribed `pos_031` L01–L06 from a 2.2× zoomed crop using purely visual shape codes, with zero access to the plaintext key:

| Line | Reader B tokens | Reader A tokens | Exact match | Notes |
|---|---:|---:|---:|---|
| L01 | 67 | 68 | 56 / 68 (82.4%) | 2 pure `e`/`c` open-vs-closed crescent diffs |
| L02 | 68 | 68 | 57 / 68 (83.8%) | 6 pure `e`/`c` diffs |
| L03 | 69 | 70 | 62 / 70 (88.6%) | 1 pure `e`/`c` diff |
| L04 | 72 | 72 | 60 / 72 (83.3%) | 5 pure `e`/`c` diffs |
| L05 | 75 | 75 | 71 / 75 (94.7%) | 3 pure `e`/`c` diffs (`74/75 = 98.7%` unified) |
| L06 | 67 | 67 | 63 / 67 (94.0%) | 3 pure `e`/`c` diffs (`66/67 = 98.5%` unified) |
| **Total** | **418** | **420** | **369 / 420 (87.86%)** | **21 pure `e`/`c` diffs → `390/420 = 92.86%` unified** |

Reader B's verbatim unedited transcription (collapsing only the 7 gloss-attested `g e`/`g c` → `S_GE` digraphs, giving 411 tokens) was frozen in `verification/holdout_v1.txt`, stamped via DigiCert RFC 3161 (`2026-12-10T13:05:34Z`), committed (`35fa510f75`), and measured without any post-hoc adjustment:
- **`score = 0.6505`** vs **`best_ctrl = 0.2720`** (mean `0.1090`, sd `0.0511`), **`margin = +0.3785`**, **`z = 10.60`**, **`0/200` controls**, verdict **`VALIDATED`**.

### B. Opening Passage `pos_030` L01–L08 (Blind Cross-Check)
Two isolated blind transcribers (Reader C and Reader D) independently transcribed `pos_030` L01–L08:

| Line | Reader D tokens | Reader C tokens | Exact match |
|---|---:|---:|---:|
| L01 | 21 | 22 | 18 / 22 (81.8%) |
| L02 | 66 | 66 | 51 / 66 (77.3%) |
| L03 | 65 | 65 | 56 / 65 (86.2%) |
| L04 | 65 | 65 | 53 / 65 (81.5%) |
| L05 | 72 | 71 | 64 / 72 (88.9%) |
| L06 | 72 | 72 | 70 / 72 (97.2%) |
| L07 | 68 | 65 | 56 / 68 (82.4%) |
| L08 | 70 | 70 | 61 / 70 (87.1%) |
| **Total** | **499** | **496** | **429 / 500 (85.80%)** |

Because `pos_030` L01–L03 suffer heavy verso ink bleed-through, our eye-verified whole-word reading (`transcription.txt` + `reading_words.tsv`) covers the cleaner `pos_030` L04–L08 block alongside `pos_031` L01–L08, marking all remaining bleed-through or ambiguous spans honestly as `HOLE`.

## 4. Round 33 Cross-Check Against Gabbrielli Key 21 (Ilardi Reel 58, Frame 58-25)

Following the Round 33 review pointer to Malcolm McBratney's identification of **Gabbrielli key 21** (*Archivio di Stato di Firenze, Chiavi delle cifre delle lettere ai Dieci di Balìa, vol. 1, An. 1486, Cifra 21, "Victorius filius Petri Com.", filze 36–37*; Ilardi microfilm reel 58, frame `58-25`, Yale Dataverse `doi:10.60600/YU/XKVOWE`, CC0), we compared every one of our 32 gloss-extracted signs directly against the CC0 scan of frame `58-25`:
- **Zero contradictions** across all 32 independently extracted signs (`A: 8, ||`; `B: 0, a`; `C: 5`; `D: n`; `E: 9, z`; `F: =`; `G: S_GE`; `H: S_OP`; `I: 3`; `L: p, u/M`; `M: S_TO`; `N: b`; `O: ω, π`; `P: 7`; `Q: H`; `R: q`; `S: 6, ∧`; `T: e`; `U/X: x`; `Z: oo`).
- **Two previously unvalued / polyphonic signs are directly witnessed on Gabbrielli key 21 and added to `key.tsv` (`source = gabbrielli_key21`, 0 context-inferred entries):**
  1. **`S_TRI` (`∇`) = `e`** (Column E, row 2): resolves both `UNK e` tokens on `pos_031` L05 (`Marcianesche et le genti di Faenza et la squadra d'Anibale`) from `HOLE` to strict `W` (`et`).
  2. **`q_n` (straight-stemmed `q`) = `n`** (Column N, row 2, distinct from curled-stem `q = r` in Column R): resolves all 5 `non` tokens (`pos_031` L01, L03, L07; `pos_030` L04 ×2) from `W_typo` (`nor`/`ron`) to strict `W` (`non`).
- The other two unglossed doc-8 marks (`÷` on `pos_030` L05 and `k`-like mark on `pos_030` L06) do not appear in the alphabetic grid of frame `58-25` (nomenclator/nulls `33, 100, III`) and remain honestly marked `UNK` / `HOLE`.

Strict `W` rises from `141/179 (78.8%)` to **`148/179 (82.7%)`** (`pos_031`: `100/119 = 84.0%`; `pos_030`: `48/60 = 80.0%`; `8 W_typo`, `23 HOLE`). Full transcription of the remaining ~97 lines of `doc 8` (`pos_030` L01–L03, L09+, `pos_031` L09+, `pos_032–033`) is queued for a dedicated follow-up PR.
