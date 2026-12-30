# kopp1921no596: Berlin Plenipotentiary Representative (via Viktor Kopp) to Georgy Chicherin, Berlin to Moscow, 4 July 1921: SWET Radiogram Nr 596 on returning from Essen, notifying Gustav Hilger and Adolf vonfeldt/Wiedenfeld, reception by Friedrich Rosen, and Politburo terms of appointment (CAW-WBH I.301.8.660/2 pp. 41-42, catalogue 9003)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Read in part (updated 29 Dec 2026 on issue #4946 from 49/81 = 60.5%: strict cipher-word share `57 / 82 = 69.5%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and `21`-column SWET Order `096` permutation `[7, 9, 8, 11, 14, 19, 16, 13, 18, 0, 12, 15, 1, 5, 6, 10, 3, 20, 4, 17, 2]`; `348 / 373 = 93.3%` exact scored digit pairs). Count note: `docs/_replay.py` scores `дев[я]ти` (mechanical `девияти`, pair `42 = ия` for `82 = я`) and `[т]ри` (preceded by stray `10 = ме`, as in the original `49/81` replay) as exact because the extra mechanical letters are bracket-adjacent deletions (`delm`), yielding `57 / 82`; a strict word-equality count marks `девияти != девяти` (`56 / 82`, or `55 / 82` if `[т]ри` is also counted marked).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF pp. 41-42` (`I_301_8_660_2.pdf`, PDF pp. `41-42`; witness crops: `archive scans (not redistributed): page_041_dispatch.jpg`, `archive scans (not redistributed): page_042_dispatch.jpg`):

- **Clear heading / docket:** `nr 37 berlin w 174 = tschitscherin moskau - funkspruch nummer 596 vom 4 juli 1921 swet`
- **Dual SWET decimal indicators:** early `1920635566` (`096 / 756`, restored by moving the Block 0 lost-group placeholder from raw 8 to raw 11), late `6864637716` (`756 / 096`; `756` payload digits = `378` digit pairs, terminal zero fill `4`).

Berlin-to-Moscow SWET Radiogram Nr 596 of 4 July 1921 (dated 3 July 1921; 21-column Order `096`, `756` payload digits): replying to Moscow Nr 300/3889 of 29 June (`litvinov1921no300`), Viktor Kopp reports assuming duties upon arriving from **Essen** (where he met Krupp directors and Oskar von Niedermayer ["Neumann"] on 1 July, attested in *Moskva–Berlin: politika i diplomatiya Kremlya, 1920–1941*, vol. 1, Moscow: Nauka, 2011, Doc. 19, pp. 40–42; pair 57 has a single 2-digit slot `?0` matching `40 = е` for `[Е]ссена` and excluding two-pair `45 40 = ге`), asks NKID to formally notify Gustav Hilger of his appointment simultaneously with Moscow's agrément reply for German representative Kurt Wiedenfeld so he can secure reception by German Foreign Minister Friedrich Rosen, and requests clarification on the 25 June Politburo resolution (*Moskva–Berlin*, vol. 1, Doc. 18, p. 40) characterizing his appointment as temporary.

### Deciphered Text (`reading.md`)

> Ваш номер три ноль ноль дробь три восемь восе[м]ь девять от д[в]а дев[я]ти июня. Сег[о]д[ня] по приезде из [Е]ссена вступил [в] исполне[ни]е свои[х] обязанностеи. [В]виду созда[н]н[ы]х последним дого[во]ром новых формаль[ны]х условии прошу нотифицировать оффициально мое назначение Гильгеру одновременно с ответом о Виде[н]фельде. Необхо[ди]мо срочное уре[г]улирование етих формальностеи ибо иначе нель[з]я приступить к решению ва[ж]неи[ш]их очередны[х] [во]просов дипломатичес[к]ои работы [и] нельзя даже определенно рассчитывать на прием у Роз[е]на. По поводу [ре]шения Политбюро прошу [ра]зяснения относи[те]льно временного х[а]рактера назначения [т]ри июля два один года

### English Translation (`translation.md`)

> Your No. 300/3889 of 29 June. Today upon arriving from Essen I assumed the performance of my duties. In view of the new formal conditions created by the recent treaty [the 6 May 1921 German-Soviet Provisional Agreement], I ask that my appointment be officially notified to Hilger simultaneously with the reply regarding Wiedenfeld. Urgent settlement of these formalities is essential, since otherwise it is impossible to proceed to resolving the most important current questions of diplomatic work and one cannot even count definitely on a reception by [Foreign Minister Friedrich] Rosen. Regarding the Politburo decision, I request clarification concerning the temporary character of my appointment. 3 July [19]21.

## 2. Cryptographic Parameters, Framing Repair, and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `21`-column SWET Order `096` permutation `[7, 9, 8, 11, 14, 19, 16, 13, 18, 0, 12, 15, 1, 5, 6, 10, 3, 20, 4, 17, 2]`.
- **Block 0 lost-group repair in `key.json` (`transcription.txt` cipher groups unchanged):** Block 0 before `00025` (`raw 24`) holds `23` body groups (`1` lost group). Moving `insert_masked_group_before_raw_indices` from `[8]` to `[11]` (before `15142`) moves the mask out of the 10 early indicator groups and restores early indicator `1920635566` (`096 / 756`), matching late `756 / 096`. Exhaustive sweep over all 24 slots in Block 0 (`raw 1..24`): best is **`raw 11`** (`57 / 82` `docs/_replay.py` exact words, `55` strict zero-bracket words, `348 / 373` units, `264.40` Russian lexicon+4-gram segmentation score, `-2.8846` disjoint RU 3-gram mean log-prob, early indicator `096/756` exact); next best overall is **`raw 10`** (`55 / 82` replay words, `53` strict, `347 / 374` units, `260.80` lexicon+4-gram, `-2.9257` RU 3-gram; corrupts early indicator `096/???`); next best indicator-preserving slot is **`raw 12`** (`53 / 82` replay words, `49` strict, `341 / 373` units, `250.40` lexicon+4-gram, `-2.9340` RU 3-gram).
- **5,000-trial statistical controls (`control.py`, disjoint Russian Cyrillic 3-gram corpus from non-SWET `targets/*/NOTES.md`, 955 words / 5,380 chars):**
  1. Table permutation control (5,000 trials): `z = 6.77`, `0 / 5000` exceedances.
  2. `21`-column transposition permutation control (5,000 trials): `z = 10.29`, `0 / 5000` exceedances.
  3. `756`-digit payload stream permutation control (5,000 trials): `z = 10.11`, `0 / 5000` exceedances.

## Transcription doubts

- Block 0 before `00025` (`24`) contains `23` body groups (`1` dropped group in wireless reception, repaired in `key.json` before raw index `11`, restoring early indicator `1920635566` = `096 / 756`), while Blocks 1–5 each contain exact `25`-group intervals — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Both early (`096 / 756`) and late (`756 / 096`) indicators match 21-column Order `096` and `756` payload digits (`378` pairs, terminal zero fill `4` from final `60000`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 25 bracketed word(s) affected by single-digit wireless reception slips or the dropped Block 0 group in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 41-42 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–60 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `41-42`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921) and *Moskva–Berlin: politika i diplomatiya Kremlya, 1920–1941*, vol. 1 (Moscow: Nauka, 2011), where Doc. 19 (pp. 40–42) attests Kopp's 1 July meeting in Essen and Doc. 18 (p. 40) prints the 25 June Politburo decree referenced here; Nr 596 itself is unprinted.
- [x] key-rebuild: Exact `21`-column Order `096` permutation `[7, 9, 8, 11, 14, 19, 16, 13, 18, 0, 12, 15, 1, 5, 6, 10, 3, 20, 4, 17, 2]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
