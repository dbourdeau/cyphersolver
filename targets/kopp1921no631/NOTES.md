# kopp1921no631: Viktor Kopp to Georgy Chicherin, Berlin to Moscow, 13 July 1921: SWET Radiogram Nr 631 (continuing Nr 630) on Stanisław Grabski's views toward Skirmunt, Czechoslovakia, and Lithuania and Piłsudski's dismissal of the Little Entente (CAW-WBH I.301.8.660/3 pp. 48-49, catalogue 9021)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `73 / 100 = 73.00%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 27-column SWET Order `031`; `414 / 435 = 95.2%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 48-49` (`I_301_8_660_3.pdf`, PDF pp. `48-49`; witness crops: `archive scans (not redistributed): page_048_dispatch.jpg`, `archive scans (not redistributed): page_049_dispatch.jpg`):

- **Clear heading:** `nr 122 Berlin w 202 13/7- tschitscherin moskau -wiederholung funkspruch nummer 631 vom ?1921 -`
- **Clear closing:** `Kopp`
- **Dual SWET decimal indicators:** early `??59199490`, late `8004166411` (`890` payload digits = `445` digit pairs, terminal zero fill `0`).

Relayed by Viktor Kopp (repeat transmission of SWET Radiogram Nr 631 on 13 July 1921, continuing Nr 630 / catalogue #9011): reports Sejm Foreign Affairs Commission chairman Stanisław Grabski agreeing not to block Foreign Minister Skirmunt's program while favoring rapprochement only with Czechoslovakia rather than Kaunas Lithuania, and Józef Piłsudski declaring the Little Entente irrelevant to Poland following the Romanian alliance.

### Deciphered Text (`reading.md`)

> П[р]о[д]. номера шесть три но[ль]. Грабскии заявил [з]пт что хотя сеимова[я] [ко]мисси[я] [ин]одел не в[по]лне [ра]зделяет мнение Ски[р]мунта по всем вопросам [з]пт но одна[ко] она не буде[т] препятствовать Польпра про[во]дить его программу. Лично Грабскии предпочитает ограничиться соглашением с Чехословакиеи зпт с[ч]итая зпт что [в]виду [я]вно антипольского направления ковенскои политики соглашение с Литво[и] сеичас немыслимо зпт [те]м более зпт что ету политику Литвы поддерживают [Г]ермания зпт Со[в]россия зпт евреи и даже Англия. Пилсудскии заявил зпт что договором с Румыниеи Польша в [до]статочнои степени обезпечила свои во[ст]очн[ы]е границ[ы] зпт а поетому Ма[ла]я Ан[т]анта явл[я]ется для [П]ольши совершенно безразличнои еи комбин[ац]иеи. [П]род. следует

### English Translation (`translation.md`)

> Continuation of No. 630. Grabski stated that although the Sejm Foreign Affairs Commission does not fully share Skirmunt's opinion on all questions, nevertheless it will not obstruct the Polish Government from carrying out his program. Personally Grabski prefers to limit himself to an agreement with Czechoslovakia, considering that in view of the overtly anti-Polish direction of Kaunas's policy an agreement with Lithuania is unthinkable right now, all the more so since this policy of Lithuania is supported by Germany, Soviet Russia, the Jews, and even England. Piłsudski stated that through the treaty with Romania Poland has sufficiently secured its eastern borders, and therefore the Little Entente is an entirely indifferent combination for Poland. Continuation follows.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `27`-column SWET Order `031` permutation `[4, 19, 23, 14, 24, 2, 3, 6, 12, 15, 17, 5, 9, 0, 25, 11, 18, 1, 22, 7, 8, 13, 21, 10, 16, 20, 26]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 6.78`, `0 / 5000` exceedances.
  2. `27`-column transposition permutation control (5,000 trials): `z = 12.90`, `0 / 5000` exceedances.
  3. `890`-digit payload stream permutation control (5,000 trials): `z = 12.77`, `0 / 5000` exceedances.

## Transcription doubts

- Scan-verification pass (25 Dec 2026, 220 DPI crop of p. 48): corrected `12476→12470` (clearly `0` on the typescript), resolving `сове[р]шенно` → `совершенно` (73/100 exact words = 73.0%, 414/435 exact pairs = 95.2%) — read: verified against 220 DPI scan; checked: image, decode.
- First counter `00025` stands at raw index `23` (`2` groups dropped at start of Block 1, modeled by `insert_masked_group_before_raw_indices: [1, 1]`), while Blocks 4 and 5 each contain 1 duplicated reception group (`drop_duplicate_group_indices: [98, 105]`), restoring exact payload length `890` (`445` pairs, 27-column Order `031`, `fill=0`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 27 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 48-49 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `48-49`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Profintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `27`-column Order `031` permutation `[4, 19, 23, 14, 24, 2, 3, 6, 12, 15, 17, 5, 9, 0, 25, 11, 18, 1, 22, 7, 8, 13, 21, 10, 16, 20, 26]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` / `f. 534` Profintern) for the outgoing signed originals.
