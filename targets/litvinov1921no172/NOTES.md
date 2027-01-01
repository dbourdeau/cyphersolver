# litvinov1921no172: Georgy Chicherin to Maxim Litvinov, Moscow to Berlin, 4 May 1921: SWET Radiogram Nr 172 (Moscow Nr 20/53/s) enquiring after Sheinman and Kopp and relaying an INO-Cheka report barring Engineer Anchits from Soviet missions after criticizing the refusal to greet the Kronstadt rebels (CAW-WBH I.301.8.660/4 p. 73, catalogue 9090)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `32 / 41 = 78.05%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 21-column SWET Order `080`; `169 / 179 = 94.4%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 4, PDF p. 73` (`I_301_8_660_4.pdf`, PDF pp. `73`):

- **Clear heading:** `nr 33 w 94 - berlin maassenstrasse neun - litwinoff - nr 172 swet`
- **Clear closing:** `nr 20/53/s 4 mai 1921`

Moscow NKID dispatch Nr 172 (20/53/s) to Maxim Litvinov at Maassenstrasse 9 in Berlin asking why no word has arrived on Aaron Sheinman's arrival and Viktor Kopp's whereabouts, and transmitting an INO-VChK (Foreign Department of the Cheka) intelligence report that Engineer Anchits protested at a Berlin engineers' meeting over its failure to send greetings to the Kronstadt rebels and must be dismissed from Soviet missions abroad.

### Deciphered Russian Text (`reading.md`)

> Почему нет сведении о приезде Шеин[мана] [и] где Копп. Иновече[к]а сообщает инженер Анчиц на собрании ин[же]неров в Берлине по поводу [Крон]штадтского восстания выражал недовольство ввиду [отказа] собрания пос[ла]ть при[ве]тствие [восставшим]. Иновечека указывает на недопустимость дальнеишеи службы инженера Анчица в наших миссиях

### English Translation (`translation.md`)

> Why is there no information on the arrival of Sheinman [and] where is Kopp. INO-VChK [Foreign Department of the Cheka] reports that Engineer Anchits, at a meeting of engineers in Berlin concerning the Kronstadt uprising, expressed dissatisfaction over the meeting's [refusal] to send a greeting to the [rebels]. INO-VChK points out the inadmissibility of Engineer Anchits's further service in our missions.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `80` five-digit groups (`399` inked digits, `80` distinct groups), starting with opener `86420` and periodic 25-group counters at zero-based indices `[25, 51, 77]`.
- **SWET Order `080` (width `21`):** Column readout permutation `wire_block_to_grid_col_zero_based = [12, 10, 9, 11, 8, 13, 7, 2, 6, 15, 19, 0, 1, 18, 16, 5, 17, 20, 3, 14, 4]` with terminal zero fill `0`, yielding `360` payload digits (`180` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding all Batch 56/57 SWET targets and `swet1921`):
  1. 96-cell substitution-table permutation control: `z = 7.33`, `0 / 5000` exceedances.
  2. `21`-column transposition permutation control: `z = 9.25`, `0 / 5000` exceedances.
  3. `360`-digit stream permutation control: `z = 9.40`, `0 / 5000` exceedances.

## Transcription doubts

- `L02.G7` (`1576.`, PDF p. 73, row 2, group 7): Written as four digits followed by a missing-digit dot (`1576.`), falling at pair `109` (`1?`) in `пос[ла]ть` (`17 = ла`). Preserved verbatim as `1576.` in `transcription.txt` and masked in `replay.py` and `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Nine additional single-digit reception slips (`Шеин[мана]`, `[и]`, `Иновече[к]а`, `ин[же]неров`, `[Крон]штадтского`, `вви[д]у`, `[отказа]`, `при[ве]тствие`, `[восставшим]`) are bracketed in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 9 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_4.pdf pp. 73 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–57 dispatches across `CAW-WBH I.301.8.660` parts 4–5 (`#6486` and `#9079` independently cross-verify the independently recovered (matching David Oranchak's 21 Dec 2026 order for #9079) 21-column Order `076` with zero free parameters on `#6486`).
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_4.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `73`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); covert NKID/Comintern/Cheka wires in this series were omitted from published Soviet diplomatic volumes.
- [x] key-rebuild: Exact `21`-column permutation `[12, 10, 9, 11, 8, 13, 7, 2, 6, 15, 19, 0, 1, 18, 16, 5, 17, 20, 3, 14, 4]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult RGASPI (Comintern Executive Committee / Small Bureau Fonds `f. 495` and West European Secretariat `f. 499`) and AVP RF Moscow for the signed outgoing Russian originals.
