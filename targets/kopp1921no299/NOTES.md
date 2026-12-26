# kopp1921no299: Viktor Kopp to Georgy Chicherin, Berlin to Moscow, 27 April 1921: SWET Radiogram Nr 299 summarizing a Polish Foreign Ministry bulletin on the 22 April Polish Council of Ministers conference regarding Soviet Russia and the economic cost of Poland's French alliance (CAW-WBH I.301.8.660/4 pp. 53-55, catalogue 9083)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `78 / 109 = 71.56%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 30-column SWET Order `040`; `434 / 463 = 93.7%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF pp. 53-55` (`I_301_8_660_4.pdf`, PDF pp. 53-55):

- **Clear heading:** `berlin 404 213 28/4 345 - tschitscherin moskau - funkspruch nr 299 27/4 swet 67420`
- **Clear closing:** `kopp ar`

Long 3-page intelligence dispatch from Viktor Kopp to Georgy Chicherin (956 payload digits, 30-column Order 040) quoting a confidential Polish Foreign Ministry bulletin of 23/25 April on the 22 April Polish cabinet and Treaty-of-Riga commission debate concluding that Poland's French alliance is economically costly and requires cautious opening of the Russian market, plus routing notice for Nr 298 to Davydov.

### Deciphered Russian Text (`reading.md`)

> Из бюль Польминодела от два три " два [пять] [апреля]. Два два [апреля] Польсовмин совместно [с] [межуведомственнои] [комиссиеи] [по] исполнению [Рижского] [договора] обсуждал [будущую] политику по отношению [Совроссии]. Решении не принято но точка зрения [большинства] совещания [выяснилась] [следующим] образом: как держава Польша может возродиться только опираясь на союз с [Франциеи] но етот союз в економическом отношении разорителен для Польши [которои] за политическии и [военныи] [союз] с Франциеи [пришлось] заплатить дорогои [ценои] [економических] [концессии]. [Економические] потери от договора [с] [Франциеи] Польша [может] [покрыть] только путем [использования] русского рынка но [при] современном [нестабилизированном] положении России торговые отношения придется завязывать весьма [осторожно]. Прод след. Абзац Нр. два девять восемь передается в "о"о" Давыдову.

### English Translation (`translation.md`)

> From the bulletin of the Polish Foreign Ministry of 23/25 April. On 22 April the Polish Council of Ministers jointly with the interdepartmental commission on the execution of the Treaty of Riga discussed future policy toward Soviet Russia. No decisions were adopted, but the viewpoint of the majority of the conference became clear as follows: as a power Poland can revive only by relying on an alliance with France, yet that alliance is ruinous in economic respects for Poland, which had to pay a high price in economic concessions for the political and military alliance with France. Poland can cover the economic losses from the treaty with France only by utilizing the Russian market, but given the present unstabilized situation of Russia, trade relations will have to be established very cautiously. Continuation follows. Paragraph. Nr. 298 is forwarded to Special Section [OO] to Davydov.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `200` five-digit groups (`200` distinct groups), starting with opener `67420` and periodic 25-group counters at zero-based indices `[24, 75, 101, 126, 151, 177]`.
- **SWET Order `040` (width `30`):** Column readout permutation `wire_block_to_grid_col_zero_based = [3, 8, 26, 15, 4, 6, 11, 19, 27, 29, 20, 7, 14, 17, 2, 25, 12, 18, 21, 1, 16, 22, 24, 0, 23, 9, 10, 13, 5, 28]` with terminal zero fill `4`, yielding `956` payload digits (`478` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding `swet1921`, `swet1921_latin`, and all Batch 56–58 SWET targets):
  1. 96-cell substitution-table permutation control: `z = 8.81`, `0 / 5000` exceedances.
  2. `30`-column transposition permutation control: `z = 14.91`, `0 / 5000` exceedances.
  3. `956`-digit stream permutation control: `z = 14.96`, `0 / 5000` exceedances.

## Transcription doubts

- Counter 00025 at raw index 24 was written 00250, counter 00050 was omitted without group loss (50 groups between 00025 and 00075), and three 24-group intervals (before 00025, 00100-00125, and 00125-00150) each lacked one group; inserting three masked groups restores exact 956-digit alignment matching late length indicator e=956. All `31` word(s) affected by single-digit wireless slips or masked groups are explicitly bracketed in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 31 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf pp. 53-55 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–58 dispatches across `CAW-WBH I.301.8.660` parts 4–5.
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. 53-55.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); this intercepted wireless text is absent from the published diplomatic volume.
- [x] key-rebuild: Exact `30`-column permutation `[3, 8, 26, 15, 4, 6, 11, 19, 27, 29, 20, 7, 14, 17, 2, 25, 12, 18, 21, 1, 16, 22, 24, 0, 23, 9, 10, 13, 5, 28]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed wireless slips.
- [ ] physical: Consult AVP RF (Foreign Policy Archive of the Russian Federation, Moscow) and RGASPI for the signed outgoing/incoming NKID cipher originals.
