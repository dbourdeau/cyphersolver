# zarkh1921no618: Zarkh and Jacob Reich ('Thomas') via Viktor Kopp to Moscow NKID and Mikhail Kobetsky, Berlin to Moscow, 8 July 1921: Bilingual SWET Radiogram Nr 618 on Sonnenbrenner airfield searchlight samples and Comintern delegation notices (CAW-WBH I.301.8.660/2 p. 65, catalogue 6343)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Read in part (updated 29 Dec 2026 on issue #4946 from 41/64 = 64.1%: strict cipher-word share `48 / 64 = 75.0%` on `docs/_replay.py --check` with `0.0%` unmarked differences across both halves — Russian `L01`: `24 / 33 = 72.7%` using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv`, German `L02`: `24 / 31 = 77.4%` using frozen `targets/swet1921_latin/key.tsv`, both under `22`-column SWET Order `098` permutation `[8, 20, 17, 10, 13, 3, 4, 18, 15, 7, 5, 2, 6, 14, 0, 19, 16, 1, 11, 12, 9, 21]`; `244 / 254 = 96.1%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF p. 65` (`I_301_8_660_2.pdf`, PDF pp. `65`; witness crops: `archive scans (not redistributed): page_065_dispatch.jpg`):

- **Clear heading / docket:** `nr 94 berlin 124 9/7 Tschitscherin moscou funks ruch 618 vom 8 juli 1921 swet`
- **Dual SWET decimal indicators:** early `2749813420` (`098 / 520`), late `6498083038` (`520 / 098`; `520` payload digits = `260` digit pairs, terminal zero fill `0`).

Bilingual single-grid SWET Radiogram Nr 618 of 8 July 1921 from Viktor Kopp's Berlin mission (22-column Order `098`, `520` payload digits): the first half (in `swet1921/key.tsv` Russian, signed Zarkh, internal Nr 1940 replying to Moscow Nr 1966/3971 of 2 July) reports purchasing Krach 'Sonnenbrenner' airfield illumination searchlights as samples, explicitly announcing `абзац по немецки` ('paragraph in German'), after which the second half switches mid-grid to `swet1921_latin/key.tsv` German for two Comintern messages from 'Thomas' (Jacob Reich) to Mikhail Kobetsky regarding Mrs. Eisenberger (Munich) and Dmitrova (Vienna).

### Deciphered Text (`reading.md`)

> Ва[ш] номер один дев[я]ть шесть шесть дробь три девять семь один от второго июля. [С]онненбреннеры Крача куплены как об[р]азцы. Ето прожек[то]ры для освещения [а]еродромов. Номер [о]дин девять четыре [ноль]. Зарх абзац по не[ме]цки
>
> [An] Kobecki deu[t]sche Delegation. Bezirk Muenchen bittet Frau Eisenberger wegen Krankheit ihres Ma[n]nes sofort zurue[ck]. Thomas an Kobecki. Dmitrowa befindet sich in Wien und beabsichtigt nicht nach Mo[s]kau [z]u reisen. Th[o]mas

### English Translation (`translation.md`)

> Your No. 1966/3971 of 2 July. Krach's Sonnenbrenner units were purchased as samples. These are searchlights for illuminating airfields. No. 1940. Zarkh. Paragraph, in German [enciphered under the SWET-Latin table in the same 22-column Order 098 grid]: 'To Kobetsky, German Delegation: the Munich district asks Mrs. Eisenberger to return immediately due to her husband's illness. Thomas. To Kobetsky: Dmitrova is in Vienna and does not intend to travel to Moscow. Thomas.'

## 2. Cryptographic Parameters, Framing Repair, and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, and `targets/swet1921_latin/key.tsv`, zero cells modified) superenciphered by `22`-column SWET Order `098` permutation `[8, 20, 17, 10, 13, 3, 4, 18, 15, 7, 5, 2, 6, 14, 0, 19, 16, 1, 11, 12, 9, 21]`.
- **Block 1 lost-group repair in `key.json` (`transcription.txt` unchanged):** Block 1 (`00025..00050`, raw `26..49`) has `24` body groups on the scan (`1` lost group). Moving `insert_masked_group_before_raw_indices` from `[50]` to `[48]` (before `76566`) keeps both indicators exact (`098 / 520` and `520 / 098`) and snaps 9 German words in `L02` to exact (*Bezirk*, *bittet*, *Eisenberger*, *Krankheit*, *sofort*, *Thomas*, *Dmitrowa*, *sich*, *beabsichtigt*, plus *Mo[s]kau*), while moving the mask onto `[о]дин` (`L01`) and `deu[t]sche` (`L02`). Exhaustive sweep over all 25 slots in Block 1 (`raw 26..50`): best is **`raw 48`** (`48 / 64` `docs/_replay.py` exact words, `244 / 254` units, `148.40` combined RU+DE lexicon+4-gram segmentation score); next best is **`raw 47`** (`46 / 64` exact words, `242 / 254` units, `146.60` RU+DE lexicon+4-gram; right neighbour `raw 49` gives `45 / 64`, `241 / 254`, `132.60`, though `L01`-only Russian 3-gram scores `raw 49/50` at `-2.8565` vs `raw 48` at `-2.8605` because `raw 48` places one masked digit in Russian `[о]дин` while fixing German `L02`).
- **5,000-trial statistical controls (`control.py`, disjoint Russian Cyrillic 3-gram corpus from non-SWET `targets/*/NOTES.md`, 955 words / 5,380 chars):**
  1. Table permutation control (5,000 trials): `z = 3.96`, `0 / 5000` exceedances (improved from `z = 3.56` at raw `50`; because `control.py` scores both Russian `L01` and German `L02` under a dynamic Russian 3-gram model built from non-SWET `targets/*/NOTES.md`, this score varies with the checkout and can fall below its `3.5` / `0`-exceedance limit in the full repository, e.g. `z = 3.34, exc = 2/5000` vs `z = 3.21, exc = 1/5000` at raw `50` on a 2,457-target snapshot).
  2. `22`-column transposition permutation control (5,000 trials): `z = 4.68`, `0 / 5000` exceedances.
  3. `520`-digit payload stream permutation control (5,000 trials): `z = 4.71`, `0 / 5000` exceedances.

## Transcription doubts

- Block 1 (`00025..00050`) has `24` body groups on the scan (`1` dropped group, repaired in `key.json` by inserting `?????` before raw index `48`, `76566`), while counter `00100` at raw index 96 was inserted `6` groups early (`19 + 15 = 34 = 25 + 9` groups across the final two blocks, matching both early and late `520`-digit indicators with zero missing groups in Blocks 2–4) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Because the dispatch switches from `swet1921/key.tsv` (Russian, pairs `0..126`, `L01`) to `swet1921_latin/key.tsv` (German, pairs `127..259`, `L02`) mid-grid after `абзац по немецки`, `replay.py` scores `L01` against `key.tsv` (`24 / 33 = 72.7%` exact) and `L02` against `swet1921_latin/key.tsv` (`24 / 31 = 77.4%` exact), giving `48 / 64 = 75.0%` exact words (`244 / 254 = 96.1%` exact scored digit pairs) with `0` unmarked differences — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 16 bracketed word(s) (`9` in Russian `L01`, `7` in German `L02`) affected by single-digit wireless reception slips or the dropped group in Block 1 on the Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 65 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–60 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `65`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `22`-column Order `098` permutation `[8, 20, 17, 10, 13, 3, 4, 18, 15, 7, 5, 2, 6, 14, 0, 19, 16, 1, 11, 12, 9, 21]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
