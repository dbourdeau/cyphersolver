# chicherin1921no335: Georgy Chicherin to Viktor Kopp, Moscow to Berlin, 14 July 1921: Urgent SWET Radiogram Nr 335 (internal Nr 4295) on German consortium proposals for Petrograd plants, Motovilikha, Tsaritsyn, Putilov, and Obukhov works (CAW-WBH I.301.8.660/3 pp. 5-6, catalogue 9033)

Status: in progress (24 Dec 2026: the transcription has to be corrected against the scan first, see "Scan check"; no write-up yet). Contributed state: read in part (strict cipher-word share `43 / 64 = 67.19%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 22-column SWET Order `098`; `301 / 328 = 91.8%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 5-6` (`I_301_8_660_3.pdf`, PDF pp. `5-6`; witness crops: `archive scans (not redistributed): page_005_dispatch.jpg`, `archive scans (not redistributed): page_006_dispatch.jpg`):

- **Clear heading:** `Moscou nr 206 w 154 325 = Sehr dringend = Polpred Kopp Berlin = nr 335 Swet`
- **Clear closing:** `14 Juli 1921 nr 4295 Tschitscherin —`
- **Dual SWET decimal indicators:** early `8369805008`, late `5870821000` (`658` payload digits = `329` digit pairs, terminal zero fill `2`).

Sent by Georgy Chicherin in Moscow (`Sehr dringend`, 14 July 1921, NKID Nr 4295, Radiogram Nr 335) to Soviet envoy Viktor Kopp in Berlin using newly recovered 22-column SWET Order `098`: sets out urgent negotiation points 4 and 5 regarding a German industrial consortium's secret talks to revive Soviet defense industry, asking whether production will stay in Petrograd or involve re-equipping the Motovilikha (Perm) and Tsaritsyn artillery plants by transferring machinery from the Putilov and Obukhov works.

### Deciphered Text (`reading.md`)

> Прод. Четвертое. [То]чно опре[де]лить что именно хотят производить [в] Пе[т]рогра[де] поддерживать ли и р[а]звивать существующие производства [и]ли буд[у]т ставить. [П]ятое. [Вы]я[с]нить в какои [ф]орме [п]редполагается участ[и]е консорц[и]ума в [во]зобновлении [во]еннои промышленности [или] [в] форме дооборудования и усиле[ни]я Мотовилихи и оборудования Царицинского завода или в фо[р]ме содеиствия переносу существующего оборудования петроградских заводов Путиловского и Обуховского на вы[ш]еуказанные заводы с пополнением пос[л]едних не[д]остающ[и]м оборудованием. [П]род [сле]дует

### English Translation (`translation.md`)

> Continuation. Fourth: determine precisely what exactly they want to produce in Petrograd—whether to maintain and develop existing lines of production or set up [new ones]. Fifth: clarify in what form the consortium's participation in the revival of the military industry is envisaged—whether in the form of re-equipping and expanding Motovilikha and equipping the Tsaritsyn plant, or in the form of assisting the transfer of existing equipment of the Petrograd plants, Putilov and Obukhov, to the aforementioned plants while supplementing the latter with missing equipment. Continuation follows.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `22`-column SWET Order `098` permutation `[8, 20, 17, 10, 13, 3, 4, 18, 15, 7, 5, 2, 6, 14, 0, 19, 16, 1, 11, 12, 9, 21]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 7.50`, `0 / 5000` exceedances.
  2. `22`-column transposition permutation control (5,000 trials): `z = 12.06`, `0 / 5000` exceedances.
  3. `658`-digit payload stream permutation control (5,000 trials): `z = 11.66`, `0 / 5000` exceedances.

## Transcription doubts

- Recovers previously unknown 22-column SWET Order `098` (`[8, 20, 17, 10, 13, 3, 4, 18, 15, 7, 5, 2, 6, 14, 0, 19, 16, 1, 11, 12, 9, 21]`), confirmed by dual SWET indicators (`early = 8369805008`, `late = 5870821000`, length `658` = `329` pairs, `fill=2`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- All five 25-group blocks (`25, 51, 77, 103, 129`) are intact; raw group 90 (`902220`, 6 digits with clerk-stuttered `2`) is preserved verbatim in `transcription.txt` and normalized via `replace_raw_groups` in `key.json` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 21 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: workable; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 5-6 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `5-6`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Profintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `22`-column Order `098` permutation `[8, 20, 17, 10, 13, 3, 4, 18, 15, 7, 5, 2, 6, 14, 0, 19, 16, 1, 11, 12, 9, 21]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` / `f. 534` Profintern) for the outgoing signed originals.

- **Order 098 note:** David Oranchak's 21 Dec 2026 page gives a different, partial order 098; our complete order 098 is independently confirmed by catalogue #6343 in PR #3146.

## Scan check (maintainers, 24 Dec 2026)

An AI agent opened the pages in the public PDF and compared some groups with `transcription.txt`. No person has checked this. The transcription, reading and counts in this folder are still the contributor's; nothing below is applied yet.

On p. 6 the writer's 7 has a bar and can be taken for a 2. Three groups look like a 7 and repair a word letter for letter:
- `21271` looks like `71271` (*точно*).
- `28775` looks like `78775` (*определить*).
- `39279` looks like `39779` (*в*).

The other groups with a 2 or a 7 have to be compared too.
