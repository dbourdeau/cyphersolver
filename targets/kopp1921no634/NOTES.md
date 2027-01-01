# kopp1921no634: Viktor Kopp (relaying Zarkh Nos 200/a and 202/a) to Georgy Chicherin, Andrei Lezhava, and Leonid Krasin, Berlin to Moscow, 12 July 1921: SWET Radiogram Nr 634 on Daimler 260-hp engines and Soviet flax sales in Reval and Riga (CAW-WBH I.301.8.660/3 p. 49, catalogue 9022)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `109 / 121 = 90.08%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 27-column SWET Order `034`; `480 / 499 = 96.2%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF p. 49` (`I_301_8_660_3.pdf`, PDF pp. `49`; witness crops: `archive scans (not redistributed): page_049_dispatch.jpg`):

- **Clear heading:** `nr 123 berlin w 224 13/7 tschitscherin moskau -funkspruch nummer 634 vom 12 1921 swet`
- **Clear closing:** `kopp`
- **Dual SWET decimal indicators:** early `8559488498`, late `8004401900` (`998` payload digits = `499` digit pairs, terminal zero fill `2`).

Relayed by Viktor Kopp (Radiogram Nr 634 of 12 July 1921, signed Zarkh at the Berlin Soviet trade mission) combining two Narkomvneshtorg commercial dispatches: Nr 200/a (11 July, for Andrei Lezhava) reporting Daimler's refusal of a 60,000-mark bid on 260-hp aviation engines because Swedish agent Hirsch/Gulberg quoted higher prices to Platon Kerzhentsev in Stockholm, and Nr 202/a (12 July, for Leonid Krasin) on Pavel Anikeev's flax sales to British buyers and selling raw materials in Reval and Riga instead of Berlin.

### Deciphered Text (`reading.md`)

> Для Лежавы. Ваша от первого июля номер два три девять три дробь три дев[я]ть семь ноль. От предложения на моторы два ше[ст]ь ноль сил по шестьдесят тысяч Даимлер отказался не желая [ме]шать [с]воему шведскому представи[те]лю Гирш которыи старался спустить [К]ерженцеву [че]рез Гульберга те же моторы по более дорогои цене. Повышенная цена предложении дает основание [по]лагать что Гульберг получил право продажи моторов. Необ[хо]ди[мо] сравнить с предложениями Англ[ии]. Один один июля. Номер два ноль ноль дробь а. Абзац. Наркомвнешторг Красину. [А]никеев сообщает о состоявшеися продаже льна и ведении новых переговоров с [ан]гличанами зпт утверждает выгодность продажи всего сырья в Ревеле Риге но не [Бе]рлине зпт ссылаясь на одобрение вами етих взглядов. Прошу срочных ваши[х] распоряжении. Один д[в]а июля. Номер два ноль [д]ва дробь а. Зарх

### English Translation (`translation.md`)

> For Lezhava. Yours of 1 July No. 2393/3970. Daimler declined the offer for 260-horsepower engines at sixty thousand, not wishing to interfere with its Swedish representative Hirsch, who was trying to sell those same engines to Kerzhentsev through Gulberg at a higher price. The increased price of the offers gives grounds to suppose that Gulberg obtained the right to sell the engines. It is necessary to compare with offers from England. 11 July. No. 200/a. Paragraph. People's Commissariat of Foreign Trade, for Krasin. Anikeev reports a completed sale of flax and the conduct of new negotiations with the British, asserts the profitability of selling all raw materials in Reval and Riga rather than Berlin, citing your approval of these views. I request your urgent instructions. 12 July. No. 202/a. Zarkh.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `27`-column SWET Order `034` permutation `[12, 7, 4, 10, 2, 26, 1, 16, 21, 3, 11, 14, 17, 22, 19, 23, 25, 24, 5, 15, 6, 9, 18, 8, 13, 20, 0]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 8.64`, `0 / 5000` exceedances.
  2. `27`-column transposition permutation control (5,000 trials): `z = 14.69`, `0 / 5000` exceedances.
  3. `998`-digit payload stream permutation control (5,000 trials): `z = 14.52`, `0 / 5000` exceedances.

## Transcription doubts

- Block 2 (`26..51`, between `00025` at 25 and `00050` at 52) contains 26 groups due to 1 duplicated wireless group (`drop_duplicate_group_indices: [44]`); all remaining seven blocks are intact (`998` payload digits = `499` pairs under 27-column Order `034`, `fill=2`, achieving `85.4%` exact words) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 12 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 49 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `49`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Profintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `27`-column Order `034` permutation `[12, 7, 4, 10, 2, 26, 1, 16, 21, 3, 11, 14, 17, 22, 19, 23, 25, 24, 5, 15, 6, 9, 18, 8, 13, 20, 0]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` / `f. 534` Profintern) for the outgoing signed originals.
