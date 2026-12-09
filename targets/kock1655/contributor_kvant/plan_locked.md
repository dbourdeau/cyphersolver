# Preregistered Analysis Plan: Commissioner Johan Kock in Danzig to King Karl X Gustav (May–September 1655)

**Date:** 2026-12-09  
**Author:** Viktor Kvant (`@Precatio`, ORCID `0009-0005-3886-6007`)  
**Archive:** Riksarkivet, *Diplomatica Polonica, Kommissarien Johan Kock, Brev till Kungl. Maj:t*, `SE/RA/2115/II/3/249` (`R0003208`, Public Domain Mark).  
**Cyphersolver Open Targets (Class B, Swedish, untouched):**
1. **`#6182` (19 May 1655):** `R0003208_00200R` (2 bare cipher spans) and `00201L` (1 bare cipher span; two faint pencil letters ignored).
2. **`#6183` (8 September 1655):** `R0003208_00289L` (4 lines of bare cipher).
3. **`#6181` (22 September 1655):** `R0003208_00297L`, `00297R`, `00298L`, `00298R` (extended bare cipher spans throughout the dispatch).

## 1. Paleographic Protocol (Independent Dual Blind Transcription)
- Two independent readers (`A` and `B`) transcribe all bare cipher tokens and surrounding Swedish clear-text anchors on `#6182`, `#6183`, and `#6181` directly from `data/kock_1655/crops/` (`1.6x` upscaled 2400px IIIF crops) and `data/kock_1655/halves/`, without seeing each other's files.
- Separately, two independent readers (`GA` and `GB`) transcribe the glossed neighbor dispatches in the same volume (`00292L`, `00299R`, `00300L`, `00300R`, `00301L`, `00301R`) with both cipher tokens and period interlinear glosses.
- Every token disagreement between `A` and `B` (and `GA` and `GB`) is adjudicated visually against enlarged crops before cryptanalysis, producing frozen gold corpora `kock_bare_D.tsv` and `kock_glossed_D.tsv`.

## 2. Cryptanalytic & Validation Protocol (`seed = 20261209`)
1. **Gate 1 — Strictly Held-Out Glossed Validation:** Reconstruct the letter matrix (`<= 115`) strictly via zero-seed alignment / EM on glossed training leaves (`00292L`, `00299R`, `00300L`, `00300R`) and evaluate **frozen** on strictly held-out glossed leaves (`00301L`, `00301R`), measuring `SM` and `1,000`-permutation `sv17` `z`-score (`p < 0.001`).
2. **Gate 2 — Structural Matrix Audit (1648–1657 Chancery DNA):** Test whether Kock's letter key conforms to a clean 3-row `+37/+28` homophonic chancery matrix and compare directly (zero-shot / overlap) with published **Cantersten 1648** (`10.5281/zenodo.24899808`) and **Lilliecrona 1657** matrices.
3. **Gate 3 — Independent Blind `sv17` Confirmation & 1,000-Permutation Validation on All 3 Bare Targets (`#6181`, `#6182`, `#6183`):**
   - Run 1,000 frequency-preserving random permutations (`seed = 20261209`) under our historical 17th-century Swedish 5-gram model (`sv17`) separately on each bare target `#6181`, `#6182`, and `#6183`.
   - Pass criterion: `p <= 0.001` (`1,000/1,000` beaten, `z >= 5.0`) on every target.
   - All unidentified 3-digit nomenclator codes (`>= 120`) without unambiguous context or gloss attestation must remain honestly marked `[NNN]` and counted as holes in Cyphersolver word counts.
