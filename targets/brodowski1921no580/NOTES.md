# brodowski1921no580: Stefan Brodowski (relaying Mikhalsky Nr 113, Part 1) to Georgy Chicherin, Berlin to Moscow, 29 June 1921: SWET Radiogram Nr 580 on stabilization of the Witos cabinet and split of the Polish National Popular Union (CAW-WBH I.301.8.660/3 p. 41, catalogue 9013)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `81 / 101 = 80.20%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 26-column SWET Order `008`; `473 / 493 = 95.9%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF p. 41` (`I_301_8_660_3.pdf`, PDF pp. `41`; witness crops: `archive scans (not redistributed): page_041_dispatch.jpg`):

- **Clear heading:** `Nr 340 Berlin w 224 30/VI Tschitscherin Moskau-. | Funkspruch nummer 580 vom 29/VI juni 1921 it swet`
- **Clear closing:** `Brodowski.- (followed by receiving clerk note: Przyjął Rymarczuk chor.-)`
- **Dual SWET decimal indicators:** early `1992803088`, late `2327866300` (`998` payload digits = `499` digit pairs, terminal zero fill `2`).

Relayed by Stefan Brodowski (Radiogram Nr 580 of 29 June 1921; opening part of Mikhalsky's Polish political report Nr 113, continued directly in Nr 581 / catalogue #9017): analyzes the consolidation of Prime Minister Wincenty Witos's cabinet and the Sejm split of the National Popular Union into Leopold Skulski's centrist Union of Sejm Parties and Edward Dubanowicz and Archbishop Józef Teodorowicz's right-wing National Centrum.

### Deciphered Text (`reading.md`)

> От Михальского номер один один три. Положение дел в Польше приобрета[е]т [боле]е выраженную определенность и прочность [и] положение правитель[ства] Витоса существен[но] ук[ре]пилось. В Сеиме произ[о]шли новые перегруппи[ро]вки. Нац[и]онально наро[д]ное обединение окончательно раскололось. Скульскому удалось увлечь за собои почти две третьих партии причем его группа совместно с клубом конституци[он]нои работы т. е. гали[ц]иискими [к]онсерваторами бывшими активист[а]ми людовцами Витоса и небольшим мещанским союзом образовали блок под названием Союза сеимо[в]ых партии. Близкая к наци[о]нал демократам правая часть Национально народного обединения под руководством Дубановича и архиепископа Теодоровича конституи[р]овалась в Национально христианскую партию и совместно с Национально христианским [ра]бочим клубом об[ра]зовали блок под назван[ие]м Национального це[н]трум.

### English Translation (`translation.md`)

> From Mikhalsky, No. 113. The state of affairs in Poland is acquiring more pronounced definiteness and stability, and the position of the Witos government has strengthened substantially. New regroupings have taken place in the Sejm. The National Popular Union [Zjednoczenie Narodowo-Ludowe] has split definitively. Skulski succeeded in drawing nearly two-thirds of the party after him, and his group, together with the Constitutional Work Club—that is, Galician conservatives and former activists—Witos's Peasant Party [Ludowcy], and the small Burghers' Union, formed a bloc called the Union of Sejm Parties. The right wing of the National Popular Union close to the National Democrats, led by Dubanowicz and Archbishop Teodorowicz, constituted itself into the National-Christian Party and, together with the National-Christian Workers' Club, formed a bloc called the National Centrum.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `26`-column SWET Order `008` permutation `[17, 22, 23, 11, 15, 0, 3, 9, 7, 18, 1, 19, 16, 2, 5, 8, 12, 21, 6, 4, 10, 13, 20, 14, 24, 25]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 8.12`, `0 / 5000` exceedances.
  2. `26`-column transposition permutation control (5,000 trials): `z = 14.18`, `0 / 5000` exceedances.
  3. `998`-digit payload stream permutation control (5,000 trials): `z = 14.35`, `0 / 5000` exceedances.

## Transcription doubts

- Block 5 (`104..127`, between `00100` at 103 and `00125` at 128) contains 24 groups (`1` wireless group dropped, restored by `insert_masked_group_before_raw_indices: [108]`), yielding exact dual-indicator length `998` (`499` pairs, 26-column Order `008`, `fill=2`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Trailing Morse end-of-message mark `.-` on final group `66300.-` is preserved in `transcription.txt` and stripped to 5 digits by `replay.py` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 20 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 41 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `41`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Profintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `26`-column Order `008` permutation `[17, 22, 23, 11, 15, 0, 3, 9, 7, 18, 1, 19, 16, 2, 5, 8, 12, 21, 6, 4, 10, 13, 20, 14, 24, 25]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` / `f. 534` Profintern) for the outgoing signed originals.
