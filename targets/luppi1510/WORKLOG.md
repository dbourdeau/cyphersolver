# Worklog — Full-Letter Transcription and Deterministic Decode of BNCF Carte Machiavelli I/3 (`targets/luppi1510`)

Date: 2026-12-21  
Contributor: `KubaFracek` (AI-assisted with `Grok Build`, PR #2990 following issue `#2520`)

## Protocol (on our own record)
Transcribed without consulting the print, on our own record, after earlier work with the print on 131 groups in `#2520`:
- **Not opened, copied, or read** during this transcription workflow:
  - `HistoricalCiphers/scratch/e21/fachard.pdf`
  - `HistoricalCiphers/experiments/exp20_machiavelli_1510/i3.txt`
  - `HistoricalCiphers/docs/machiavelli_i3.md`
- **Only visual sources consulted**:
  - BNCF Carte Machiavelli I/3 scans: `4400.jpg` (c. 1r, 937×1232 px) and `4401.jpg` (c. 1v, 895×1221 px), sliced into 2×–4× enhanced grayscale horizontal line strips.
  - BNCF archival key sheets `VI/82` c. 2r (`BNCF0003858592`), c. 3r (`8594`), and c. 3v (`8595`), plus `targets/machiavelli1510v134/key/KEY.tsv` for canonical sign naming only.

## Prior Disclosure (`#2520`)
- 131 groups as reported in `#2520` (`1r.31`–`1r.32`, `1v.01`, and the 8-sign signature; `147` tokens under our segmentation in `transcription_blind.txt`) were previously inspected with Fachard's print known on 16 Dec 2026.
- Lines `1r.01`–`1r.30` and `1v.02`–`1v.08` (`1,622` cipher tokens) were transcribed from the `4400.jpg` and `4401.jpg` line strips without consulting Fachard, after that earlier work on the 131 groups.

## Steps Executed
1. **Worktree setup:** Created isolated branch `luppi1510-blind-transcription` with sparse checkout of `/targets/luppi1510/**` and `/targets/machiavelli1510v134/key/**`.
2. **Line strip slicing:** Detected all **32** cipher lines on `4400.jpg` (`1r.01`–`1r.32`) and **8** cipher lines + clear date line + 8-sign cipher signature on `4401.jpg` (`1v.01`–`1v.08`, `1v.date`, `1v.sig`).
3. **Visual transcription:** Visually transcribed every 3× left/right strip against `VI/82 c. 2r` and `c. 3v`. Performed one purely visual pre-freeze unification pass (merging duplicate token aliases like `ua`→`r0`, `to`→`C_dot`, `ue`→`r_ue`, `f_dbar`→`scripto`, `f_slash`→`assai`, `m_til`→`piu`, `Mt`→`ti`, `R`→`quando`, `O`→`perche`, `N`→`mu`, `#`→`d_pp`; correcting `1r.02`/`1r.10` `i0 c m0` → `i0 e m0` and `1r.03` descender-crossed `theta` from the strips only, before decoding).
4. **Freeze:** Saved `transcription_blind.txt` and recorded its hash in `transcription_blind.sha256` **before running any decoder**:
   - **SHA-256:** `014f9a5ccca8d0533478e50e999568f8a3548823f348e61d5cd0f09273f219cb`
   - Never edited after decoding.
5. **Deterministic decode:** Wrote `key.tsv` (from `VI/82 c. 2r / c. 3v` and `KEY.tsv`, explicitly tagging `VI/82-extra` dictions) and `decode.py`. Generated unedited `decryption_blind.txt`:
   - Total cipher tokens: **1,769** (body `1,761` + signature `8`)
   - Mapped (share of signs with a key value, not share read): **1,757** (`0.993`), including `14` nulls and `36` `VI/82-extra` diction occurrences
   - Ambiguous `{a/b}` tokens: **3** (`1r.10`, `1r.30` ×2)
   - Unmapped tokens: **9** (`1r.01`, `1r.03`, `1r.04` ×2, `1r.07`, `1r.15`, `1r.29` ×3)
6. **Readability check (no back-editing):**
   - Primary-only key lexicon DP check: **lines outside `#2520` `60.7%`** (1,657/2,729 chars) vs **prior `#2520` lines `55.6%`** (140/252 chars) — total `60.3%`.
   - Allowing `KEY.tsv`-documented 2-way homophone pairs: fresh `75.4%`, prior `72.2%`, total `75.1%`.
   - `docs/_check_reading.py --file decryption_blind.txt`: auto-detected `it`, coverage `0.726`, shape `unspaced`, **`84/95` clean sentences (`0.884`)**, hole rate `0.065`.
   - `validation.tsv` generated mechanically from `transcription_blind.txt` + `key.tsv` (one row per cipher token, `# model: it-cinquecento`).
   - `docs/_check_profile.py luppi1510`: `valid, 3 unknown field(s)` (`EXIT=0`).
   - `reading_problems('luppi1510', prof)`: `([], [])` (zero `hard`, zero `soft`).
   - `docs/_reading_verdict.py luppi1510 --stat`: `1,757/1,757` exact key match (`0` diffs), `0.0%` polyphony, `statistics: underdetermined` (not `fail`; `EXIT=2`, expected on a 91-active-sign un-disambiguated primary-only table without `|` selection).
7. **Outputs:** Wrote conservative `reading.md`, `translation_en.md`, updated `NOTES.md` and `profile.json` (omitting `reading_review`, keeping `class: "not read"` / `state: "decoded, not read"` pending external review and higher-res imaging).

## Post-freeze Observations (NOT applied to `transcription_blind.txt`)
- Two systematic `VI/82` shape questions appeared solely in the decoded output: `‡` (coded `scripto` from `c. 3v` row S) falls in positions consistent with `po` (`1r.14`, `1v.02`, `1v.06`), and `¢` (coded `effetto` from `c. 3v` row c) fits *effetto* / *in effetto* in several lines (`1r.13`, `1r.18`, `1r.20`, `1r.22`, `1r.29`, `1v.03`).
- `1v.sig` decodes deterministically to `luppius tuus` (8/8 signs, using `phi`=`pi` from `c. 3v` row P).
