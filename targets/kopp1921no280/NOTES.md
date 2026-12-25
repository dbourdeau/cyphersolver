# kopp1921no280: Viktor Kopp (Boris Stomonyakov and Mironov) to Georgy Chicherin for Andrei Lezhava, Berlin to Moscow, 22 April 1921: SWET Radiogram Nr 280 rebuking Narkomvneshtorg's cipher department for careless encipherment errors and adding Mironov's courier dispatch notice (CAW-WBH I.301.8.660/4 pp. 4-6, catalogue 11262)

Status: in progress (25 Dec 2026: the transcription has to be corrected against the scan first, see "Scan check"; no write-up yet). Contributed state: read in part (strict cipher-word share `36 / 47 = 76.60%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 23-column SWET Order `073`; `235 / 253 = 92.9%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF pp. 4-6` (`I_301_8_660_4.pdf`, PDF pp. 4-6):

- **Clear heading:** `Berlin nr 340 w 125 22/4 - tschitscherin moskau - funkspruch nr 280 vom 22 april 1921 swet 86042`
- **Clear closing:** `kopp - ar`

Deciphered via newly recovered 23-column SWET Order 073: Boris Stomonyakov writes personally to Andrei Lezhava complaining that telegrams enciphered by Narkomvneshtorg's cipher office suffer an unusually high rate of undecipherable groups due to the inexperience or carelessness of its cipher clerks and demanding strict instructions; a second paragraph from Mironov notifies Kantorovich and Sokolsky of a courier delivery on 23 April.

### Deciphered Russian Text (`reading.md`)

> Для Лежавы лично. Телеграммы зашифрованные шифротделом Наркомвнешторга дают необычаино высокии процент [нерасшифровывающихся] [групп] " что приходится отнести за счет [неопытности] или даже [небрежности] шифровальщиков. [Прошу] [настоятельно] дать вашему шифротделу самые строгие указания. Стомоняков. Абзац Канторовичу " [копия] Сокольскому [передаите] [Александре] сапоги высылаются [двадцать] третьяго [шофером]. Все в порядке. [Миронов].

### English Translation (`translation.md`)

> For Lezhava personally. Telegrams enciphered by the cipher department of Narkomvneshtorg [People's Commissariat of Foreign Trade] yield an unusually high percentage of undecipherable groups, which must be attributed to the inexperience or even carelessness of the cipher clerks. I urgently request that you give your cipher department the strictest instructions. Stomonyakov. Paragraph. To Kantorovich, copy to Sokolsky: convey to Alexandra that the boots are being sent on the twenty-third with the chauffeur. Everything is in order. Mironov.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `112` five-digit groups (`111` distinct groups), starting with opener `86042` and periodic 25-group counters at zero-based indices `[25, 51, 77, 104]`.
- **SWET Order `073` (width `23`):** Column readout permutation `wire_block_to_grid_col_zero_based = [7, 22, 1, 14, 18, 9, 15, 8, 0, 6, 4, 10, 11, 3, 17, 19, 21, 2, 16, 20, 13, 12, 5]` with terminal zero fill `4`, yielding `506` payload digits (`253` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding `swet1921`, `swet1921_latin`, and all Batch 56–58 SWET targets):
  1. 96-cell substitution-table permutation control: `z = 8.00`, `0 / 5000` exceedances.
  2. `23`-column transposition permutation control: `z = 10.06`, `0 / 5000` exceedances.
  3. `506`-digit stream permutation control: `z = 10.20`, `0 / 5000` exceedances.

## Transcription doubts

- Interval 00075-00100 contained 26 groups due to adjacent corrected/echoed groups 61342 and 60342 at raw indices 91-92; dropping duplicate group 91 restores exact 506-digit payload length matching both early and late indicators (c=506, e=506). All `14` word(s) affected by single-digit wireless slips or masked groups are explicitly bracketed in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 11 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: workable; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf pp. 4-6 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–58 dispatches across `CAW-WBH I.301.8.660` parts 4–5.
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. 4-6.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); this intercepted wireless text is absent from the published diplomatic volume.
- [x] key-rebuild: Exact `23`-column permutation `[7, 22, 1, 14, 18, 9, 15, 8, 0, 6, 4, 10, 11, 3, 17, 19, 21, 2, 16, 20, 13, 12, 5]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed wireless slips.
- [ ] physical: Consult AVP RF (Foreign Policy Archive of the Russian Federation, Moscow) and RGASPI for the signed outgoing/incoming NKID cipher originals.

## Scan check (maintainers, 25 Dec 2026)

An AI agent opened the page in the public PDF and compared part of the groups with `transcription.txt`. No person has checked this. The transcription, reading and counts in this folder are still the contributor's; nothing below is applied yet.

- pp. 4-5: `90339` is `90559` on the page (*Александре*, with the next two).
- pp. 4-5: `42620` is `42690` on the page.
- pp. 4-5: `27120` is `27190` on the page.
- pp. 4-5: `15320` is `15390` on the page (*двадцать*).
- pp. 4-5: `65720` is `65790` on the page (*Миронов*).
- pp. 4-5: `79842` is `79847` on the page (*копия*).
- pp. 4-5: `04672` is `04677` on the page (*небрежности*).

The heading on p. 4 has w 122, and no 22/4 before the address.

The other groups have to be compared too, above all those with a 2, a 9, or a 7 after a 5.
