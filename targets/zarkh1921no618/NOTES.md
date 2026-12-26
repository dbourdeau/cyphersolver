# zarkh1921no618: Zarkh and Jacob Reich ('Thomas') via Viktor Kopp to Moscow NKID and Mikhail Kobetsky, Berlin to Moscow, 8 July 1921: Bilingual SWET Radiogram Nr 618 on Sonnenbrenner airfield searchlight samples and Comintern delegation notices (CAW-WBH I.301.8.660/2 p. 65, catalogue 6343)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `41 / 64 = 64.1%` on `docs/_replay.py --check` with `0.0%` unmarked differences across both halves — Russian `L01`: `25 / 33 = 75.8%` using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv`, German `L02`: `16 / 31 = 51.6%` using frozen `targets/swet1921_latin/key.tsv`, both under `22`-column SWET Order `098` permutation `[8, 20, 17, 10, 13, 3, 4, 18, 15, 7, 5, 2, 6, 14, 0, 19, 16, 1, 11, 12, 9, 21]`; `236 / 253 = 93.3%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF p. 65` (`I_301_8_660_2.pdf`, PDF pp. `65`; witness crops: `archive scans (not redistributed): page_065_dispatch.jpg`):

- **Clear heading / docket:** `nr 94 berlin 124 9/7 Tschitscherin moscou funks ruch 618 vom 8 juli 1921 swet`
- **Dual SWET decimal indicators:** early `2749813420`, late `6498083038` (`520` payload digits = `260` digit pairs, terminal zero fill `0`).

Bilingual single-grid SWET Radiogram Nr 618 of 8 July 1921 from Viktor Kopp's Berlin mission (22-column Order `098`, `520` payload digits): the first half (in `swet1921/key.tsv` Russian, signed Zarkh, internal Nr 1940 replying to Moscow Nr 1966/3971 of 2 July) reports purchasing Krach 'Sonnenbrenner' airfield illumination searchlights as samples, explicitly announcing `абзац по немецки` ('paragraph in German'), after which the second half switches mid-grid to `swet1921_latin/key.tsv` German for two Comintern messages from 'Thomas' (Jacob Reich) to Mikhail Kobetsky regarding Mrs. Eisenberger (Munich) and Dmitrova (Vienna).

### Deciphered Text (`reading.md`)

> Ва[ш] номер один дев[я]ть шесть шесть дробь три девять семь один от второго июля. [С]онненбреннеры Крача куплены как об[р]азцы. Ето прожек[то]ры для освещения [а]еродромов. Номер один девять четыре [н]о[ль]. Зарх абзац по не[ме]цки
>
> [An] Kobecki deutsche Delegation. [Be]zirk Muenchen bi[t]tet Frau Eisenber[ge]r wegen Krankhei[t] ihres Ma[n]nes so[f]ort zurue[ck]. Th[o]mas an Kobecki. D[mi]trowa befindet [si]ch in Wien und beab[si]chtigt nicht nach [M]o[s]kau [z]u reisen. Th[o]mas

### English Translation (`translation.md`)

> Your No. 1966/3971 of 2 July. Krach's Sonnenbrenner units were purchased as samples. These are searchlights for illuminating airfields. No. 1940. Zarkh. Paragraph, in German [enciphered under the SWET-Latin table in the same 22-column Order 098 grid]: 'To Kobetsky, German Delegation: the Munich district asks Mrs. Eisenberger to return immediately due to her husband's illness. Thomas. To Kobetsky: Dmitrova is in Vienna and does not intend to travel to Moscow. Thomas.'

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `22`-column SWET Order `098` permutation `[8, 20, 17, 10, 13, 3, 4, 18, 15, 7, 5, 2, 6, 14, 0, 19, 16, 1, 11, 12, 9, 21]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 3.58`, `0 / 5000` exceedances.
  2. `22`-column transposition permutation control (5,000 trials): `z = 4.63`, `0 / 5000` exceedances.
  3. `520`-digit payload stream permutation control (5,000 trials): `z = 4.61`, `0 / 5000` exceedances.

## Transcription doubts

- Block 1 (`00025..00050`) has `24` body groups (`1` dropped group before `00050`), while counter `00100` at raw index 96 was inserted `6` groups early (`19 + 15 = 34 = 25 + 9` groups across the final two blocks, matching both early and late `520`-digit indicators with zero missing groups in Blocks 2–4) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Because the dispatch switches from `swet1921/key.tsv` (Russian, pairs `0..126`, `L01`) to `swet1921_latin/key.tsv` (German, pairs `127..259`, `L02`) mid-grid after `абзац по немецки`, `replay.py` scores `L01` against `key.tsv` (`25 / 33 = 75.8%` exact) and `L02` against `../swet1921_latin/key.tsv` (`16 / 31 = 51.6%` exact), giving `41 / 64 = 64.1%` exact words (`236 / 253 = 93.3%` exact scored digit pairs) with `0` unmarked differences — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 23 bracketed word(s) (`8` in Russian `L01`, `15` in German `L02`) affected by single-digit wireless reception slips or the dropped group in Block 1 on the Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 65 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–60 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `65`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `22`-column Order `098` permutation `[8, 20, 17, 10, 13, 3, 4, 18, 15, 7, 5, 2, 6, 14, 0, 19, 16, 1, 11, 12, 9, 21]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
