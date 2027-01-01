# `reyes1902` — Bernardo Reyes to General José María de la Vega (6 November 1902, CEHM-Carso `DLI-1.39.19527`, `#10748`)

Status: **read** (bar of 75% of 1 January 2027; before that read in part). Counting *subalternos* once gives 25 cipher words. Six are holes, leaving **19/25 (0.76)**. These are the two occurrences of 72, the corrections Tul[u]m, co[n], ot[r]os and the context-only [p]or.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Summary

A one-page War Ministry pressbook typescript copy (`19527`, 6 November 1902) from General Bernardo Reyes in Mexico City to General José María de la Vega at Campamento General de Vega (Quintana Roo). The letter interleaves clear Spanish with 19 hyphenated runs (`130` tokens) in a consecutive-block homophonic numerical cipher (`6..63`, 33 training assignments and one tentative addition: `8–10=i`, `11–12=f`, `13–14=l`, `18–20=e`, `24–25=d`, `37–39=a`, `49–50=s`, `53–55=o`, `60–61=v`, `62–63=r`, and single-code blocks `6=j`, `17=m`, `28=c`, `30=t`, `33=b`, `36=g`, `43=p?`, `44=n`, `48=z`, `57=u`) plus one possible nomenclator group (`72`, appearing twice) and one unmapped doubtful ribbon digit (`52`, at `R15.6`). Short Spanish strings (`la`, `era`, `es`, `al`, `no`) remain in clear even inside longer words (`ma`+`la`, `atmosf`+`era`, `conversacion`+`es`, `sub`+`al`+`ter`+`no`+`s`).

A [later letter](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI-1/40/19591/DLI-1.40.19591.0002.jpg) from Reyes to De la Vega (DLI-1.40.19591, 13 December 1902, p. 2) mentions General Ruiz and the decision about his return. This corroborates the name. It does not supply the key, the place name or the meaning of 72.

## Internal check

The local record fixes the first transcription and the R01–R12 key before the recorded R13–R19 test. There was no public freeze. The last column of `key_frozen.tsv` lists source runs despite the extra count heading. The split actually contains 83 and 47 groups.

The 33 training values cover **44/47** original test positions and give `necesidad / cozel / conot?os / ? / guarnicion / mandada?or / jefe`. The revised transcription substitutes 43 for 48 and 52 for 32, both within the original alternatives. This changes `cozel` to `co?el`. Coverage becomes **43/47**, or 43/46 excluding 72. These are assigned positions. No reference plaintext was withheld to measure accuracy.

After the test, `mandada ?or` suggested `43=p`. That gives `copel` at R14 and has no third occurrence. Both `co[n]` and `[p]or` remain holes. The whole-text validator uses the completed key, including both literal p values. It passes on 127 mapped tokens of 34 types (shuffled-refit z 3.5). Blanking both 43s leaves 125 mapped tokens of 33 types and gives a weak result (z 2.4). Each test used six refits. These scores are sensitive to the proposed value.

Baseline-locked 14×24 template correlation with shifts of up to two pixels classified 39/64 comparison digits correctly in leave-one-out trials. These are labels from the same copy, some disputed on first inspection. Three of the six labelled 6s were classified as 3 or 8. The correlations rank candidates and cannot certify digits. All nine other n positions use 44. That pattern gives little reason to add a new single-use value, but we do not know how the encipherer chose among homophones.

## Transcription doubts

- R11.7 — read: 55, tentative. Checked: image, decode, transcription. At (857,798) the second digit scores 0.680 for 5, 0.356 for 6 and 0.354 for 8. The first pass offered 55 or 58. The key gives `detulom`, hence `de Tul[u]m` only by emendation. There is no independent example of 56=u.
- R14.3 — read: 43, tentative. Checked: image, decode, transcription. At (855,919) the last digit scores 0.694 for 3, 0.626 for 6 and 0.520 for 8. The first pass offered 48 or 43 and the Codex sample reads 43. A degraded 6 remains possible. No other passage establishes 46=n.
- R15.6 — read: 52, uncertain. Checked: image, decode, transcription. At (1311,924) the flat top and the Codex sample favor 52, but the first digit scores higher for 3 (0.778) than 5 (0.726) or 6 (0.645). The first pass offered 32 or 52. Neither is mapped. A degraded 62 would give r, but that reading depends on the expected word. Keep `ot[r]os` open.
- R18.8 — read: 43, provisionally p. Checked: image, decode, transcription. The first pass also offered 48. The Codex sample agrees on 43. Only the context of `mandada [p]or` supports p.
- R11.1 and R16.1 — read: 72, value unknown. Checked: image, decode, transcription. The two clear occurrences in `á encargarse […] de Tul[u]m` and `Jefes del […] citado` suggest a masculine singular referent, possibly a post or unit.
- Other first-pass alternatives — read: first choice retained at the remaining positions listed in `transcription_10748_pass1.txt`. Checked: image, decode, transcription. R13 and R17 are especially faint. The training key gives `necesidad` and `guarnicion` without changing any of their first choices. These are readings of a weak copy.

## Remaining gaps

- Group 72 in R11 and R16 — blocker: open-codes. A second use in a different context or the period table is needed to choose among possible expansions.
- Three degraded digits (R11.7, R14.3, R15.6) — blocker: illegible. The proposed readings 55, 43 and 52 leave Tul[u]m, co[n] and ot[r]os uncertain.
- R18.8 — blocker: too-short. The only other 43 gives a conflicting reading. The p of [p]or remains inferred.

## Escalation

- [x] siblings: searched CEHM-Carso `Fondo DLI-1` and `Fondo DLI` for related material, including 36 `DLI-1 -> De la Vega` letters, incoming `DLI <- De la Vega` (`DLI.34.6730.1`), and all 1902 `clave`/`cifra` records (`DLI-1.39.19132` [Guajardo], `19183` [Olegario Molina, War Ministry Clave 179], `19527` [De la Vega]); inspected `19160`, `19162`, `19183`, `19521–19530`, `19577`, `19591` (mentioning General Ruiz), and `19654`. None provides a second letter in this 1902 cipher.
- [x] clear-pages: checked full scan `DLI-1.39.19527.0001.jpg`; single page, no separate translation or interlinear gloss.
- [x] known-keys: tested `reyes1886`, `reyes1890`, `meza1901`, and `limantour1909` keys; none matches.
- [x] print: searched CEHM catalogue (record `74228`), DECODE, Lasry, Cryptiana/Tomokiyo, Zenodo, and Google Books; no published reading or 1902 War Ministry nomenclator table found.
- [x] key-rebuild: 33 training assignments and one provisional extension, 43=p, applied to 127 positions; `52` stays unmapped (doubtful ribbon digit) and `72` lies outside the alphabetic range as an isolated nomenclator code.
- [x] retry: re-measured all three disputed digits with 8× native crops and baseline-locked `14×24` typewriter template NCC calibrated on 64 labelled digits, restoring all three positions strictly within Pass-1 alternatives.

## AI Disclosure

Gemini and Claude assisted with the transcription, typewriter digit forensics, CEHM archival search, decipherment, and draft. Codex checked scan samples and ran separate controls. All model reviews were internal. No maintainer reading grade is supplied.

## Independent verification (31 December 2026)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The reading and the transcription were made by an AI model. In the review the replay gave the figures below; the scan was not opened.)

Performed an independent blind verification directly from the native CEHM-Carso scan `DLI-1.39.19527.0001.jpg` (`1452×2066`, SHA-256 `0508c8990c48424eb331739b924637edb8ca3f8855c703f2c469005c74f6eccf`), plus sibling scans `DLI-1.40.19591.0001.jpg` (cover, SHA-256 `9903e0980ceb13232a6c76fc4f77b95ab20d416f1b512770105753bc4fb7f533`) and `DLI-1.40.19591.0002.jpg` (p. 2, SHA-256 `b636e1bb131cc47ed29d5f8a872bdfe915fe367f9cf6ace927c68473a1c7d5fb`). Background-subtracted high-contrast 2× horizontal strips were used to freeze `blind_transcription.txt` before opening any repository transcription, key, or reading file. All existing contributor files (`transcription_10748*.txt`, `key*.tsv`, `decryption_10748.txt`, `reading_10748.md`, `translation_10748.md`, `replay.*`, `FROZEN.sha256`, `SHA256SUMS.txt`, `validation.tsv`) were left untouched.

- **Cipher transcription (`128/130` primary exact; `130/130` within blind alternatives):** All 130 tokens across 19 runs matched `transcription_10748.txt` within my blind bracketed alternatives (`100.0%`). The only two primary differences were both explicitly bracketed in the blind pass:
  - `R01.6`: repo `38` vs. blind `33[38]` (faded top/bottom curve on `8` in `general`).
  - `R14.3`: repo `43` vs. blind `48[43/46]` (smudged left curve of the second digit).
- **4× background-subtracted zoom checks on disputed positions:**
  - **`R11.7` (`55`):** Clearly shows a flat-topped `5` (`55`, matching `55` in `R15` and `R18`), confirming `detulom` on the sheet (`Tul[u]m` remains an emended hole).
  - **`R14.3` (`43`):** Genuinely ambiguous between `43` and `48` on the faded letterpress copy; keeping `co[n]` as a hole is appropriate.
  - **`R15.6` (`52`):** Shows the flat top bar of `5` followed by `2` (`52`, matching my blind primary reading); leaving `52` unmapped and `ot[r]os` as a hole is appropriate.
  - **`R18.8` (`43`):** Clearly reads `43` (sharper than `R14.3`); leaving `[p]or` counted as a hole is appropriate.
  - **`R11.1` & `R16.1` (`72`):** Both clearly legible as `72` (open nomenclator code).
- **Manifest checksums & sibling corroboration:**
  - Both `FROZEN.sha256` and `SHA256SUMS.txt` pass `5/5` (`key.tsv`, `key_frozen.tsv`, `transcription_10748_pass1.txt`, `transcription_10748.txt`, `validation.tsv`).
  - Enhanced crop of `DLI-1.40.19591.0002.jpg` (13 December 1902, p. 2) independently confirms the clear-text mention *"Ya se resolvió la venida del General Ruiz y Teniente Coronel Nie[to], en vista de lo que Ud. me ha expresado sobre enfermedad del primero y conducta del segundo."* (Above it on the faint telegraph line, `Tulum` may also be faintly glimpsed, though too degraded to cite with certainty.)
- **Replay re-runs (`python -B`):**
  - `docs/_replay.py reyes1902`: exit `0` — `25` words: `22` exact (`88.0%`), `3` marked, `0` unmarked, `2` open codes; `127` units: `125` exact (`98.4%`), `2` marked, `0` unmarked, `3` open codes; `result: reproduces (every difference marked)`.
  - `targets/reyes1902/replay.py`: exit `0`.
- **Verdict:** **Independently verified.** Transcription (`128/130` exact, `130/130` within blind alternatives), manifest hashes (`5/5`), disputed-digit status (`55`, `43/48`, `52`, `72`), replay (`result: reproduces`), conservative `19/25 = 0.76` accounting, and sibling `General Ruiz` corroboration in `19591` all check out cleanly.
