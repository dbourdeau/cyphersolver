# lenin1921no183: Vladimir Lenin (via Georgy Chicherin) to Viktor Kopp and Yuri Lutovinov, Moscow to Berlin, 7 May 1921: SWET Radiogram Nr 183 ordering a visa for Grigory Shklovsky, rebuking Lutovinov for opposing a Politburo resolution, and instructing Kopp secretly to deliver Lenin's letter to Paul Levi and Clara Zetkin via Thomas (CAW-WBH I.301.8.660/4 pp. 104-105, catalogue 9094)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `56 / 79 = 70.89%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 20-column SWET Order `058`; `267 / 290 = 92.1%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF pp. 104-105` (`I_301_8_660_4.pdf`, PDF pp. 104-105):

- **Clear heading:** `nr 104 w 147 moskau – kopp berlin maassenstrasse neun zaotsutstwiem koppa lutowinofu – nr 183 swet 24096`
- **Clear closing:** `tschitscherin - ar -`

Personal secret telegram signed by Vladimir Lenin (transmitted via Chicherin as Moscow-Berlin SWET Nr 183 on 7 May 1921, 600 payload digits, 20-column Order 058): (1) orders an immediate visa for Old Bolshevik Grigory Shklovsky and rebukes Berlin deputy representative Yuri Lutovinov for opposing an unchallenged Politburo decision; (2) instructs Viktor Kopp urgently and secretly to tell Comintern West European Secretariat head 'Thomas' (Jacob Reich) to deliver Lenin's private letter on the March Action crisis immediately to German Communist leaders Paul Levi and Clara Zetkin and return a copy to Lenin.

### Deciphered Russian Text (`reading.md`)

> Прошу [немед]ле[нно] выдать ви[з]у [за]мпредстави[те]льства д[л]я [Ш]к[ло]вского прошу Луто[ви]нова пре[к]ратить свою оппозицию которая и незак[он]на ибо есть решение Политбюро никем не опротестова[нно]е и неправильна по существу ибо никто не выд[ви]гает Шкловского на высокие посты а ре[ч]ь идет то[лько] о по[мо]щи его семье и [и]спользовании [ра]ботника Абзац П[ро]шу Коппа спешно и секретно передать Томасу что прошу его мое [пи]сьмо к Леви и Цетки[н] передать немедленно адресатам при[ч]ем я просил бы с[н]ять с етого письм[а] копи[ю] и прис[лать] ее мне. Лени[н]

### English Translation (`translation.md`)

> I request that a deputy-mission visa be issued immediately for Shklovsky; I request Lutovinov to cease his opposition, which is both unlawful—since there is a Politburo decision protested by no one—and wrong in substance, since no one is nominating Shklovsky for high posts, rather it is only a matter of assisting his family and making use of a worker. Paragraph. I request Kopp urgently and secretly to convey to Thomas [Jacob Reich] that I ask him to deliver my letter to [Paul] Levi and [Clara] Zetkin immediately to the addressees, and I would ask that a copy of this letter be made and sent to me. Lenin.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `130` five-digit groups (`129` distinct groups), starting with opener `24096` and periodic 25-group counters at zero-based indices `[25, 51, 77, 103, 129]`.
- **SWET Order `058` (width `20`):** Column readout permutation `wire_block_to_grid_col_zero_based = [8, 12, 10, 4, 17, 3, 9, 15, 2, 18, 7, 1, 6, 11, 13, 0, 14, 5, 16, 19]` with terminal zero fill `0`, yielding `600` payload digits (`300` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding `swet1921`, `swet1921_latin`, and all Batch 56–58 SWET targets):
  1. 96-cell substitution-table permutation control: `z = 5.59`, `0 / 5000` exceedances.
  2. `20`-column transposition permutation control: `z = 8.41`, `0 / 5000` exceedances.
  3. `600`-digit stream permutation control: `z = 8.73`, `0 / 5000` exceedances.

## Transcription doubts

- Two dotted 5-digit placeholders at raw indices 1 and 37 represent unreceived groups and must be preserved as 5-character masks so periodic counters 00025, 00050, 00075, 00100, and trailing 00000 (=00125 at index 129) sit at exact 26-slot spacing, yielding the exact 600-digit payload matching c=600 under 20-column Order 058. All `27` word(s) affected by single-digit wireless slips or masked groups are explicitly bracketed in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 23 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf pp. 104-105 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–58 dispatches across `CAW-WBH I.301.8.660` parts 4–5.
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. 104-105.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); this intercepted wireless text is absent from the published diplomatic volume.
- [x] key-rebuild: Exact `20`-column permutation `[8, 12, 10, 4, 17, 3, 9, 15, 2, 18, 7, 1, 6, 11, 13, 0, 14, 5, 16, 19]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed wireless slips.
- [ ] physical: Consult AVP RF (Foreign Policy Archive of the Russian Federation, Moscow) and RGASPI for the signed outgoing/incoming NKID cipher originals.
