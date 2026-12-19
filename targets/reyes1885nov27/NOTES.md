# Cryptanalytic Notes — Catalogue 10747 (`targets/reyes1885nov27`)

- **Archival Identification & Catalogue Correction**: Although catalogued under Coahuila, sister sheets `DLI.3.417.1`, `3.423.1`, `3.465.1`, `3.505.1`, and `3.538.1` prove this dispatch reports the **Nuevo León** legislative self-dissolution crisis that led to Reyes's appointment as provisional Governor of Nuevo León in December 1885.
- **1885 vs. 1886 *Clave del Sr. Presidente* Step-Shift Law (`Δ_L`)**: In 1885 each initial letter began at a round hundred (`A=400, B=800, C=1000, D=1700, E=2300, F=2800, G=3100, H=3200, I=3400, J=3800, L=4000, M=4200, N=4600, O=4700, P=4900, Q=5600, R=5700, S=6200, T=6600`, syllabary `100-395 = 1886 - 50`). In February 1886 Chousal closed the inter-letter reserve gaps while preserving internal word order identically (`1487 - 61 = 1426 conocimiento`, `2932 - 182 = 2750 forma`, `3134 - 276 = 2858 gobernador`, `3672 - 371 = 3301 inteligencia`, `5086 - 717 = 4369 persona`, `6302 - 888 = 5414 senado`).
- **Deliberate Revisions Between Rough Draft and Cipher**: Reyes changed `Gbno` to `3134` (`Gobernador`, vs. `3136 = Gobierno`) and `escrito` to `4748` (`ocurso`, externally proved twice on `DLI.3.525.1`), matching Mexican Senate constitutional procedure.

## Remaining gaps
- None (text read in full; minor marked transmission/orthographic differences are documented in `reading.md` / `replay.tsv`).

## Transcription doubts
- `10747`: All 13 cipher spans (13 numerical groups plus 2 quintales plural operators qqs = 15 tokens) and clear framing text transcribed from CEHM pages 1-2.

## Escalation
- [x] siblings: checked neighbouring archival records and related Cyphersolver targets (see `PRIOR_ART.md` and `sources.tsv`).
- [x] clear-pages: checked all clear headers, marginalia, and contemporary translations/glosses on the archival scans.
- [x] known-keys: checked published/sibling keys and historical reference tables.
- [x] print: checked published editions and catalogue prior art (`PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`docs/_replay.py --check`) and statistical controls (`control.py`).
- [x] retry: re-checked ambiguous glyphs/codes against enlarged scan crops.
- [x] physical: none (read in full).

## Relation to `reyes1885` (PR #2670) & `diaz1886`
- Separate catalogue entry (`10747`, `DLI.3.409.1`, 27 Nov 1885) using the 1885 codebook distinct from `targets/diaz1886` (1886 edition). Visual verification of the primary scan `DLI.3.409.1.0001.jpg` confirms that all four codes (`3672 inteligencia`, `4542 multitud`, `5466 provisional`, `6555 suscrito`) are **directly attested in Reyes's boxed clear-text draft written immediately above the ciphered paragraph on Page 1** (*"estan en la inteligencia ... pidiendo Gbno provisional ... irá suscrito por multitud de personas"*), in addition to matching the exact 1885-to-1886 alphabetical step shift.
