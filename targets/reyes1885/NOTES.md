# Bernardo Reyes to Porfirio Díaz, 1885 Codebook Telegrams (Catalogues 1446 & 10747)

Status: read in part (84 of 95 cipher words read across four 1885 codebook telegrams = `88.4%` with `key_1885.tsv`; 16 of them, and nine corrected key rows, by Jacob Houtrouw, issue #5520, 30 Dec 2026). Cervantes's two-digit telegram `DLI.2.333.1` was split off on 21 Dec 2026 into `targets/cervantes1885/` (see section 1a).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Series consolidation (Catalogues 1446 & 10747)
- Per `#2495` point 5 and your 20 Dec review comments on `#2670` and `#2774`, this folder keeps **one shared 1885 codebook key** (`key_1885.tsv`) covering both catalogue `1446` (`DLI.2.283.1`, `DLI.2.292.1`, `DLI.2.299.1`) and catalogue `10747` (`DLI.3.409.1`, Reyes to Díaz, 27 Nov 1885, folded in from `#2774`).
- `DLI.4.649.1` uses the 1886 codebook and its clear draft is `DLI.4.648.1` (`targets/diaz1886/KEY_FROZEN.tsv`); it is excluded from counts here and is not a document of this target (section 1a).
- Write-up (21 Dec 2026): `docs/reyes1885.html` covers the four 1885 codebook telegrams only. No CEHM image is reproduced (the site reserves all rights); the page links the scans.

## 1a. One key, one entry (split of 21 Dec 2026)
- The round-20 review found that `profile.json` still listed two documents that are not in the 1885 code, and that both showed under "Full texts" on the new page. They were split out on 21 Dec 2026 (decided by Claude, to whom Daniel Bourdeau had delegated the round's decisions). Each document was checked against the key:
- **`DLI.2.333.1`** (Gen. Julio M. Cervantes, Saltillo, to Reyes, 18 Nov 1885): runs of two-digit numbers 1-86 joined by dots, a letter substitution with homophones (`key_cervantes_2digit.tsv`: `e` = 2, 11, 17; `a` = 7, 14, 23), not the 1885 code of three-digit syllables and four- and five-digit words. A different key, so it moved with its transcription, its key and its coverage check to **`targets/cervantes1885/`** (`Status: attempted, open`; two of eight runs read, no page). Catalogue `1446` was already narrowed to it on 21 Dec 2026.
- **`DLI.4.649.1`** (Reyes to Díaz, 15 Apr 1886): a message of 40 code groups in the 1886 table, with its word-for-word clear draft `DLI.4.648.1`. It is a cipher message, not a key table, so it is not key material of the 1885 code either: its key is the 1886 table, which has its own entry, `targets/diaz1886/`, and its `KEY_FROZEN.tsv` already cites the pair `DLI.4.649.1:p1->4.648.1:p1` as evidence. A new folder would split the 1886 key over two entries, so none was made. It left `documents` and `outcome.texts`; its transcription `texts/DLI.4.649.1.txt` stays here as context only (`key_1885.tsv` cites it once, for the *cuarenta y tres centavos* subjunctive marker), and `sources.tsv` marks it "context only".
- `key_1885.tsv` is unchanged: its rows that name *Cervantes* are the general's name spelled in the 1885 syllables (`DLI.2.300.1`), not his two-digit key. The four telegrams' counts did not change with the split (71/98 then).

## 2. The 1885/1886 shift law (`key_1885.tsv` vs `targets/diaz1886/KEY_FROZEN.tsv`)
- Every confirmed 3-digit syllable code in the 1885 codebook equals its 1886 `KEY_FROZEN.tsv` code shifted by **`-50`**.
- Every confirmed 4-digit word code in the 1885 codebook equals its 1886 `KEY_FROZEN.tsv` code plus a constant per initial letter (`a: -48, b: +31, c: +61, d: +61, e: +135, f: +182, g: +276, h: +287, i: +371, j: +401, l: +561, m: +589, n: +626, o: +637, p: +717, q: +806, r: +881, s: +888, t: +913, v: +1032`).
- Applying this shift law to all open codes in `DLI.2.283.1`, `DLI.2.292.1`, and `DLI.2.299.1` and accepting **only** values confirmed by the surrounding Spanish sentence gave **28 `shift` entries** on 21 Dec 2026 (each recorded with `confidence = shift` and its 1886 code in `key_1885.tsv`), resolving:
  - **`DLI.2.283.1` (12/19 words then, 16/19 now):** *guardar sus pocos elementos á todo trance*.
  - **`DLI.2.292.1` (21/33 then, 28/33 now):** *por decreto de hoy manda suspender ... generales de elección en los `[4548]` donde consiguió triunfo la oposición*; *Si lo cree conveniente, es el momento de obrar ... personalmente obrar ... hombre*.
  - **`DLI.2.299.1` (25/33 then, 27/30 now):** *un general = Cisneros ... dadas por el otro ... tengo noticia de que Cisneros an[da] preparando ... ya mandó á alguien ... procederé luego en su contra ... proceder de lleno contra la gente de Lampazos*.
  - **`DLI.3.409.1` (13/13 words = 100.0%, cat. 10747):** anchored by Reyes's boxed draft above the 8 coded lines.
- **Cervantes two-digit cipher (`DLI.2.333.1`):** a separate key, moved to `targets/cervantes1885/` (section 1a).

## 2a. The fuller reading of 30 December 2026 (issue #5520, Jacob Houtrouw)
- **16 more words.** Five have the same 1885 number beside the word in another telegram of November 1885: *General Naranjo* 11754 (`DLI.2.267.1` with Reyes's draft `DLI.2.267.2`), *escrutinio* 2558 (`DLI.2.317.1`), *mil* 12036 and *Linares* 9503 (`DLI.2.362.1`), *anda* 112-144. Eleven go through the 1886 table: the 1885 number less its constant stands beside the word in a clerk's text of 1890 to 1906: *lleva N. Dávila para* (251 *lle*, `DLI.17.3299.1`), *conferencia* (`DLI.12.2390.1`), *interino* (`DLI.13.2464.1`), *administración* (`DLI.17.3278.1`), *municipio* (`DLI.29.5659.1`), *ánimo* (`DLI.21.4018.1`), *gran* and *presidencia* (`DLI.17.3299.1`), *escándalo* (`DLI.37.7265.1`), *cerca* (`DLI.11.2157.1`), *efecto* (`DLI.16.3034.1`).
- **95 words, not 98.** On image 3 of `DLI.2.299.1` the second 4783 is struck and *acabara* stands over it; 264 after 3122 is struck; and 112.-1144 is 112.-144, *an-da* (the extra stroke is the tail of the *g* of *tengo* in the line above). So this telegram has 30 cipher words.
- **Nine key rows corrected:** 133 *c*, 135 *ce*, 242 *l*, 259 *mo*, 1024 *caer*, 4548 *municipio*, 4972 *pasar* (was 4992), 5173 *poder* (was 5143), 4961 *participar* (was 42-61). The constant of *i* is +371, not +365; that of *v* is +1032.
- **Checked by the review (AI agent, 30 Dec 2026):** all the sheets named here were opened. Each number and word is there as described. The table applied by `scripts/replay_1446.py` gives 84 of 95. One thing was added: on `DLI.2.292.1` the writer struck the clear word *lugares* and wrote "4548 qqs" over it. This is where the earlier value *lugar* came from; the number itself is in the *m* part of the table, and the word is kept as *municipio*.
- **Not checked:** the 211 pairs on which the contributor tested the constants; the 24 sheets of 1885 pairs apart from those named here. No person has checked the reading.

## Remaining gaps
- `11448`, `6369`, `4945` in `DLI.2.283.1`; `11400`, `2657`, `5335`, `11725`, `7261` in `DLI.2.292.1`; `4061`, `1900` in `DLI.2.299.1` - blocker: no-key-material; no sheet found gives these numbers beside a word. Seven have a proposal from the order of the alphabet, not counted: 6369 *simpatía*, 4945 *parapeto*, 2657 *exaltación*, 5335 *probabilidad*, 7261 *violentamente*, 4061 *levantamiento* (*levantar* would be 4062), 1900 *desconocer*.
- The second *Cisneros* of `DLI.2.299.1`, written 137-318-164-315-318 - blocker: illegible; the writer put 164 for 264. The name stands rightly three lines above, but the group is not corrected here.

## Transcription doubts
- `366-250-310-312-110` (`DLI.2.283.1`, Villarreal syllable chain) - read: `Villarreal` (struck and corrected on the CEHM scan); checked: image, decode, parallel minute `DLI.2.283.2`.
- Struck `Hoy` and `del` at start of coded lines (`DLI.3.409.1`, cat. 10747) - read: omitted/struck by clerk on the sheet; checked: image, decode, boxed draft on `DLI.3.409.1`.
- Struck group before `3134` (`DLI.3.409.1`, cat. 10747) - read: cancelled before `3134` (*Gobernador*); checked: image, decode, boxed draft on `DLI.3.409.1`.

- `112.-144` (`DLI.2.299.1`) - read: 144; checked: image, decode, 30 Dec 2026; was transcribed as 1144.
- `4783` after 1024 and `264` after 3122 (`DLI.2.299.1`) - read: struck, not part of the text; checked: image, decode, 30 Dec 2026.

## Escalation
- [x] siblings: inspected neighbouring CEHM records (`DLI.2.283.2` clear parallel minute, `DLI.2.284.1`, `DLI.2.292.2/.3` 404, `DLI.2.299.2/.3` 404, `DLI.4.648.1`/`4.649.1` 1886 pair) and folded `DLI.3.409.1` (cat. 10747) into this unified 1885 folder.
- [x] clear-pages: used `DLI.2.283.2` clear parallel minute and Reyes's boxed draft on `DLI.3.409.1`; confirmed `DLI.4.648.1` is the word-for-word clear draft of `DLI.4.649.1`.
- [x] known-keys: derived the 1885/1886 shift law against `targets/diaz1886/KEY_FROZEN.tsv` (`-50` for syllables, per-initial-letter constant for words) and applied it to every open code across all three cat. 1446 telegrams.
- [x] print: checked CEHM-Carso catalogue records (1446, 10747) and `PRIOR_ART.md`; no printed 1885 codebook or published decipherment of `2.283.1`/`2.292.1`/`2.299.1`/`3.409.1` located.
- [x] key-rebuild: added 28 sentence-confirmed `shift` entries and `DLI.3.409.1` draft entries into `key_1885.tsv`; verified `docs/_replay.py reyes1885 --check` reproduces 100%.
- [x] retry: 30 Dec 2026, every open code tried again on 24 sheets of 1885 and the 1886 pairs of 1890-1906 (issue #5520); earlier, on 21 Dec: retried every open code in `2.283.1`, `2.292.1`, `2.299.1` under the 1885/1886 shift law, demoted unsupported alphabetical guesses (`1446`, `3689`, `6369`, `4945`), and kept `DLI.2.283.1`/`2.292.1`/`2.299.1` honestly graded.
- [ ] physical: remaining `no-key-material` not present in `diaz1886/KEY_FROZEN.tsv` require additional 1885 Reyes–Díaz correspondence or the 1885 codebook in Mexican archives.

## Addition of 28 Dec 2026
Two telegrams of Díaz to Reyes of 27 November 1885, `DLI.3.410.1` and `DLI.3.411.1`, decoded with this table, are in [dli3_410_411/](dli3_410_411/README.md) (*decoded, not read*). They use none of the key rows changed on 30 Dec 2026.
