# lutovinov1921no371: Yuri Lutovinov to Georgy Chicherin, Berlin to Moscow, 13 May 1921: Complete 864-digit SWET Radiogram Nr 371 on the Czech press, Karel Kramář's Národní listy, Teschen Silesia, the Little Entente, and Czechoslovak diplomatic backing for Germany during the Third Silesian Uprising (CAW-WBH I.301.8.660/5 pp. 15-17, catalogue 6541)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `80 / 106 = 75.47%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 26-column SWET Order `049`; `400 / 429 = 93.2%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 5, PDF pp. 15-17` (`I_301_8_660_5.pdf`, PDF pp. `15-17`):

- **Clear heading:** `nr 198 berlin 2196 w 200 tschitscherin moskau - funkspruchnummer 371 vom 13 mai 1921 swet`
- **Clear closing:** `lutowinoff ar (Toruń 3446)`

Recovers the complete 187-group (864-payload-digit) Polish CAW-WBH witness of Berlin-to-Moscow SWET Radiogram Nr 371 of 13 May 1921 (whose NARA M316 counterpart was previously only an unread 104-digit stub in swet1921/NOTES.md): Yuri Lutovinov reports to Georgy Chicherin on Czech press alarm over Korfanty's Third Silesian Uprising, citing Karel Kramář's Národní listy on fears for Teschen (Cieszyn) Silesia and involvement of the Little Entente, as well as a Polish Foreign Ministry bulletin complaining that Czechoslovak envoys in Berlin and London favor awarding Upper Silesia to Germany.

### Deciphered Russian Text (`reading.md`)

> Прод след номе[р]а три се[м]ь один. Такую же позицию заняла и вся чешская пресса считающая что силе[з]ские события являются угрозою [д]ля безопасности Чехосло[в]акии орган Крамаржа "Народни [листы]" [вы]ражает опасени[е] что в случае удачи [силезского] востания надо ож[и]дать таких же собы[тии] и в Теш[и]нскои Силезии с поте[р]ею которои Польша до си[х] пор не примирилась. Та же газета полагает [ч]то ра[зре]шение силезс[ко]го вопроса должно быть произведено по соглашению с Малои Антантои. Бюль Польмин [у]казывает на открыт[о] [в]раждебное отношение Чехпра и его [а]ген[то]в за границе[и] особено [п]осланников в Берлин и Лондон высказывающихся за признание Силезии Германии. В настоящии момент [т]ру[д]но пред[ви]деть какои нибудь выход из создавше[го]ся [по]ложения. Прод следа

### English Translation (`translation.md`)

> Continuation of number three seven one [371]. The same position has been taken by the entire Czech press, which considers that the Silesian events constitute a threat to the security of Czechoslovakia; Kramář's organ "Národní listy" expresses concern that in the event of the success of the [Silesian] uprising one must expect similar events also in Teschen Silesia, to the loss of which Poland has still not reconciled itself. The same newspaper believes that the settlement of the Silesian question must be carried out in agreement with the Little Entente. The Polish Foreign Ministry bulletin points to the openly hostile attitude of the Czech government and its agents abroad, especially the envoys to Berlin and London, who speak out for recognizing Silesia to Germany. At the present moment it is difficult to foresee any way out of the situation that has arisen. Continuation follows.


## 2. Cryptographic Framing, Dual Indicators, and Statistical Verification

- **Raw token count:** `187` five-digit groups (`933` inked digits, `186` distinct groups), starting with opener `28064` and periodic 25-group counters at zero-based indices `[25, 52, 78, 104, 130, 156, 183]`.
- **SWET Order `049` (width `26`):** Column readout permutation `wire_block_to_grid_col_zero_based = [3, 17, 1, 6, 23, 20, 19, 15, 18, 2, 12, 9, 21, 22, 4, 11, 5, 16, 7, 24, 25, 10, 13, 8, 14, 0]` with terminal zero fill `1`, yielding `864` payload digits (`432` digit pairs).
- **Three 5,000-trial random permutation controls (`control.py`):** Evaluated on a strictly disjoint historical Russian Cyrillic 3-gram corpus (excluding all Batch 56/57 SWET targets and `swet1921`):
  1. 96-cell substitution-table permutation control: `z = 7.66`, `0 / 5000` exceedances.
  2. `26`-column transposition permutation control: `z = 11.96`, `0 / 5000` exceedances.
  3. `864`-digit stream permutation control: `z = 11.74`, `0 / 5000` exceedances.

## Transcription doubts

- `L05.G1–G2` (`36908 36910`, PDF p. 15) and `p.16 end / p.17 L01.G1` (`14332` / wavy-underlined `14712`, PDF pp. 16–17): Two 1-group operator echoes identified by exact 25-group counter intervals (`00025 -> 00050` = 26 groups and `00150 -> 00175` = 26 groups). Dropping `36908` (raw index `28`) and wavy-underlined `14712` (raw index `167`) restores exact 25-group spacing across all seven counters (`00025..00175`) and yields the exact indicator-predicted `864` payload digits (`fill=1`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Two 4-digit groups on PDF p. 16 (`5397.` at raw index `88` and `8570.` at raw index `118`) plus pair `308` (`61`) leave 3 open/masked pairs (`[силезского]`, `[в]раждебное`, `[а]ген[то]в`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 26 bracketed word(s) affected by single-digit wireless reception slips or missing figures in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_5.pdf pp. 15-17 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/` and all Batch 56–57 dispatches across `CAW-WBH I.301.8.660` parts 4–5 (`#6486` and `#9079` independently cross-verify the independently recovered (matching David Oranchak's 21 Dec 2026 order for #9079) 21-column Order `076` with zero free parameters on `#6486`).
- [x] clear-pages: Checked adjacent pages in `I_301_8_660_5.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `15-17`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); covert NKID/Comintern/Cheka wires in this series were omitted from published Soviet diplomatic volumes.
- [x] key-rebuild: Exact `26`-column permutation `[3, 17, 1, 6, 23, 20, 19, 15, 18, 2, 12, 9, 21, 22, 4, 11, 5, 16, 7, 24, 25, 10, 13, 8, 14, 0]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 holds a parallel Constantinople wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult RGASPI (Comintern Executive Committee / Small Bureau Fonds `f. 495` and West European Secretariat `f. 499`) and AVP RF Moscow for the signed outgoing Russian originals.
