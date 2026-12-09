# Preregistered Analysis Plan: Höpken & Carleson (Constantinople) to Chancery President Carl Gyllenborg — Bare Dispatches of 1/12 September 1741 (Cyphersolver Class A #2248)

**Date:** 2026-12-09  
**Author:** Viktor Kvant (`@Precatio`, ORCID `0009-0005-3886-6007`)  
**Archive:** Riksarkivet, *Diplomatica Turcica*, `SE/RA/2119/2119.1/I/9/27` (*Brev till kanslipresidenten, Jul–Dec 1741*, `R0003636`, Public Domain Mark).  
**Cyphersolver Open Target (Class A):** `#2248` (`open`: bare pages `00090–00095L`, glossed `00008`, `00134–00136`).

## 1. Zero-Contamination & Scope
- Strictly **zero access** to any external `targets/hopken1740/` key or reading files. All keys are reconstructed purely from Riksarkivet IIIF public-domain scans of `R0003636` itself.
- **Bare Targets (never previously transcribed or read):**
  - **Dispatch A (1/12 Sept 1741, signed `C. F. v. Höpken` & `Ed. Carlson`):** `R0003636_00094R` (15 bare lines) + `00095L` (5 bare lines).
  - **Dispatch B (1/12 Sept 1741, rushed courier postscript, pages 6–7):** `R0003636_00093L` (17 bare lines) + `00093R` (15 bare lines).
- **Glossed Rosetta Stone Training & Held-Out Leaves (same volume `R0003636`):**
  - Training leaves: `00008L`, `00008R`, `00134L`, `00134R`, `00135L`, `00135R`, `00136L`.
  - Strictly held-out glossed validation leaf (**Gate 1**): `00136R`.

## 2. Paleographic Protocol
- Independent dual blind transcription (`Reader A` vs `Reader B`) on the bare dispatches (`00094R`, `00095L`, `00093L`, `00093R`) from 2400px IIIF half-page scans, adjudicated into gold corpus `bare_D.tsv`.
- Independent transcription of the glossed Rosetta Stone leaves (`00008`, `00134–00136`) into `glossed_D.tsv` for zero-seed variable-length EM reconstruction (`1000–1899` 4-digit syllabary & nomenclator).

## 3. Cryptanalytic & Validation Gates (`seed = 20261209`, `sv18`)
1. **Gate 1 (Strictly held-out `00136R`):** Train variable-length EM strictly on `00008 + 00134 + 00135 + 00136L`, freeze, evaluate blind on `00136R` (`Cov`, `SM`, 1,000-perm `sv18` `z >= 5.0`, `p < 0.001`).
2. **Gate 2 (Bare Dispatch A `00094R–00095L` & Bare Dispatch B `00093L–R`):** Run 1,000 frequency-preserving random permutations (`seed = 20261209`) under our 18th-century Swedish 5-gram model (`sv18`); pass criterion `1,000/1,000` beaten (`p < 0.001`, `z >= 5.0`) on each dispatch.
3. **Honest Hole Accounting:** All unseen 4-digit codes not uniquely constrained by glosses or unambiguous alphabetical/contextual bounds stay explicitly marked `[NNNN]` and counted as holes via `chiffer.cyphersolver_check.rakna_chifferord`.
