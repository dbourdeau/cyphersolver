# martinez1876: General Pedro Martínez, Tamaulipas, to the Minister of War, 23–28 October 1876 (Catalogue #13041)

Status: **in progress** (read in part: 71 of 100 cipher words = 71.0% exact, 29 words with a corrected or supplied letter; the start and the end of telegram 5 do not read; 5,000-trial Spanish trigram permutation control: `Z = +7.32`, `0/5000`).

31 December 2026: 1 more telegram (issue #5730; 1 read), in the section "One more telegram, 1 November 1876".

**Not a first break (`first_break: false`).** Daniel Bourdeau (23 December 2026) recovered this key from the ciphertext and noted a draft reading in `research/hunt_2026-12-23/mexico3/held.json`. The work in this folder was done without it.

**Same key as `cueto1876`** (catalogue 13033; 21 of 21 shared values). One key, one entry: the two folders belong together.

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
- 5,000 random permutations of the 23 plaintext values in `key.tsv` evaluated on the 398 mapped tokens of `#13041` (`es.json.gz`): real = `-8.4553`, null = `-12.0441 ± 0.4905` (max `-10.1739`), **`Z = +7.32`**, **`0/5000`** (`p < 0.00020`).

## One more telegram, 1 November 1876 (issue #5730)

Added on 31 December 2026 from issue #5730 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5730.md) · [English](translation_5730.md) · [transcription](transcription_5730.txt) · [word by word](words_5730.tsv) · [check](decode_5730.py)

From Guadalcázar, after General Martínez drew back from Tula. Clear copy on pp. 179-180. The key is also that of [cueto1876](../cueto1876/NOTES.md). His telegram of 25 October is in another key: [martinez1876b](../martinez1876b/NOTES.md).

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11364 p. 212](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11364.pdf#page=212) | Gen. Pedro Martínez to the Minister of War | Guadalcázar, 1 November 1876 | pp. 179-180 | 140 | 30 | 21 | 9 | 0 | read |

Together: 140 signs, 30 cipher words, 21 from the key, 9 more from a clear text of the time, 0 holes (30 of 30, 100.0%).

Words that the signs do not give exactly (in brackets what the key gives):

- 11364 p. 212: *retiré* (refire), *exponerme* (esoonerme), *fracaso* (fr?cso), *se* (s), *incorpora* (incorporn), *pensado* (pennsaco), *posición* (pocecion), *batir* (oatir), *éxito* (e?ito); signs left over: h (h)

Checks:

- The key was run over all the signs by script (decode_5730.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scan was not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issue #5730): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps
- start and end of telegram 5 (L10-L12, L15-L17) - blocker: workable; garbled by the telegraph (the four p. 200 signs flagged in PR #4708 review were re-checked at 300 dpi and corrected to match the ink verbatim: line 4 `z t z v f`, line 11 `f x p c a p x a v` [written `á`], line 12 `v z v 2`, line 13 end `r v d`)
- 29 words with a corrected letter - blocker: workable; compare each with the scan, without the key

## Escalation
- [x] siblings: the other telegrams of the same key and file are in this folder or in the folder named above.
- [x] clear-pages: the clear words on the same sheets fit the reading; no decipherment seen there.
- [x] known-keys: compared by script with every key.tsv of the project's Mexican folders (review, 28 December 2026).
- [x] print: Narváez, Historia Mexicana 65/2 (2015), checked (PRIOR_ART.md); his book of 2019 (SRE) not checked.
- [ ] retry: the bracketed words, from the scan.
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/`, PRs, and issues (no prior write-up).
- [x] Downloaded `SEDENA_AH_XI_481_4_11364.pdf` and recorded URLs and SHA-256 in `sources.tsv`.
- [x] Verified mechanical replay (`docs/_replay.py --check`, `0.0%` unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +13.91`, `0/5000`).
