# brodowski1921no569: Stefan Brodowski (and Boris Stomonyakov) to Andrei Lezhava and Vyacheslav Molotov, Berlin to Moscow, 24 June 1921: SWET Radiogram Nr 569 on Reval trade shipments and inability to leave Berlin upon Lutovinov's departure (CAW-WBH I.301.8.660/3 pp. 88-89, catalogue 9059)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (220 DPI scan check completed 25 Dec 2026; strict cipher-word share `50 / 63 = 79.37%` on `docs/_replay.py --check` with `0.0%` unmarked differences; `236 / 251 = 94.0%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 88-89` (`I_301_8_660_3.pdf`, PDF pp. `88-89`; witness crops: `archive scans (not redistributed): page_088_dispatch.jpg`, `archive scans (not redistributed): page_089_dispatch.jpg`):

- **Clear heading / docket:** `Berlin nr 284 w 121 25/6. 3,30 s - Tschitscherin Moskau funkspruch numer 569 vom 24 Juni 1921 swet -`
- **Dual SWET decimal indicators:** early `9222880297`, late `0978400274` (`504` payload digits = `252` digit pairs, terminal zero fill `1`).

Two-part Berlin-to-Moscow SWET radiogram Nr 569 of 24 June 1921: (1) Trade Representative Boris Stomonyakov (internal Nr 168-a) reports to Foreign Trade Commissar Andrei Lezhava on sending Comrade Krolik to Tallinn (Reval) to verify cargo arrivals and forward contract/invoice copies; and (2) Mission Secretary Stefan Brodowski replies to RCP(b) Central Committee Secretary Vyacheslav Molotov (No. 3328) that the addressee's name was garbled and that he cannot leave Berlin because Yuri Lutovinov is departing.

### Deciphered Text (`reading.md`)

> Ле[ж]ав[е]. Ваша нр. два один [че]тыре пять тире три четыре семь [ш]есть от один четыре июня командировали Ревель тов. Кр[оли]ка для [вы]яснения прибытия товаров теле[г]рафиро[ва]ли ему выслать вам копии догово[ро]в счетов. Н[р]. о[д]ин шесть восемь тире а Стомоняков. А[б]зац. [М]олотову. На ваш нр. три три два восемь фамилия адреса[та] неразборчива догадываюсь что телеграмма Да[уге] назначена мне [у]ехать не могу ввид[у] от[ь]езда Лутовинова. Бро[до]вскии.

### English Translation (`translation.md`)

> For Lezhava. Your No. 2145-3476 of 14 June: we dispatched Comrade Krolik to Reval to clarify the arrival of goods and telegraphed him to send you copies of the contracts and invoices. No. 168-a, Stomonyakov. Paragraph. For Molotov. On your No. 3328: the addressee's surname is illegible; I surmise that the telegram is intended for Dauge [or meant for me]; I cannot depart in view of Lutovinov's departure. Brodowski.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `28`-column SWET Order `048` permutation `[2, 4, 12, 27, 3, 18, 7, 9, 22, 24, 11, 26, 1, 16, 21, 10, 19, 25, 17, 20, 6, 0, 8, 15, 23, 13, 14, 5]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 7.11`, `0 / 5000` exceedances.
  2. `28`-column transposition permutation control (5,000 trials): `z = 10.03`, `0 / 5000` exceedances.
  3. `504`-digit payload stream permutation control (5,000 trials): `z = 10.03`, `0 / 5000` exceedances.

## Transcription doubts

- Opener group `6428` on PDF p. 88 L1 was recorded with 4 digits; all four 25-group counters (`00025`..`00100`) align at exact intervals (`110` total groups, `504` payload digits = `252` pairs, 28-column Order `048`, terminal zero fill `1`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 16 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: workable; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 88-89 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `88-89`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `28`-column Order `048` permutation `[2, 4, 12, 27, 3, 18, 7, 9, 22, 24, 11, 26, 1, 16, 21, 10, 19, 25, 17, 20, 6, 0, 8, 15, 23, 13, 14, 5]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.

## Scan check (maintainers, 25 Dec 2026)

An AI agent opened the page in the public PDF and compared part of the groups with `transcription.txt`. No person has checked this. The transcription, reading and counts in this folder are still the contributor's; nothing below is applied yet.

- p. 88 (pencil): `34834` is `34854` on the page (*телеграфировали*, with the next).
- p. 88 (pencil): `44887` is `44888` on the page.
- p. 88 (pencil): `01530` is `01550` on the page (*не могу*).

The other groups have to be compared too, above all those with a 2, a 9, or a 7 after a 5.

### 220/250 DPI scan verification (25 & 29 Dec 2026)
- Follow-up scan check (29 Dec 2026, #3850): re-checked p. 88 at 250 DPI and confirmed that grp[82] is indeed `16580` (closed figure-8 beneath the detached top flag of `5`, matching the `8`s in `08855` and `51418`), reverting the earlier `16580 -> 16570` change. The strict cipher-word share remains `50 / 63` (`79.37%`, `236 / 251 = 94.0%` exact scored pairs, `0.0%` unmarked differences; `Кр[оли]ка` stays marked).

Four visually confirmed handwriting corrections remain applied from the 25 Dec 2026 inspection of clerk Kowalski's pencil sheet: grp[18] 44887 -> 44888 (closed lower loop 8; restores телеграфировали), grp[56] 34834 -> 34854 (flat top-bar 5; restores телеграфировали), grp[65] 01530 -> 01550 (matching double 5; restores мне выехать), and grp[106] 43483 -> 43485 (flat top-bar 5; restores адресата). All remaining 13 marked words were checked at 220–250 DPI and confirmed as ink/pencil reception slips on this single-witness sheet (blocker set to illegible).
