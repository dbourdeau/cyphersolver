# WORKLOG — plata1879 (catalogue #11499)

- **2026-12-23:** Checked existing 1878–1879 AHSEDENA targets in `upstream/main:targets` (`canales1878`, `diezgutierrez1878`, `diezgutierrez1878b`, `enriquez1879`, `mierteran1879`, `patino1878`, `trevino1878`, `trevino1879`). None use Abraham Plata's 1879 mixed system, so created new target folder `targets/plata1879/`.
- **2026-12-23:** Downloaded `SEDENA_AH_XI_481_4_11959.pdf` (179 pages, 30.9 MB) locally (not committed). Rendered PDF p. 21 at 250–700 dpi and generated 6 contact sheets covering all 179 pages.
- **2026-12-23:** Identified ~25 cipher telegrams and companion decipherment slips across the folder and rendered 62 key pages for inspection.
- **2026-12-23:** Reconstructed all three cipher layers from the companion slips:
  1. `132–160` number-for-letter cipher (26 entries);
  2. Reversed letter-for-letter substitution (`ll=r, ch=e, y=c, ...`, 23 entries incl. variant `u=i`);
  3. Alphabetical ~170–1,950 code numbers (35 entries) and code words (55 entries: 47 words + 8 tentative inflection/unit markers).
- **2026-12-23:** Checked neighboring February 1879 pages (pp. 19–25, 29, 31, 33). Found Col. J. Garibay's 9 Feb 1879 telegram on p. 20 immediately preceding p. 21 (*regresé de los Distritos del Sur del Estado*).
- **2026-12-23:** Ran web searches for the code words and Roberto Narváez's papers; no published copy of this codebook was found.
- **2026-12-23:** Wrote `transcription.txt`, `key.tsv`, `decode.py`, `validation.tsv`, `reading.md`, `translation_en.md`, `NOTES.md`, and `profile.json`. Ran `decode.py --write` (20/27 = 74.1% cipher tokens firmly decoded, 22/27 = 81.5% incl. `15 centavos`; 6/11 = 54.5% cipher words firmly read; alphabetical concordance 0.9444, `z = 5.92`, `p = 0.00010` over 10,000 shuffled permutations, zero cross-letter inversions).
