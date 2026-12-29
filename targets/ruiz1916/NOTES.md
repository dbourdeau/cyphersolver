# Notes — ruiz1916 (Catalogue #12999)

Status: read in part. 8 of 13 cipher words come from the key (61.5%). The other five are word codes used once each; without the code list they stay open.


## Source & Context
- **Archive**: Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/320, tomo I, PDF pp. 99-100 (folios `000096`-`000097`).
- **Date**: Received 12 November 1916 (stamped).
- **Correspondents**: Major L. G. Ruiz (Veracruz) to Col. Salvador Herrejón (Chief of Railway Security Forces, Mexico City).

## Cipher Structure
- **Type**: Two-figure homophonic letter substitution (`20`-`99`) combined with a small set of two-figure nomenclator word codes (`00`-`19`).
- **Extent**: 79 numbers in 10 runs (74 for letters + 5 nomenclator tokens `07`, `09`, `12`, `17`, `19`), using 27 distinct numbers.
- **Homophone pattern**: Every recovered homophone group shares a tens digit and steps by `±3` or `±6`:
  - `26, 29 = e`
  - `36, 39 = a`
  - `52, 58 = r`
  - `72, 78 = s`
  - `73, 76, 79 = c`
- **Geography**: `Varas` (Paso de Varas) and `Chichicaxtle` are consecutive stations on the Ferrocarril Interoceánico between Veracruz and Jalapa (Puente Nacional, Veracruz).
- **Open nomenclator codes (`< 20`)**: Five single-occurrence codes (`07`, `09`, `12`, `17`, `19`) stand for whole words/concepts (contextually casualties in `ocho [07] y siete [12]`, an agent/qualifier before `dispersos`, and lost equipment in `del [17] y [19] perdido`). Because each appears once without an external codebook, they are left open (`None` in `replay.py` and `[..]` in `reading.md`).

## Remaining gaps

- word codes 07, 09, 12, 17, 19 - blocker: no-key-material; each stands once; no code list and no second telegram in this key is known. By the sense 07 and 12 are kinds of losses, 17 and 19 lost things.

## Escalation

- [x] siblings: the author looked in exp. XI/481.5/320 and found none.
- [x] clear-pages: the author names no clear copy; the neighbouring pages were not searched page by page in the review.
- [x] known-keys: compared by script with 659 key files of the repository on 28 December 2026; none fits.
- [x] print: the notes of the author and one repository search; no printed text was found.
- [x] key-rebuild: every number in the text has a value, except those listed above.
- [x] retry: the marked places were looked at again.
