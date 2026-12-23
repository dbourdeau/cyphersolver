# Worklog: basset1944 (catalogue 6106)

- **2026-12-22: Sources & archival inspection:**
  - Read `catalogue.json` entry `6106` (*Raymond Basset (Gourmette) to the BCRA via St George Violet, 1 August 1944*) and checked `upstream/main` targets to confirm no existing folder covers `#6106` or Raymond Basset.
  - Downloaded full scans of `media 9312 verso` (809x1000 px), `media 9312 recto` (18 Sep 1942 Réseau Johnny slip + 22-column grid), and sibling `media 9317` (15 Aug 1944 Gourmette deciphered teleprinter slip, SHD `GR 28 P 5 49`) to local temporary storage outside git.
  - Downloaded and extracted the full text of the Musée de la Résistance en ligne notices (`9312`, `9317`), checked neighbouring museum media IDs `9308` to `9321`, and read Klaus Schmeh's 3 December 2021 Cipherbrain post and all 14 reader comments.
  - Identified header `A Z D 1` on sibling `media 9317`, providing direct contemporary archival confirmation that Gourmette used the SOE/BCRA A-Z (worked-out key) double-transposition system in August 1944, and confirming his plaintext conventions (`TOP` separator, spelled-out digits, parenthetical Morse alternatives `ESPLT(C)NS` / `HEU(K)RES`, initial 5-letter check group `HPESL`, closing `SAMUEL`).
- **2026-12-22: Independent visual transcription:**
  - Inspected `9312 verso` using zoomed header, body, right-margin, footer, and 3x upscaled crops of ambiguous groups (`SEUEO`, `NEEV(U)N`, `EIEBL`, `RFSLI`, `T(E)JELR`, `BAIMI`, `TFOMF`, `OFENN`, `QDNSN`, `UGOFJ`, `OTZNP`, `FRPES(D)`, and footer line 4 `QSL LDN`).
  - Wrote `targets/basset1944/A2398_77.txt` (58 five-letter base groups = 290 letters, documenting all headers, marginalia, the trailing `290` / `GR: 59` discrepancy, and the three Morse reception alternatives).
  - Verified 100% agreement (58/58 groups, 290/290 base letters) against ShadowWolf's 4 Dec 2021 Cipherbrain transcript.
  - Measured `A2398_77.txt` with `docs/_check_profile.py --measure --letters`: 290 tokens, 24 distinct letters, IC = 0.0736.
- **2026-12-22: Statistical diagnostics and controlled cryptanalysis:**
  - Loaded `lang/lm.py` (`fr-modern`, order 4, no spaces) and ran three progressive test suites (`attack1.py`, `attack2.py`, `attack3.py` in local scratch), then distilled the full deterministic verification suite into `targets/basset1944/solve_and_control.py`.
  - Confirmed high French-plaintext unigram correlation (Pearson $r = 0.9185$, cosine = 0.9600, IC = 0.07339, 42.55% vowels, $\chi^2 = 273.84$ vs uniform, flat periodic IC 0.0666–0.0794), ruling out OTP and polyalphabetic substitution and pointing to A-Z/WOK double columnar transposition of French plaintext.
  - Ruled out Affine/Caesar/Atbash, Vigenère/Beaufort (`p = 1..25`), MASC (planted `9317` control -3.0230 vs real -4.0711 inside 10 shuffles -4.1726 ± 0.1221, $z = +0.83$), Rail Fence, Route/Scytale, periodic block permutations (`p = 3..7`), contextual keywords, the 1942 recto 22-column key, and single columnar transposition (`W = 2..30`, both directions, planted controls recovering cleanly while real stays inside shuffled controls).
  - Demonstrated the same-key and two-key double-columnar power boundary: same-key SA recovers `W = 7` (-2.6567) on planted `9317` but loses power by `W >= 10` (-4.63), confirming that WOK-scale double transposition cannot be broken ciphertext-only without the silk key sheet, depth under `ERMAS`, or verified cribs.
- **2026-12-22: Packaging and validation:**
  - Wrote `NOTES.md`, `WORKLOG.md`, and `profile.json` (outcome `not read` / `not solved`, no `reading_review`).
  - Re-ran `solve_and_control.py` and all local validation gates (`docs/_check_profile.py`, `docs/_check_reading.py`, `docs/_check_terms.py`, and `_texts.reading_problems`).
