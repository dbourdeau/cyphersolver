# kopp1921no328: Viktor Kopp (Boris Stomonyakov) to Georgy Chicherin for Andrei Lezhava, Berlin to Moscow, 3 May 1921: SWET Radiogram Nr 328 on Hassan Izzet's request for 24 million German marks to be transferred via the German War Ministry (CAW-WBH I.301.8.660/4 pp. 75-76, catalogue 9091)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `54 / 63 = 85.71%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 21-column SWET Order `063`; `220 / 230 = 95.7%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF pp. 75-76` (`I_301_8_660_4.pdf`, PDF pp. 75-76):

- **Clear heading:** `berlin w 112 4/5 - tschitscherin moskau - funkspruch nr 328 vom 3 mai 1921 swet 02466`
- **Clear closing:** `kopp - ar -`

Deciphered via independently recovered (009 is in swet1921_latin/orders.tsv; 063 and 077 match Oranchak's 21 Dec 2026 orders) 21-column SWET Order 063: Boris Stomonyakov asks Andrei Lezhava and Georgy Chicherin whether it is permissible to transfer 24 million German marks requested by Turkish representative Hassan Izzet (a payment also discussed in dispatch Nr 381 of 17 May, catalogue #6543) via the German War Ministry since the Berlin mission lacks cash and bank credit, appending a repeat request for undecipherable Moscow wire Nr 152.

### Deciphered Russian Text (`reading.md`)

> Для Лежавы копия Чичерину "Газзан Иццет" просит два [четыре] миллиона марок [на] основании писма Лежавы к Коппу. Во первых у [нас] нет денег на ету цель во вторых мы не можем получить такую сумму из банка на ету цель. Газзан [Иццет] [предполагает] ету сумму перевесть ему [через] германское [военное] министерство. Допустимо ли ето. [Стомоняков]. [Шифротделу] ваша нр. один пять два не расшифровывается повторите.

### English Translation (`translation.md`)

> For Lezhava, copy to Chicherin: "Hassan Izzet" requests twenty-four million marks on the basis of Lezhava's letter to Kopp. First, we have no money for this purpose; second, we cannot obtain such a sum from the bank for this purpose. Hassan Izzet proposes to transfer this sum to him through the German War Ministry [Reichswehrministerium]. Is this permissible? Stomonyakov. To the Cipher Department: your Nr. 152 does not decipher, repeat.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `101` five-digit groups (`101` distinct groups), starting with opener `02466` and periodic 25-group counters at zero-based indices `[25, 51, 77]`.
- **SWET Order `063` (width `21`):** Column readout permutation `wire_block_to_grid_col_zero_based = [11, 18, 20, 10, 3, 9, 14, 15, 6, 19, 2, 5, 7, 8, 0, 16, 1, 4, 12, 17, 13]` with terminal zero fill `3`, yielding `462` payload digits (`231` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding `swet1921`, `swet1921_latin`, and all Batch 56–58 SWET targets):
  1. 96-cell substitution-table permutation control: `z = 6.28`, `0 / 5000` exceedances.
  2. `21`-column transposition permutation control: `z = 8.44`, `0 / 5000` exceedances.
  3. `462`-digit stream permutation control: `z = 8.24`, `0 / 5000` exceedances.

## Transcription doubts

- All 101 raw groups (opener 02466, counters 00025/00050/00075, and 97 body groups) stand complete across PDF pp. 75-76 with zero dropped or surplus groups, matching dual indicators a=b=063 and c=e=462 (terminal zero fill = 3). All `9` word(s) affected by single-digit wireless slips or masked groups are explicitly bracketed in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 9 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf pp. 75-76 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–58 dispatches across `CAW-WBH I.301.8.660` parts 4–5.
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. 75-76.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); this intercepted wireless text is absent from the published diplomatic volume.
- [x] key-rebuild: Exact `21`-column permutation `[11, 18, 20, 10, 3, 9, 14, 15, 6, 19, 2, 5, 7, 8, 0, 16, 1, 4, 12, 17, 13]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed wireless slips.
- [ ] physical: Consult AVP RF (Foreign Policy Archive of the Russian Federation, Moscow) and RGASPI for the signed outgoing/incoming NKID cipher originals.
