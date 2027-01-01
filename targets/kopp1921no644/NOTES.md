# kopp1921no644: Viktor Kopp to Georgy Chicherin, Berlin to Moscow, 13 July 1921: SWET Radiogram Nr 644 (continuing Nr 643) on a Polish Foreign Ministry memorandum to Paris alleging renewed Soviet offensive preparations (CAW-WBH I.301.8.660/3 pp. 1-3, catalogue 9010)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: decoded, not read (under 45% of the words exact; strict cipher-word share `35 / 83 = 42.17%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 30-column SWET Order `050`; `298 / 363 = 82.1%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 1-3` (`I_301_8_660_3.pdf`, PDF pp. `1-3`; witness crops: `archive scans (not redistributed): page_001_dispatch.jpg`, `archive scans (not redistributed): page_002_dispatch.jpg`, `archive scans (not redistributed): page_003_dispatch.jpg`):

- **Clear heading:** `Stała Stacja Radjotelegraf. Grudziądz. L. 2119 | Przyjęto dnia 15/16 lipca 1921 r. | Berlin nr 122 w 237 14/7 = Tschitscherin Moskau = Funkspruch nr 644 vom 13 Juli 1921 Swet.`
- **Clear closing:** `Kopp`
- **Dual SWET decimal indicators:** early `8009081328`, late `9200080000` (`738` payload digits = `369` digit pairs, terminal zero fill `2`).

Relayed by Viktor Kopp (Radiogram Nr 644 of 13 July 1921, continuing Nr 643 and signed Kwieciński): reports a confidential Polish Foreign Ministry memorandum to Paris claiming that anti-Polish polemics in Izvestia and Pravda show maximalists regaining power in Moscow and warning that Soviet Russia believes it can now achieve what failed in August 1920 despite the Polish-Romanian alliance.

### Deciphered Text (`reading.md`)

> Прод [н]р шест[ь] чет[ы]ре три. Послед[ни]е вы[ст]уплени[я] сов[га]зе[т] против Польши особенно ата[ки] на По[льш]у Изве[ст]ии и Прав[д]ы являются доказательством ч[то] в россииских [п]равящи[х] [с]фера[х] власт[ь] опя[ть] перехо[д]ит в руки ма[к]си[м]алистских [те]чении. В с[в]язи с вое[н]н[ы]ми [п]риго[то]влениями Совро[с]си[и] Польпра от[п]равило спец[иаль]ныи мемориал в Пар[иж] [гд]е Совроссия наблю[да]я [ка]т[а]с[т]рофическое поло[же]ние поль[с]ких финансов и [хо]зяист[ва] [в]ообще [о]чеви[дно] [п]ришла [к] заключени[ю] что то че[го] не удалос[ь] е[и] достич[ь] в августе один девя[ть] два нуль удастся [се]ичас несмотря на [га]рантированно[е] содеи[стви]е Румы[ни]и пр[и] евентуальнои антисове[тс]кои воины Польши. К[вец]ински[и]

### English Translation (`translation.md`)

> Continuation of No. 643. Recent attacks by Soviet newspapers against Poland, especially the attacks on Poland by Izvestia and Pravda, are proof that in Russian ruling circles power is again passing into the hands of maximalist currents. In connection with Soviet Russia's military preparations, the Polish Government sent a special memorandum to Paris stating that Soviet Russia, observing the catastrophic state of Polish finances and the economy in general, has evidently concluded that what it failed to achieve in August 1920 will succeed now, despite Romania's guaranteed assistance in an eventual anti-Soviet war of Poland. Kwieciński.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `30`-column SWET Order `050` permutation `[15, 0, 11, 4, 12, 21, 6, 29, 13, 28, 9, 16, 26, 19, 23, 3, 22, 1, 2, 5, 14, 18, 20, 25, 27, 17, 7, 8, 10, 24]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 5.37`, `0 / 5000` exceedances.
  2. `30`-column transposition permutation control (5,000 trials): `z = 8.34`, `0 / 5000` exceedances.
  3. `738`-digit payload stream permutation control (5,000 trials): `z = 8.11`, `0 / 5000` exceedances.

## Transcription doubts

- Between counters `00100` (index 103) and `00125` (index 141), the Grudziądz radio operator recorded a 12-group repeated garble block (`124..135`) and corrupted group `117`, leaving `37` raw groups instead of `25`; dropping `124..135` and replacing `117` with a masked placeholder restores the exact 25-group block and dual-indicator payload length `738` (`369` pairs, 30-column Order `050`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 48 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 1-3 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `1-3`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Profintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `30`-column Order `050` permutation `[15, 0, 11, 4, 12, 21, 6, 29, 13, 28, 9, 16, 26, 19, 23, 3, 22, 1, 2, 5, 14, 18, 20, 25, 27, 17, 7, 8, 10, 24]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` / `f. 534` Profintern) for the outgoing signed originals.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Kopp, Berlin, to Chicherin, Moscow, 13 July 1921](https://www.ww1ciphers.com/m/2671) (his count: partially deciphered). 42% of his words stand without brackets; our key on our transcription gives 19% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).
