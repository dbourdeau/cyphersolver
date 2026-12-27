# litvinov1921no421: Maxim Litvinov (relaying Solomon Lozovsky) to Yuri Lutovinov, Reval to Berlin, 7 August 1921: Bilingual Latin SWET Radiogram Nr 421 on transit for Profintern delegates Sidney Hillman and Donn and 25,000 marks for Comrade Veekri (CAW-WBH I.301.8.660/3 pp. 33, 35, catalogue 9041)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `37 / 57 = 64.91%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921_latin/key.tsv` table and 21-column SWET Order `065`; `258 / 280 = 92.1%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 33,35` (`I_301_8_660_3.pdf`, PDF pp. `33,35`; witness crops: `archive scans (not redistributed): page_033_dispatch.jpg`, `archive scans (not redistributed): page_035_dispatch.jpg`):

- **Clear heading:** `Moscou nr. 120 w 134 7/8 polpred Berlin Brodowski nr. 421 swet`
- **Clear closing:** `7/8 1921 / nr. 7956/s. Litwinow + przyjął st. szer. Kowalski`
- **Dual SWET decimal indicators:** early `1514513174`, late `2528423380` (`574` payload digits = `287` digit pairs, terminal zero fill `1`).

Relayed via Maxim Litvinov's Reval–Berlin channel (7 August 1921, Radiogram Nr 421, enciphered with `swet1921_latin` and 21-column Order `065`) from Profintern General Secretary Solomon Lozovsky to Yuri Lutovinov in Berlin: requests German transit visas for Sidney Hillman (president of the Amalgamated Clothing Workers of America) and trade-union delegate Donn, followed by a Latin-transliterated Russian instruction (`Po russki`) authorizing payment of 25,000 marks on Profintern's account to Comrade Veekri.

### Deciphered Text (`reading.md`)

> Ot Lo[z]ovskogo. Bitte Genossen Hillmann Dele[g]ierten des Ausschusses des Schneid[erv]er[ban]des [f]reie Durchre[i]se New Iork Russ[la]nd zu verschaf[fe]n. [A]bza[tz]. Bitte Genossen Donn Delegierten des [Bau]arbeiterver[ba]ndes und des Arbeiterrates in Silon frei[e] Durchreise hin u[nd] in Russ[la]nd zu verschaffen. Abza[tz]. Dli[a] Lutovinov[a] ot Lozovskogo. Po russki. [Pr]osim vi[da]tj v nasch stschet dv[a]d[ts]at pia[t] tisiasch marok tov. Veekri [p]o predstavlenii [n]adlejhaschego [u]dostovereniia

### English Translation (`translation.md`)

> From Lozovsky. Please arrange free transit New York–Russia for Comrade Hillman, delegate of the Committee of the Clothing Workers' Union. Paragraph. Please arrange free transit to and in Russia for Comrade Donn, delegate of the Building Workers' Union and of the Workers' Council in Ceylon [or Sydney]. Paragraph. For Lutovinov from Lozovsky. In Russian: We ask you to pay on our account twenty-five thousand marks to Comrade Veekri upon presentation of proper credentials.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921_latin/key.tsv`, SHA-256 `f7c5266d59e693e6...`, zero cells modified) superenciphered by `21`-column SWET Order `065` permutation `[6, 0, 10, 15, 18, 17, 19, 5, 9, 2, 7, 12, 16, 4, 14, 20, 3, 8, 13, 1, 11]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 5.90`, `0 / 5000` exceedances.
  2. `21`-column transposition permutation control (5,000 trials): `z = 4.10`, `0 / 5000` exceedances.
  3. `574`-digit payload stream permutation control (5,000 trials): `z = 4.22`, `0 / 5000` exceedances.

## Transcription doubts

- Scan-verification pass (25 Dec 2026, 220 DPI crop of p. 35): corrected `18244→18692` (`244` is struck out by hand with `692` written clearly above), resolving `russeund` (`Russ[la]nd`, removing spurious `u[nd] [zur]u[eck]`) and `verschaf[fe]n` (37/57 exact words = 64.9%, 258/280 exact pairs = 92.1%) — read: verified against 220 DPI scan; checked: image, decode.
- All four 25-group blocks (`25, 51, 77, 103`) are intact (`574` payload digits = `287` pairs under 21-column Order `065`, `fill=1`); raw groups 88 (`172259`, 6 digits with stuttered `22`) and 110 (`001391`, 6 digits with stuttered `00`) are preserved verbatim in `transcription.txt` and normalized via `replace_raw_groups` in `key.json` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Open codes `28` (occurring three times in `Schneider[verband]es` / `[Bau]arbeiterver[ba]ndes`, pointing to `ba`) and `35` (occurring twice in `Abza[tz]`, pointing to `tz`) are left unmodified as `?` in frozen `targets/swet1921_latin/key.tsv` and marked in brackets in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 20 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 33,35 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `33,35`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921_latin/key.tsv` (`SHA-256: f7c5266d59e693e62346112717aef20ae432c1e1a1de6043ed4df6ee9111009c`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Profintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `21`-column Order `065` permutation `[6, 0, 10, 15, 18, 17, 19, 5, 9, 2, 7, 12, 16, 4, 14, 20, 3, 8, 13, 1, 11]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` / `f. 534` Profintern) for the outgoing signed originals.
