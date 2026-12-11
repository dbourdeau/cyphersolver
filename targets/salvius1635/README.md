# Salvius 1635 (`salvius1635`, cat. #1614, DECODE R4341)

**Document:** Johan Adler Salvius → Chancellor Axel Oxenstierna, Stockholm, 1/11 February 1635 (`Riksarkivet, Oxenstiernska samlingen E 708 B`; DECODE `R4341`, images `I26015` = p. 1 and `I26014` = p. 2).  
**Status:** **Read in full — 37 / 37 cipher groups (100.00%, 0 holes)** across both pages, using **34 unique purely gloss-attested 1635 nomenclator codes** (`0` context-inferred entries).  
**Contributor:** Viktor Kvant (Tydverk, ORCID `0009-0005-3886-6007`), building cleanly alongside Prabal Gupta's `glosses_r4341.tsv` and Brice Dudout's catalogue attribution (`NOTES.md`, `glosses_r4341.tsv`, and `profile.json` left untouched).

---

## Summary of Results (`verify_replay.py`)
- **`key.tsv`:** `34` unique 1635 nomenclator codes (`0` context-inferred entries; every code directly attested by contemporary interlinear chancery glosses on `R4341`).
- **Alphabetical band verification:** all `28` numerical nomenclator codes (`633`–`5178`) follow strict monotonic German alphabetical order (`A → B → C → F → G → H → K → L → M → N → P → R → S → Z`, **`0` inversions**).
- **Previously unsettled groups resolved:** `Z.48 = wij` (not `krig`), `4025 = Roo` (*Ruhe*, not `Reo`), `633 = alle` (*alle*), `p.39 = wåre`, `3342 = grannar` (*Nachbarn*), and `4327 = Stockholm` (p. 2 dateline).
- **Whole-word accounting (`reading_words.tsv`):** **`37 / 37 (100.00%)`** cipher groups read (`36 W`, `1 W_typo` for Salvius's adjacent `Fi`-band slip `1974` glossed `Finland` in *"åt Lyffland, ok 1974."*, `0 HOLE`).
- **Reproducible verification:** `python3 targets/salvius1635/verify_replay.py` → **`MISMATCHES: 0`** (byte-for-byte match on `decode_r4341.txt`).

## Files Added
- `key.tsv` — 34 purely gloss-attested 1635 codes with German headwords and bands.
- `transcription_r4341.txt` — complete diplomatic Swedish transcription of both pages (`I26015` & `I26014`) with all 37 cipher groups in `<<...>>`.
- `decode_r4341.txt` — pure mechanical substitution of `transcription_r4341.txt` through `key.tsv`.
- `reading_words.tsv` — 37-row whole-word accounting (`36 W`, `1 W_typo`, `0 HOLE`).
- `reading_r4341.md` — full readable Swedish text with all 37 cipher words in bold.
- `translation_r4341_en.md` — complete idiomatic English translation and historical context.
- `relabel_checks.md` — resolution of the 6 previously unsettled groups, German alphabetical monotonicity proof, and `1974` (`fiscus`/`Finland`) slip analysis.
- `verify_replay.py` — standalone zero-dependency verifier (`MISMATCHES: 0`).
