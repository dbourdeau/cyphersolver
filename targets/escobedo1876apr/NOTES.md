# escobedo1876apr: General Mariano Escobedo (via A. López de Nava) to General Ceballos, 6 April 1876 (Catalogue #13030)

Status: **in progress** (read in part: 10 of 14 cipher words = 71.4% exact, 4 words corrected; 64 of 66 letters have a value; 5,000-trial Spanish trigram permutation control: `Z = +4.95`, `1/5000`).

**Not a first break (`first_break: false`).** Daniel Bourdeau (23 December 2026) recovered this key from the ciphertext and noted a draft reading in `research/hunt_2026-12-23/mexico/held.json`. The work in this folder was done without it.

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/10833`, PDF p. 631, via Memórica México.
- **Image conditions:** Clean 220 DPI render and zoomed crop of the Zacatecas state telegraph form; linked by URL and SHA-256 in `sources.tsv`, not copied into this repository.

## Cipher System & Key Recovery
- **System:** Simple 1-to-1 monoalphabetic letter substitution titled *"Clave gral. Martínez que tiene el Teniente Montes de Oca"*, with `vv` (written `w` once at the start of line 2) acting as an explicit word divider. Several letters are self-mapped (`a, e, i, m, n, r, t`), while others are permuted (`f=u, g=s, j=p, k=o, ñ=l, p=j, u=f, v=d, x=c`).
- **Recovery:** Recovered directly from the ciphertext and surrounding clear Spanish clauses (*"Dispone el C. Presidente que por camino mas corto, ... inmediatamente marche gral Martinez ... a Zacatecas"*).

## Clerk Slips & Transcription Doubts
- **L1 tokens 10–11 (`v, o`):** Clearly written `v, o` between `Matamoros` and `k, z, f, j, a, v, k` (*o[c]upado*); `v`=`d` and `o` is unmapped in `key.tsv`. Context requires *fue* (*"Matamoros [fue] ocupado por Porfirio el 2 del actual"*), indicating a 2-letter telegraphic/clerk corruption.
- **L1 token 13 (`z` in `k z f j a v k`):** Clerk slip for `x`=`c` in *o[c]upado*; left unmapped in `key.tsv`.
- **L3 token 1 (`j` in `j f e` = `[q]ue`) and token 9 (`g` in `p f x g i j i ñ a` = `Juc[h]ipila`):** Single-letter slips or polyphonic reuses of `j`=`p` and `g`=`s`, bracketed in `reading.md`.
- **L4 final token (`á`):** Written with an acute accent on the scan (`a` in *columna*); normalized to `a` in `transcription.txt`.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 16 plaintext values in `key.tsv` evaluated on the 64 mapped letter tokens of `#13030` under the embedded Spanish character-trigram log-likelihood model: real = `-9.3850`, null = `-9.7396 ± 0.0716` (max `-9.3818`), **`Z = +4.95`**, **`1/5000`** (`p < 0.00040`).

## Remaining gaps
- four words with a corrected sign ([fue], o[c]upado, [q]ue, Juc[h]ipila) - blocker: workable; the four signs need a second look on the scan, noted down before the key is used

## Escalation
- [x] siblings: no other text in this key was found among the project's Mexican folders (review, 28 December 2026).
- [x] clear-pages: the clear words on the same sheets fit the reading; no decipherment seen there.
- [x] known-keys: compared by script with every key.tsv of the project's Mexican folders (review, 28 December 2026).
- [x] print: Narváez, Historia Mexicana 65/2 (2015), checked (PRIOR_ART.md); his book of 2019 (SRE) not checked.
- [x] retry: 300 dpi blind re-check of all four bracketed words on `10833 p. 631` (2026-12-29) confirmed every sign matches the ink verbatim: L1 `[fue]` is clearly `v, o,`; L1 `o[c]upado` is clearly cursive `z,` with lower loop (distinct from crossed `x,`); L3 `[q]ue` is clearly `j,` (downstroke + left descender loop, identical to `j,` in *por*/*Porfirio*/*Juchipila*, lacking the closed oval of `q` in clear *que* on the same line); L3 `Juc[h]ipila` is clearly `g,` (closed oval + straight descender loop, identical to `g,` in `e, g,` four tokens earlier). Zero transcription errors.
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, PRs, and issues (no prior write-up).
- [x] Downloaded `SEDENA_AH_XI_481_4_10833.pdf` and recorded URL and SHA-256 in `sources.tsv`.
- [x] Verified mechanical replay (`0.0%` unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +4.95`, `1/5000`).
