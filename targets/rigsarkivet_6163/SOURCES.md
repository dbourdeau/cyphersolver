# Sources & Provenance — Catalogue #6163 (`targets/rigsarkivet_6163`)

No archival images are committed to this repository. All archival material is cited directly below.

## 1. Target Cipher Document (Bare, Unglossed)
- **Cyphersolver Catalogue:** `#6163` (Class C, Sweden, 1716–1718).
- **Archive:** Rigsarkivet (Copenhagen), *Tyske Kancelli, Udenrigske Afdeling, Opsnappede svenske breve fra Store Nordiske Krigs tid* (Daisy `3137642`), physical volume 5, bundle F (cf. register entries nos. 70–84, *"1717, Haag, S. Preis, brev i chiffer / brev delvis i chiffer"*, to von Müllern).
- **Published Facsimile:** ArkivDigital NAD `DK/RA/301`, volume 8 (1716–1718), image 3850 (`AID v258798.b3850`), public facsimile crop published by ArkivDigital (Niklas Hertzman, 16 June 2015, https://www.arkivdigital.se/blog/bildmaterial/uppsnappade-brev-fran-stora-nordiska-kriget).
- **Rigsarkivet Register Scans Consulted:** Arkivalieronline `epid=18484845#237826,45186871` (bundle E cipher keys) and `45186872` (bundle F, Preis → von Müllern 1717 cipher letters).

## 2. Contemporary Glossed Sibling Key Sources (Public Domain Mark 1.0)
All `W` key entries in `verification/key_v1.tsv` and `key_mullern_1715.tsv` were extracted strictly from contemporary interlinear Swedish decipherments in Riksarkivet (Stockholm) IIIF volumes — with zero exposure to `#6163` prior to the RFC 3161 freeze of `MANIFEST_v1.sha256`:
- **Riksarkivet, *Diplomatica Anglica*, `SE/RA/2102/I/26/214`** (*Brev från ombudsrådet von Müllern till residenten/ministern Carl Gyllenborg, 1711–1716*), IIIF series **`40006088`** (`https://lbiiif.riksarkivet.se/arkis!40006088/manifest`, Public Domain Mark 1.0):
  - **Key training images (20 pages):** `108` (L/R), `109` (L/R), `110` (L/R), `114` (L/R), `118` (L/R), `122` (L/R), `124` (L/R), `133` (L/R), `141` (L/R), `146` (L/R), `147` (L), `148` (L, duplicate of `146` L confirming zero-shift and letter homophones).
  - **Held-out contemporary-glossed verification images (`PROTOCOL_v2`, untouched during key building):** `115` (L) and `132` (L).
- **Riksarkivet, *Diplomatica Hollandica*, `SE/RA/2109/I/26/301`** (*Brev från ombudsrådet von Müllern till envoyén Johan Palmquist, 1710–1715*), IIIF series **`40006086`** (`https://lbiiif.riksarkivet.se/arkis!40006086/manifest`, Public Domain Mark 1.0):
  - **Key training images (3 pages):** `146` (R), `147` (L), `152` (R).

## 3. Lexicon & Checksums
- **Swedish Lexicon (`verification/lexicon_sv_v1.txt`):** Exported verbatim (20,156 words) from Cyphersolver's `lang/lexicons/sv.json.gz` (SHA-256 `a7454c77c1e3306434bb768af8cbe0176db3a99ee1573d9d317f31bc1f255ab9`).
- **Blind Dual-Reader Transcription (`transcription_6163.txt`):** Transcribed 100% blind on 9 Dec 2026 in two independent passes (`bare_A` vs `bare_B`: `1672/1680 = 99.52%` exact digit agreement) and reconciled (`bare_D`) before any key was identified. `verification/holdout_v1.txt` uses raw untouched `bare_A`.
