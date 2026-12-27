# kopp1921no203: Viktor Kopp (relaying Mikhalsky Nr 92 of 7 April) to Georgy Chicherin, Berlin to Moscow, 9 April 1921: SWET Radiogram Nr 203 on French Envoy Panafieu's intervention in the Polish cabinet crisis over Upper Silesia (CAW-WBH I.301.8.660/3 pp. 107-109, catalogue 6274)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `49 / 77 = 63.64%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 21-column SWET Order `096`; `305 / 336 = 90.8%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 107-109` (`I_301_8_660_3.pdf`, PDF pp. `107-109`; witness crops: `archive scans (not redistributed): page_107_dispatch.jpg`, `archive scans (not redistributed): page_108_dispatch.jpg`, `archive scans (not redistributed): page_109_dispatch.jpg`):

- **Clear heading:** `z poz do msp odebrano dnia 11.IV.1921 20 godz. 25 min. przez Elert | nr 134 berlin 4/58 - moskau - funkspruch nr 203 vom 9 april 1921 swet`
- **Clear closing:** `Kopp ar`
- **Dual SWET decimal indicators:** early `9247605762`, late `6572021000` (`682` payload digits = `341` digit pairs, terminal zero fill `3`).

Relayed by Viktor Kopp in Berlin (Radiogram Nr 203 of 9 April 1921; intelligence report Nr 92 from Mikhalsky citing a 7 April Foreign Ministry bulletin): reports French Minister in Warsaw Hector de Panafieu threatening to withdraw French support on Upper Silesia unless Poland retains Foreign Minister Eustachy Sapieha and Finance Minister Jan Kanty Steczkowski and keeps the Sejm in session, prompting Józef Piłsudski to refuse Steczkowski's resignation.

### Deciphered Text (`reading.md`)

> Нр девяност[о] два от Мих[а]льско[го] из Б[ю]лл. М. [И]. Д. се[д]ьмого апр[е]ля. [П]равительст[ве]нныи [к]риз[и]с ослож[н]яетс[я] [в]мешательством ф[ра]нцу[з]скаго посла Панафие добившагося и даже официальнаго опровержения в пресе слухов о кризисе. П[о]д угро[з]ою непо[д]держ[ки] Польши в [Си]ле[з]ском вопросе П[ана]фие требует оставлени[я] теперешняго кабинета в особе[н]ности Сапеги и Стечковскаго а та[к]же нероспускания Се[и]ма до конца года. [П]илсудскии ввиду етого не приня[л] отставки Стечков[с]кого и требует от [него] остават[ь]ся на по[с]ту по краинеи мере до рати[ф]икации решения Силезскаго вопроса. П[р]од. [с]лед.

### English Translation (`translation.md`)

> No. 92 from Mikhalsky, from the Bulletin of the Ministry of Foreign Affairs of 7 April. The cabinet crisis is complicated by the intervention of the French envoy Panafieu, who even secured an official press denial of rumors about a crisis. Under threat of withholding support for Poland on the Silesian question, Panafieu demands the retention of the present cabinet, particularly Sapieha and Steczkowski, as well as the non-dissolution of the Sejm until the end of the year. In view of this, Piłsudski did not accept Steczkowski's resignation and demands that he remain at his post at least until ratification of the decision on the Silesian question. Continuation follows.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `21`-column SWET Order `096` permutation `[7, 9, 8, 11, 14, 19, 16, 13, 18, 0, 12, 15, 1, 5, 6, 10, 3, 20, 4, 17, 2]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 6.47`, `0 / 5000` exceedances.
  2. `21`-column transposition permutation control (5,000 trials): `z = 10.12`, `0 / 5000` exceedances.
  3. `682`-digit payload stream permutation control (5,000 trials): `z = 9.92`, `0 / 5000` exceedances.

## Transcription doubts

- Scan-verification pass (25 Dec 2026, 220 DPI crops of pp. 107–109): corrected 14 handwritten `9`/`2`, joined `51`/`57`, `1`/`7`, and `5`/`3` slips (`72157→72151`, `57063→51063`, `20368→90368`, `20972→90972`, `20701→20101`, `12220→12290`, `55716→55116`, `28397→28597`, `85700→85100`, `57584→51584`, `20843→90843`, `19557→19551`, `57213→51213`, `90030→90050`); remaining discrepancies (e.g., `23072`, `45763`, `15719`, smudged `22932`) match the ink on the intercept sheet and remain bracketed — read: verified against 220 DPI scan; checked: image, decode.
- Counter intervals (`00025` at 26, `00050` at 53, `00075` at 79, `00100` at 104, `00125` at 131) reveal single duplicated wireless groups in Blocks 1, 2, and 5 (`drop_duplicate_group_indices: [14, 49, 109]`) and 1 missing group in Block 4 (`insert_masked_group_before_raw_indices: [86]`), yielding exact dual-indicator payload length `682` (`341` pairs, `fill=3`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Pre-reform genitive endings (`официальнаго`, `теперешняго`, `Стечковскаго`, `Силезскаго`) and single-`с` `в пресе` appear verbatim in the enciphered Russian stream and are preserved unemended — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 28 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 107-109 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `107-109`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Profintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `21`-column Order `096` permutation `[7, 9, 8, 11, 14, 19, 16, 13, 18, 0, 12, 15, 1, 5, 6, 10, 3, 20, 4, 17, 2]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` / `f. 534` Profintern) for the outgoing signed originals.

## Scan check (maintainers, 24 Dec 2026)

An AI agent opened the pages in the public PDF and compared some groups with `transcription.txt`. No person has checked this. The transcription, reading and counts in this folder are still the contributor's; nothing below is applied yet.

The writer's 9 is often taken for 2, and a 1 joined to a 5 for 7:
- p. 107: `72157` is `72151` on the page (*официально* letter for letter).
- p. 108: `20368` is `90368`; `20972` is `90972` (*два*); `12220` is `12290`; `28397` is `28597` (*не*); `20843` is `90843`; `57063` looks like `51063` (*отставки*).
- p. 109: `19557` looks like `19551` (*кризисе*); `57213` looks like `51213` (*Сапеги*).

The other groups with a 2, a 9, or a 7 after a 5 have to be compared too.

### Scan-check resolution (25 Dec 2026)

All 149 groups on CAW-WBH I.301.8.660/3 pp. 107–109 were re-verified at 220 DPI on 25 Dec 2026, confirming all 9 maintainer-flagged digits plus 5 additional `2`/`7`/`9`/`51`/`5` misreadings (p. 107: `72157→72151`; p. 108: `57063→51063`, `20368→90368`, `20972→90972`, `20701→20101`, `12220→12290`, `55716→55116`, `28397→28597`, `85700→85100`, `57584→51584`, `20843→90843`; p. 109: `19557→19551`, `57213→51213`, `90030→90050`), raising exact words from 42/77 (54.5%) to 49/77 (63.6%) and exact scored pairs from 291/336 (86.6%) to 305/336 (90.8%) with 0.0% unmarked differences.
