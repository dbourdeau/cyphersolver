# Sources (`medici1460_2353`, Catalogue #2353)

## Primary Archival Source
- **Repository:** Archivio di Stato di Firenze (ASF)
- **Fondo:** *Mediceo avanti il Principato* (MAP), filza **CXIX**, doc. **126** (old c. 127), recto (19 lines of sign cipher, bare — no gloss, no filed clear text, no clear address or date).
- **ASF MAP record:** `https://archiviodistatofirenze.cultura.gov.it/map/ricerca/ricerca-su-filza/?f=119&d=126&c=`
- **ASF IIIF Image (`1120 × 827` px):** `https://archiviodistatofirenze.cultura.gov.it/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mediceo_avanti_principato/00100119/A0000296.ptif/full/full/0/default.jpg`
- **Archival image policy:** No archival images are committed to this repository.

## Key-Sheet & Parallel Archive Checks (Negative)
Before breaking `#2353` ciphertext-only, the following Florentine key-sheet collections were inspected visually and confirmed NOT to match MAP CXIX 126:
1. **ASF MAP CXIX, docs. 115–125 and 127** (twelve key sheets of Lorenzo de' Medici's chancery, c. 1478–1492, filed in the same filza).
2. **ASF MAP LXXII, docs. 178–188** (eleven Medici key sheets, including 1425/1430 Averardo de' Medici keys and 1480s Laurentian keys).
3. **Gabbrielli Vol. 1** (51 Renaissance Italian key sheets, `58-1` through `58-51`).
4. Cyphersolver ASF sweep inventories (`research/sweep_2026-11_asf_florence*` and `sweep_2026-11_asf_map_paging*`).

## Language Model & Lexicon Sources
- **20-letter Renaissance Italian 4-gram model (`V=U`, `J=I`):** Built from `672,088` characters of 15th/16th-century Italian diplomatic letters already present in this repository's `targets/` folder.
- **Independent holdout lexicon (`verification/lexicon_it.txt`):** Generated directly from `lang/lexicons/it.json.gz` (all words `>= 4` letters plus `v→u` orthographic variants, `86,886` entries).
