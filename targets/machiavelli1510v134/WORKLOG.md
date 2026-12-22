# Worklog — `machiavelli1510v134`

## 2026-11-17 — Brice Dudout (Europe chiffrée, with Claude Opus 5.5)
- Located period key BNCF Carte Machiavelli VI/82 c. 2r and froze `key/KEY.tsv` and `key/decode.py` (`key/KEY.sha256`).
- Ruled out Machiavelli's decipherments I/80–I/81 for V/134 and V/125.
- Ran pre-registered held-out test on V/131 lines 1–7 (`protocol/MESURE_V131.txt`): 0.660 vs best control 0.303 over 200 permuted keys (below 0.85 threshold; key reported as partial).
- Produced single-pass decode of V/134 (`transcription/R1_V134.txt`, `reading/V134_decoded_raw.txt`, `reading/V134_reading_in_part.md`).

## 2026-11-19 — Brice Dudout
- Identified published decipherments in Denis Fachard (ed.), *Legazioni, commissarie, scritti di governo*, VI (2011): doc. 270 (V/134, p. 493) and doc. 276 (V/125, pp. 505–507).

## 2026-12-03 — Brice Dudout
- Located V/125 (c. 252r, BNCF0003856940, 909 × 1266 px) and fetched Fachard doc. 276.
- Froze one-pass lines 1–3 transcription (`transcription/T_V125_l1-3.txt`, 149 signs; not blind) and measured 23.0% agreeing runs ≥3 vs 7.0% median / 13.4% max over 200 shuffled-token controls (`protocol/MESURE_V125.txt`).

## 2026-12-21 — Jakub Frąckiewicz (KubaFracek, HistoricalCiphers EXP18–20, PR expansion for V/125 only)
- **Scope:** Unclaimed **V/125 (catalogue 2910)** only. All existing V/134 files, `key/KEY.tsv`, `key/decode.py`, `key/KEY.sha256`, and `protocol/*` are untouched to avoid conflict with open PR #2614 on V/134.
- Added full 17-line sign-by-sign transcription of V/125 (`transcription/V125_full_l1-17.txt`, 707 tokens, 94 distinct local labels, EXP20 post-review labels) from BNCF Teca image `BNCF0003856940` (link only; no images committed).
- Added `key/V125_key_map.tsv` documenting exact correspondence between EXP19's 86 local labels + 13 VI/82 comparison labels and `key/KEY.tsv`, explicitly recording the 3 `VI/82 c. 3r` nomenclator additions (`32=re`, `43=papa`, `3name=ciamonte`) and the 13 `tri={d/cc}` fork positions.
- Added deterministic replay script `key/decode_v125.py` and unedited mechanical decode `reading/V125_decoded_raw.txt`.
- Added coherent Italian reading (`reading/V125_reading_it.md`, 268/284 unmarked tokens; 16 `[?word]` repairs) and English translation (`reading/V125_translation_en.md`).
- **Disclosure (not blind):** Prior EXP18–19 tables were frozen before locating Fachard VI doc. 276 (EXP19 V/125: 199 edits / 83.73% on 1,223 normalised characters vs best of 200 shuffled keys = 984 edits). EXP20 consulted Fachard VI doc. 276 and VI/82 (2r/3r/3v) for its global crosswalk (124 edits / 89.86%) and text-informed review (78 edits / 93.62%). [Review of PR #2986: only the 78 edits can be recomputed here; the 199, 984 and 124 figures are the contributor's record, files not in the repository.] Tools: Python, Pillow, two pre-existing Italian language models, OpenAI Codex (EXP18–20), and Gemini Helium High (PR packaging and validation).
- Left `outcome.class` as `"not read"` and did not assign `reading_review` (maintainers grade it).
- Flagged stale `catalogue.json` entry `2910` ("not deciphered") in `NOTES.md` without editing generated files.
