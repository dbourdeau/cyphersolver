# kopp1921no206: Viktor Kopp (relaying Mikhalsky Nr 92 continuation) to Georgy Chicherin, Berlin to Moscow, 9 April 1921: SWET Radiogram Nr 206 on Polish Centrolew strength, Jan Dabski's bid to replace Sapieha, and failed Polish loan talks in Washington (CAW-WBH I.301.8.660/3 pp. 113-114, catalogue 11260)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (220 DPI scan check completed 25 Dec 2026; strict cipher-word share `33 / 45 = 73.33%` on `docs/_replay.py --check` with `0.0%` unmarked differences; `178 / 193 = 92.2%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 113-114` (`I_301_8_660_3.pdf`, PDF pp. `113-114`; witness crops: `archive scans (not redistributed): page_113_dispatch.jpg`, `archive scans (not redistributed): page_114_dispatch.jpg`):

- **Clear heading / docket:** `p113 bottom (blue file 3014 on p114, pencil III b / 393 on p114, archival 284/285): nr 137 berlin w 97 - tschitscherin moskau - funkspruch nr 206 vom 9 april 1921 funkspruch nr 206 = swet (p114 top: ciąg dalszy)`
- **Dual SWET decimal indicators:** early `1503404766`, late `3233619084` (`386` payload digits = `193` digit pairs, terminal zero fill `4`).

Relayed by Viktor Kopp in Berlin (SWET Radiogram Nr 206 of 9 April 1921; concluding Mikhalsky's Warsaw intelligence report Nr 92 begun in Batch 59 catalogue #6274 / Radiogram Nr 203): reports growing center-left momentum in the Polish Sejm as Prime Minister Wincenty Witos's Piast party shifts leftward and Riga peace negotiator Jan Dabski maneuvers to replace Foreign Minister Eustachy Sapieha, while noting Washington's refusal of a US loan despite welcoming the March 1921 Treaty of Riga and Polish Constitution.

### Deciphered Text (`reading.md`)

> Прод след нр девяносто два все же комб[и]нац[и]я центролева чувств[у]ет себя все силь[не]е партия Витоса все более склоняется влево Домбскии стремится занять ме[с]то С[а]пег[и]. [Не] удалос[ь] убедить [Ва]шинг[то]н [да]ть заем Польше заключение мира с Ро[с]сие[и] и принятие де[мо]кр конституц[ии] произвело в Вашингтоне благоприятное в[пе]чатление. Михальскии.

### English Translation (`translation.md`)

> Continuation of No. 92: nevertheless, the center-left [Centrolew] combination feels ever stronger; Witos's party leans increasingly to the left, and Dabski seeks to take Sapieha's place. Efforts to persuade Washington to grant a loan to Poland did not succeed, although the conclusion of peace with Russia and adoption of a democratic constitution made a favorable impression in Washington. Mikhalsky.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `21`-column SWET Order `094` permutation `[4, 2, 7, 9, 17, 1, 19, 16, 14, 6, 18, 15, 10, 13, 0, 3, 12, 11, 8, 5, 20]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 4.89`, `0 / 5000` exceedances.
  2. `21`-column transposition permutation control (5,000 trials): `z = 6.64`, `0 / 5000` exceedances.
  3. `386`-digit payload stream permutation control (5,000 trials): `z = 6.61`, `0 / 5000` exceedances.

## Transcription doubts

- All three 25-group counters (`00025`, `00050`, `00075`) align without a single dropped or duplicated group (`86` raw groups, `386` payload digits = `193` pairs, 21-column Order `094`, terminal zero fill `4` from `20000`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 13 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 113-114 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `113-114`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `21`-column Order `094` permutation `[4, 2, 7, 9, 17, 1, 19, 16, 14, 6, 18, 15, 10, 13, 0, 3, 12, 11, 8, 5, 20]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.

### 220 DPI scan verification (25 Dec 2026)
Two visually confirmed handwriting corrections applied after 220 DPI inspection: grp[8] 85744 -> 85144 (unbarred 1 in early-indicator digit; plaintext unchanged) and grp[82] 93142 -> 93147 (barred 7; restores впечатление). All remaining 12 marked words were checked at 220 DPI and confirmed as original reception/clerk slips on this single-witness sheet (blocker set to illegible).
