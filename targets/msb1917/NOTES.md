# Minensonderkommando Bulgarien — Six Mixed Telegrams (January–April 1917, Catalogue #12025)

Status: read in part. 93 of 123 raw transcribed groups match published ww1ciphers.com values directly (75.6%), rising to 100/123 (81.3%) with 7 image-checked digit emendations; 118/123 (95.9%) are resolved in context with intra-block bracketing, original garble recovery, and archival plaintext counterparts in the same roll (ff. 362, 364, 265–267). Catalogue: 12025.

## Credits & Prior Work
- **Base transcription & catalogue entry**: `research/hunt_2026-12-22/nara_242/messages.json` (records `nara242-102` through `nara242-107`, catalogue #12025; Daniel Bourdeau). `transcription.txt` preserves all 123 transcribed groups identically.
- **Published Code 2500 / Code 18470 word values**: George Lasry, [The WWI Cipher Repository (`ww1ciphers.com`)](https://www.ww1ciphers.com/code/2500). Individual message URLs are cited in `key_2500.tsv` and `confirmed_vocab_12025.json` exclusively for the 86 codes occurring in #12025; no bulk codebook tables are redistributed.
- **This contribution (`roiponn`)**: Identification of unenciphered **Code 2500**, deterministic verification of the `Code 2500 -> Code 18470` intra-half-block shift `-2 (mod 5)` across 85/86 mapped entries (`verify_12025.py`), full-resolution NARA TIF palaeographic verification, archival plaintext recovery in NARA T1022 roll 278 (`ff. 362, 364, 369, 361, 400, 265–267`), German readings (`reading_de.md`), and English translations (`translation_en.md`).

## Files in This Folder
- `profile.json` — Machine-readable profile (`read in part`, conforming to `profile.schema.json`).
- `transcription.txt` — Exact 123-group transcription from `research/hunt_2026-12-22/nara_242/messages.json`.
- `decryption.txt` — Unedited line-by-line key output against `transcription.txt`, separating `CONFIRMED_RAW` from `EMENDED`.
- `reading_de.md` — Coherent German readings with holes and emendations marked.
- `translation_en.md` — Matching English translations with identical holes.
- `key_2500.tsv` — Standalone key table restricted exclusively to the 86 codes appearing in #12025.
- `confirmed_vocab_12025.json`, `msgs_12025.json`, `verify_12025.py` — Standalone stdlib-only verifier (`python3 verify_12025.py`).

## Cipher System & Deterministic Verification
All six telegrams use the Imperial German Foreign Office diplomatic codebook **Code 2500** **without superencipherment**, interspersed with clear German. Code 2500 is a repaginated (scheme #3), double-numbered, block-shift-2 derivative of **Code 18470**. Every mapped 5-digit Code 2500 group `PPP T U` converts deterministically to its Code 18470 root `QQQ t18 U` via:
- `t18 = (T - 2) mod 5` for `T < 5`
- `t18 = 5 + ((T - 7) mod 5)` for `T >= 5`

`verify_12025.py` asserts this exact transformation on all 85/86 mapped entries (omitting only `17515`, whose page mapping has a single vote) and resolves double-numbered pairs (e.g., `37173` and `37273` both map to `18470:08853 = mine -n`). Because Code 18470 permutes 10-entry blocks (`00–09` .. `90–99`) per page, all alphabetical bracketing in `key_2500.tsv` uses strictly **intra-block** bounds; empty-block identifications (`03433 = parallel`, `16005 = Cavalla`) are separated as `PT_CORROB`.

## Per-Message Clean Rates & Status (`read in part`)
Counting bracketed, emended, garbled, and unresolved groups as holes yields the following clean published-key rates on the cipher groups alone:

| Document | Frame | Date | Raw published hits | Incl. 7 image-checked emendations | Archival plaintext corroboration | Status |
|---|---|---|---:|---:|---|---|
| `nara242-102` (No. 383) | f. 345 | 13 April 1917 | 20/22 (90.9%) | 20/22 (90.9%) | f. 267 index #106, #109 (`Lefteros Bucht Cerpandi Fluß`, `40 U/20 Minen nach Drama`) | `read in part` |
| `nara242-103` (No. 319) | f. 370 | 30 March 1917 | 11/12 (91.7%) | 11/12 (91.7%) | f. 266 index #61 (`Minenplan von Kavalla genehmigt`), f. 361 | `read in part` |
| `nara242-104` (No. 315) | f. 377 | 29 March 1917 | 13/21 (61.9%) | 15/21 (71.4%) | f. 377 right page & f. 364 (`Trümmer ... bei Kap Fener angetrieben, Minenplan also auf keinen Fall in Feindeshand`), f. 369 | `read in part` |
| `nara242-105` (T. 1102) | f. 384 | 24 March 1917 | 14/27 (51.9%) | 19/27 (70.4%) | **f. 362 verbatim typed plaintext** (`B.Nr. 1646, 21.III.1917`) | `read in part` |
| `nara242-106` (T. 949) | f. 399 | 11 March 1917 | 14/18 (77.8%) | 14/18 (77.8%) | f. 400 (`Arnim T. 960`) | `read in part` |
| `nara242-107` (No. 60) | f. 421 | **9 January 1917** | 21/23 (91.3%) | 21/23 (91.3%) | f. 265 index; unique slot `04455=abgabe < 04456=Abgang < 04457=abge` | `read in part` |
| **Total** | | | **93/123 (75.6%)** | **100/123 (81.3%)** | **118/123 (95.9%) resolved in context** | **`read in part`** |

*Note on status*: All six documents are marked `read in part` under Cyphersolver's strict 95% clean-group bar. Nevertheless, because all six telegrams are mixed with clear German and five are corroborated by contemporary plaintext in the same NARA roll (including the verbatim typed plaintext of `nara242-105` on f. 362), the historical content of all six messages is established with high confidence.

## Digit Emendations Checked on Full-Resolution NARA TIFs
The 7 emended groups are **separated from `CONFIRMED_RAW` (93/123)** as `EMENDED` (7/123) and graded explicitly by palaeographic evidence on lossless crops of the original NARA TIFs (`7800×6376` for f. 377, `4280×6328` for f. 384):

1. **Directly legible on the image alone (2 groups)**:
   - **`f. 377` l. 7 (`1507?` → `15075 = keineswegs`)**: At the left margin the scribe wrote `5075`, struck it out with a horizontal line, and rewrote `15075` immediately to its right; the `5` is clear in the struck-out `5075` and its contour survives in `15075`, matching `auf keinen Fall` on f. 377 right page and f. 364.
   - **`f. 384` l. 5 (`21842` → `21892 = halb ::`)**: Clear dark closed-loop `9` in position 4, visually distinct from the scribe's open-top `4` in adjacent `14178` and `30423` on the very same line.
2. **Supported by specific scribal allographs on the HD image (3 groups)**:
   - **`f. 384` l. 5 (`35423` → `30423 = eine`)**: Position 2 is a two-arc oval `0` with a faint top; it completely lacks the long right-sweeping top flag characteristic of this scribe's `5` (cf. `35006`, `31530` on the same page).
   - **`f. 384` l. 7 (`26721` → `26729 = festgestellt ::`)**: Although the upper loop is faded, the vertical stem descends well below the ruled baseline like the final `9` in `1259` (l. 8), whereas every `1` by this hand terminates on the baseline.
   - **`f. 384` l. 3 (`36713?` → `26713 = fen`)**: Already flagged `?` in the base transcription; position 1 preserves the wavy horizontal base stroke unique to this scribe's `2` (absent from `3`).
3. **Heavily faded or omitted — dependent on archival plaintext corroboration (2 groups)**:
   - **`f. 377` l. 4 (`5805` → `[1]5805 = Dedeagatsch`)**: Sits inside the washed-out left-margin column (same column as `[Fl]ugstation`, `[K]ap`); either faded out or omitted by the scribe (who also omitted leading `1` in `5075` on l. 7 before correcting it). Cannot be read as `1` from ink alone.
   - **`f. 384` l. 3 (`10436?` → `10925 = kap`)**: Changes three digits from the base `?`-flagged reading. On the HD scan `10..2.` and a faint loop at pos 3 are compatible with `10925`, but pos 5 is too faint to read independently; this restoration relies on the verbatim `Kap Fener` plaintext on f. 362.

## Note on Unrecorded Group `37435` (f. 377, line 4)
HD contrast enhancement of f. 377 line 4 reveals a very faint five-digit group `37435` (`Porto`, via `18470:01815`) between clear `und` and `43608` (`[?Lagos]`), matching `Porto Lagos` on f. 266 index #69. Because `37435` is absent from `research/hunt_2026-12-22/nara_242/messages.json` (`transcription.txt`), it is **not** counted in the 123 groups and is shown as `[...]` in `reading_de.md` / `translation_en.md` with an explicit note.

## Transcription doubts
- `?2060` (`nara242-102`, f. 345 l. 4) - read: `02060` (`vor`); checked: image, decode; clear 4-digit `2060` with margin shadow, zero-padded to `02060`.
- `3309?` (`nara242-102`, f. 345 l. 5) - read: `03309` (`pan`); checked: image, decode; trailing mark is a comma separator, forming `Cer-pan-di Fluß` (f. 267 #109).
- `37273?` (`nara242-104`, f. 377 l. 3) - read: `37273` (`mine -n`); checked: image, decode; faded central digits before clear `23166` (`plan -es`).
- `5805` (`nara242-104`, f. 377 l. 4) - read: `[1]5805` (`Dedeagatsch`); checked: image, decode; faded left margin or scribal omission of leading `1` (see above).
- `4263?` (`nara242-104`, f. 377 l. 6) - read: `?04263` (unresolved); checked: image, decode; heavily washed out after `Kap Fener`; unattested in 9,955-entry corpus.
- `11453?` (`nara242-104`, f. 377 l. 6) - read: `?11453` (unresolved); checked: image, decode; `11453` largely legible (`18470:06783`), unattested in corpus.
- `1507?` (`nara242-104`, f. 377 l. 7) - read: `15075` (`keineswegs`); checked: image, decode, plaintext; crossed-out `5075` rewritten as `15075`, confirmed by f. 364.
- `42056?` (`nara242-104`, f. 377 l. 9) - read: `42056` (`leg -en,t`); checked: image, decode; faded contour matches `42056` before `wenn kein 17830`.
- `10436?` (`nara242-105`, f. 384 l. 3) - read: `10925` (`kap`); checked: image, decode, plaintext; very faint, restored with f. 362 `Kap Fener` (see above).
- `36713?` (`nara242-105`, f. 384 l. 3) - read: `26713` (`fen`); checked: image, decode, plaintext; wavy base stroke of `2` survives; confirmed by f. 362.
- `35423` (`nara242-105`, f. 384 l. 5) - read: `30423` (`eine`); checked: image, decode, plaintext; oval `0` without `5`-flag; matches f. 362 `1/2 sm`.
- `21842` (`nara242-105`, f. 384 l. 5) - read: `21892` (`halb ::`); checked: image, decode, plaintext; clear dark `9` misread as `4`; matches f. 362 `1/2 sm`.
- `14178` (`nara242-105`, f. 384 l. 5) - read: `14178` (original 1-digit garble for `17178 = seemeile en`); checked: image, decode, plaintext; HD scan clearly writes open-top `4` distinct from crossbarred `7` in pos 4 (`GARBLE_CORR`).
- `26721` (`nara242-105`, f. 384 l. 7) - read: `26729` (`festgestellt ::`); checked: image, decode, plaintext; stem descends below baseline like `9` in `1259`; matches f. 362.
- `38694` (`nara242-105`, f. 384 l. 9) - read: `38694` (original garble for `03869 = ost -en`); checked: image, decode, plaintext; clearly `38694`, f. 362 confirms `25.15 ost`.
- `9470` (`nara242-106`, f. 399 l. 3) - read: `09470` (unrecovered garbled count); checked: image, decode; clearly `9470`, collides with `wunderlich ::` (`18470:14550`).
- `37292` (`nara242-106`, f. 399 l. 6) - read: `37292` (probable scribal garble for `37273 = mine -n`); checked: image, decode; clearly `37292`.

## Remaining gaps
1. **`04263?` (`18470:07193`) and `11453?` (`18470:06783`) on f. 377**: Correspond to `angetrieben` in f. 364 plaintext; `04263?` is heavily faded and both slots are unattested in the public 9,955-entry `18470` corpus. Blocker: physical codebook inspection (TNA ADM 223 / HW 7 or PA AA `Code 18470` pp. 067, 071).
2. **`03172` (`18470:23052`) and `39296` (`18470:22376`) on f. 377**: Clearly legible, unattested in public corpus. Blocker: physical codebook pp. 223, 230.
3. **`09470` on f. 399**: Clearly written as `9470` (collides with `wunderlich`), intended U/20 mine count unknown. Blocker: Marineamt A.VI.S. 4324 shipping manifest or Sofia War Diary copy.

## Conditions of Use & Tools
- **Images**: Public-domain NARA RG 242, T1022, roll 278, NAID 336084781 digitized microfilm frames, linked by URL and not committed to git; no AI-analysis or reuse restrictions apply.
- **Tools**: AI assistance (Google Gemini models for cryptanalysis, HD manuscript verification, and independent adversarial audit), pure Python 3 (`verify_12025.py`), and macOS `sips` for lossless HD contrast enhancement.
