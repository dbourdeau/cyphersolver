# brodowski1921no581: Stefan Brodowski (relaying Mikhalsky Nr 113, Part 2) to Georgy Chicherin, Berlin to Moscow, 29 June 1921: SWET Radiogram Nr 581 (continuing Nr 580) on PPS neutrality toward Witos and resolution of the Polish cabinet crisis (CAW-WBH I.301.8.660/3 p. 44, catalogue 9017)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: decoded, not read (under 45% of the words exact; strict cipher-word share `24 / 83 = 28.92%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 22-column SWET Order `081`; `313 / 344 = 91.0%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF p. 44` (`I_301_8_660_3.pdf`, PDF pp. `44`; witness crops: `archive scans (not redistributed): page_044_dispatch.jpg`):

- **Clear heading:** `nr 334 ber/lin 179 30 tchitcherin moskau.-funkspruch nummer 581 vom 29 juni 1921 swet`
- **Clear closing:** `brodovski.-`
- **Dual SWET decimal indicators:** early `8316101394`, late `9250110809` (`784` payload digits = `392` digit pairs, terminal zero fill `1`).

Relayed by Stefan Brodowski (Radiogram Nr 581 of 29 June 1921, directly continuing Nr 580 / catalogue #9013): reports that Ignacy Paderewski's daily Rzeczpospolita stayed with the Right, while the PPS, Jan Stapiński's Peasant Party, and likely the National Workers' Party offered benevolent neutrality to Witos, Finance Minister Steczkowski accepted agrarian-reform credits, and Justice Minister Stanisław Nowodworski was replaced by Bronisław Sobolewski.

### Deciphered Text (`reading.md`)

> Прод нр. пять во[се]м[ь] ноль. Орган Па[де]ревского Речь Пос[по]лита оста[ет]ся в рука[х] [п]равых. Польская [со]циалистическая [п]артия и людовц[ы] про[г]ресси[ст]ы Ста[пинс]кого конфиден[ц]иально сообщили п[ра]витель[ст]ву [Ви]тоса о благожела[те]льном [не]итр[а]литете [и] вероя[т]но тако[ва] [же] бу[де]т по[зи]ция Национально рабочеи па[р]тии [сму]щаемои то[ль]ко не[ясны]м отнош[е]нием [п]равительства [к] силез[с]кому восста[ни]ю. С[те]чковскии [со]гласи[л]ся на креди[т]ы дл[я] п[р]оведения [а]грар[но]и реформы [и] остает[ся] в прави[те]ль[ст]ве. Но[во]дворскии [за]менен [Со]болевским [и] таким [об]разом пра[ви]тельст[ве]нныи кри[з]ис ли[кв]идирова[н] н[а] ето[т] раз в откры[то]и [бо]рьбе с правыми [п]артиями приведш[е]и к существенны[м] [из]ме[не]ния[м] во [в]сем [п]о[ло]жении. Прод сле[д]

### English Translation (`translation.md`)

> Continuation of No. 580. Paderewski's organ Rzeczpospolita remains in the hands of the Right. The Polish Socialist Party [PPS] and Stapiński's progressive Peasant Party [PSL-Lewica] confidentially informed the Witos government of their benevolent neutrality, and such will probably also be the position of the National Workers' Party [NPR], troubled only by the government's unclear attitude toward the Silesian uprising. Steczkowski agreed to credits for carrying out agrarian reform and remains in the government. Nowodworski has been replaced by Sobolewski, and thus the cabinet crisis has been resolved, this time in an open struggle against the right-wing parties that has led to substantial changes in the entire situation. Continuation follows.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `22`-column SWET Order `081` permutation `[19, 18, 4, 11, 5, 13, 21, 8, 20, 6, 0, 3, 7, 14, 16, 12, 2, 17, 9, 1, 10, 15]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 6.62`, `0 / 5000` exceedances.
  2. `22`-column transposition permutation control (5,000 trials): `z = 10.08`, `0 / 5000` exceedances.
  3. `784`-digit payload stream permutation control (5,000 trials): `z = 9.97`, `0 / 5000` exceedances.

## Transcription doubts

- Between counters `00025` (index 25) and `00075` (index 67), counter `00050` and 8 ciphertext groups (`9` raw groups = `45` digits) were lost in wireless transmission (`insert_masked_group_before_raw_indices` inserts 9 masked placeholders before index 43, where raw group `2136868` also exhibits a stuttered trailing `68` signaling the receptionsplice), yielding exact dual-indicator length `784` (`392` pairs, 22-column Order `081`, `fill=1`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Missing digits on the manuscript (`4.339`, `..211`, `831LL`, `1582.`, `4249.`) are preserved verbatim in `transcription.txt` and treated as `?` open codes by `replay.py` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 59 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 44 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `44`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Profintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `22`-column Order `081` permutation `[19, 18, 4, 11, 5, 13, 21, 8, 20, 6, 0, 3, 7, 14, 16, 12, 2, 17, 9, 1, 10, 15]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` / `f. 534` Profintern) for the outgoing signed originals.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Brodovski, Berlin, to Chicherin, Moscow, 29 June 1921](https://www.ww1ciphers.com/m/2683) (his count: partially deciphered). 29% of his words stand without brackets; our key on our transcription gives 29% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).
