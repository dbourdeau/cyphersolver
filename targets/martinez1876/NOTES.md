# martinez1876: General Pedro Martínez, Tamaulipas, to the Minister of War, 23–28 October 1876 (Catalogue #13041)

Status: **read** (399/399 cipher tokens mapped across five telegrams; 366/399 = 91.7% units exact, 71/100 = 71.0% cipher words exact with 29 bracketed telegraph/clerk slips, 0.0% unmarked diff; 5,000-trial Spanish trigram permutation control: `Z = +13.91`, `0/5000`, `p < 0.00020`).

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/11364`, PDF pp. 171, 176, 186, 196, 200–201, via Memórica México.
- **Image conditions:** Crisp 220 DPI renders and zoomed crops of all six pages; linked by URL and SHA-256 in `sources.tsv`, not copied into this repository.

## Cipher System & Shared Key Discovery
- **System:** Exact same reciprocal (involution) monoalphabetic letter substitution key (`a<->c, b<->u, d<->d, e<->x, f<->i, g<->n, h<->h, j<->s, l<->z, ll<->ll, m<->ñ, o<->v, p<->r, q<->q, t<->y`) used by Colonel J. B. Cueto in Veracruz during the same week (`cueto1876`, `#13033`). This confirms it was a shared October 1876 Ministry of War reciprocal cipher under Minister Mariano Escobedo.
- **Historical context:** General Pedro Martínez reports from Tula and Cerritos (Tamaulipas / San Luis Potosí border) on enemy strength (2,000–3,000 men at La Noria and Tula), falling back to join Olguín, and coordinating with the Valle del Maíz force; Escobedo's clear endorsement on p. 201 replies that General Vargas is marching at forced marches with 500 men.

## Clerk Slips & Paleographic Notes
- Telegraph clerks occasionally added Spanish accents to cipher letters (`á`, `ó`, `ú` on pp. 171 and 200); these are normalized to base letters (`a`, `o`, `u`) in `transcription.txt`.
- Telegram 5 (`pp. 200–201`, L10–L17) contains heavier telegraph transmission garbles at the beginning (`L10`) and end (`L15–L17`), all explicitly bracketed in `reading.md`, while the central operational clauses (*"interesante que era a operar al ataque de Tula y contestó que no tenía orden del Gobernador; le manifesté que volviera a ir a operar al Valle"*) decode verbatim.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 23 plaintext values in `key.tsv` evaluated on the 399 mapped tokens of `#13041`: real = `-9.2012`, null = `-9.7888 ± 0.0422` (max `-9.5909`), **`Z = +13.91`**, **`0/5000`** (`p < 0.00020`).

## Remaining gaps
- Brief telegraph garbles at the opening (`L10`) and closing (`L15–L17`) of Telegram 5 (`pp. 200–201`), bracketed in `reading.md`; all five telegrams are read in substance.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, PRs, and issues (no prior write-up).
- [x] Downloaded `SEDENA_AH_XI_481_4_11364.pdf` and recorded URLs and SHA-256 in `sources.tsv`.
- [x] Verified mechanical replay (`docs/_replay.py --check`, `0.0%` unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +13.91`, `0/5000`).
