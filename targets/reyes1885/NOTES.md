# Bernardo Reyes to Porfirio Díaz, 1885 Codebook Telegrams (Catalogues 1446 & 10747)

Status: read in part (71 of 98 cipher words read across four 1885 codebook telegrams = `72.4%` using the unified `key_1885.tsv` and the 1885/1886 per-initial-letter shift law against `targets/diaz1886/KEY_FROZEN.tsv`). Cervantes's two-digit telegram `DLI.2.333.1` was split off on 21 Dec 2026 into `targets/cervantes1885/` (see section 1a).

## 1. Series consolidation (Catalogues 1446 & 10747)
- Per `#2495` point 5 and your 20 Dec review comments on `#2670` and `#2774`, this folder keeps **one shared 1885 codebook key** (`key_1885.tsv`) covering both catalogue `1446` (`DLI.2.283.1`, `DLI.2.292.1`, `DLI.2.299.1`) and catalogue `10747` (`DLI.3.409.1`, Reyes to Díaz, 27 Nov 1885, folded in from `#2774`).
- `DLI.4.649.1` uses the 1886 codebook and its clear draft is `DLI.4.648.1` (`targets/diaz1886/KEY_FROZEN.tsv`); it is excluded from counts here and is not a document of this target (section 1a).
- Write-up (21 Dec 2026): `docs/reyes1885.html` covers the four 1885 codebook telegrams only. No CEHM image is reproduced (the site reserves all rights); the page links the scans.

## 1a. One key, one entry (split of 21 Dec 2026)
- The round-20 review found that `profile.json` still listed two documents that are not in the 1885 code, and that both showed under "Full texts" on the new page. They were split out on 21 Dec 2026 (decided by Claude, to whom Daniel Bourdeau had delegated the round's decisions). Each document was checked against the key:
- **`DLI.2.333.1`** (Gen. Julio M. Cervantes, Saltillo, to Reyes, 18 Nov 1885): runs of two-digit numbers 1-86 joined by dots, a letter substitution with homophones (`key_cervantes_2digit.tsv`: `e` = 2, 11, 17; `a` = 7, 14, 23), not the 1885 code of three-digit syllables and four- and five-digit words. A different key, so it moved with its transcription, its key and its coverage check to **`targets/cervantes1885/`** (`Status: attempted, open`; two of eight runs read, no page). Catalogue `1446` was already narrowed to it on 21 Dec 2026.
- **`DLI.4.649.1`** (Reyes to Díaz, 15 Apr 1886): a message of 40 code groups in the 1886 table, with its word-for-word clear draft `DLI.4.648.1`. It is a cipher message, not a key table, so it is not key material of the 1885 code either: its key is the 1886 table, which has its own entry, `targets/diaz1886/`, and its `KEY_FROZEN.tsv` already cites the pair `DLI.4.649.1:p1->4.648.1:p1` as evidence. A new folder would split the 1886 key over two entries, so none was made. It left `documents` and `outcome.texts`; its transcription `texts/DLI.4.649.1.txt` stays here as context only (`key_1885.tsv` cites it once, for the *cuarenta y tres centavos* subjunctive marker), and `sources.tsv` marks it "context only".
- `key_1885.tsv` is unchanged: its rows that name *Cervantes* are the general's name spelled in the 1885 syllables (`DLI.2.300.1`), not his two-digit key. The four telegrams' counts (71/98) do not change.

## 2. The 1885/1886 shift law (`key_1885.tsv` vs `targets/diaz1886/KEY_FROZEN.tsv`)
- Every confirmed 3-digit syllable code in the 1885 codebook equals its 1886 `KEY_FROZEN.tsv` code shifted by **`-50`**.
- Every confirmed 4-digit word code in the 1885 codebook equals its 1886 `KEY_FROZEN.tsv` code plus a constant per initial letter (`a: -48, b: +31, c: +61, d: +61, e: +135, f: +182, g: +276, h: +287, i: +365, j: +401, l: +561, m: +589, n: +626, o: +637, p: +717, q: +806, r: +881, s: +888, t: +913`).
- Applying this shift law to all open codes in `DLI.2.283.1`, `DLI.2.292.1`, and `DLI.2.299.1` and accepting **only** values confirmed by the surrounding Spanish sentence yields **28 `shift` entries** (each recorded with `confidence = shift` and its 1886 code in `key_1885.tsv`), resolving:
  - **`DLI.2.283.1` (12/19 words = 63.2%):** *guardar sus pocos elementos á todo trance*.
  - **`DLI.2.292.1` (21/33 words = 63.6%):** *por decreto de hoy manda suspender ... generales de elección en los `[4548]` donde consiguió triunfo la oposición*; *Si lo cree conveniente, es el momento de obrar ... personalmente obrar ... hombre*.
  - **`DLI.2.299.1` (25/33 words = 75.8%):** *un general = Cisneros ... dadas por el otro ... tengo noticia de que Cisneros an[da] preparando ... ya mandó á alguien ... procederé luego en su contra ... proceder de lleno contra la gente de Lampazos*.
  - The chain `251-364-N-144-366-243-297-311` (*lleva N. Dávila para*, `DLI.2.283.1`) rests on four shift values alone and stays bracketed and counted as a hole in `reading.md`.
  - **`DLI.3.409.1` (13/13 words = 100.0%, cat. 10747):** anchored by Reyes's boxed draft above the 8 coded lines.
- **Cervantes two-digit cipher (`DLI.2.333.1`):** a separate key, moved to `targets/cervantes1885/` (section 1a).

## Remaining gaps
- Open 1885 codebook groups absent from `targets/diaz1886/KEY_FROZEN.tsv` (`1446`, `3689`, `11448`, `454`, `6369`, `4945` in `2.283.1`; `11400`, `2558`, `4548`, `571`, `2657`, `5335`, `3148`, `2527`, `5280`, `11725`, `7261`, `12036` in `2.292.1`; `11754`, `164`, `1144`, `4061`, `1232`, `9503`, `1900`, `2311` in `2.299.1`) - blocker: no-key-material; these 4- and 5-digit groups do not appear in the 1886 frozen key and require additional 1885 Reyes–Díaz cipher/clear pairs.

## Transcription doubts
- `366-250-310-312-110` (`DLI.2.283.1`, Villarreal syllable chain) - read: `Villarreal` (struck and corrected on the CEHM scan); checked: image, decode, parallel minute `DLI.2.283.2`.
- Struck `Hoy` and `del` at start of coded lines (`DLI.3.409.1`, cat. 10747) - read: omitted/struck by clerk on the sheet; checked: image, decode, boxed draft on `DLI.3.409.1`.
- Struck group before `3134` (`DLI.3.409.1`, cat. 10747) - read: cancelled before `3134` (*Gobernador*); checked: image, decode, boxed draft on `DLI.3.409.1`.

## Escalation
- [x] siblings: inspected neighbouring CEHM records (`DLI.2.283.2` clear parallel minute, `DLI.2.284.1`, `DLI.2.292.2/.3` 404, `DLI.2.299.2/.3` 404, `DLI.4.648.1`/`4.649.1` 1886 pair) and folded `DLI.3.409.1` (cat. 10747) into this unified 1885 folder.
- [x] clear-pages: used `DLI.2.283.2` clear parallel minute and Reyes's boxed draft on `DLI.3.409.1`; confirmed `DLI.4.648.1` is the word-for-word clear draft of `DLI.4.649.1`.
- [x] known-keys: derived the 1885/1886 shift law against `targets/diaz1886/KEY_FROZEN.tsv` (`-50` for syllables, per-initial-letter constant for words) and applied it to every open code across all three cat. 1446 telegrams.
- [x] print: checked CEHM-Carso catalogue records (1446, 10747) and `PRIOR_ART.md`; no printed 1885 codebook or published decipherment of `2.283.1`/`2.292.1`/`2.299.1`/`3.409.1` located.
- [x] key-rebuild: added 28 sentence-confirmed `shift` entries and `DLI.3.409.1` draft entries into `key_1885.tsv`; verified `docs/_replay.py reyes1885 --check` reproduces 100%.
- [x] retry: retried every open code in `2.283.1`, `2.292.1`, `2.299.1` under the 1885/1886 shift law, demoted unsupported alphabetical guesses (`1446`, `3689`, `6369`, `4945`), and kept `DLI.2.283.1`/`2.292.1`/`2.299.1` honestly graded.
- [ ] physical: remaining `no-key-material` not present in `diaz1886/KEY_FROZEN.tsv` require additional 1885 Reyes–Díaz correspondence or the 1885 codebook in Mexican archives.

## Addition of 28 Dec 2026
Two telegrams of Díaz to Reyes of 27 November 1885, `DLI.3.410.1` and `DLI.3.411.1`, decoded with this table, are in [dli3_410_411/](dli3_410_411/README.md) (*decoded, not read*). The counts, the key and the status above are not changed.
