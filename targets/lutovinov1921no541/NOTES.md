# lutovinov1921no541: Radiogram Nr 541 from Yuri Lutovinov and Boris Stomonyakov to Georgy Chicherin, Berlin to Moscow, 18 June 1921 (CAW-WBH I.301.8.660/1, pp. 134–136; catalogue #11249)

Status: read in part (66 of 92 cipher words, 71.7%, with the four open words shown as [..] counted as holes; `66 / 88 = 75.0%` on `docs/_replay.py`, which leaves them out, with `0.0%` unmarked differences using the pre-existing `targets/krassin1921/key.tsv` table; `510 / 524 = 97.3%` of valued replay units and `521 / 541 = 96.3%` of non-filler digit pairs on the `33 × 33 = 1,089`-digit square).

## 1. Archival Witness and Historical Context

In Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), file `I.301.8.660` part 1, PDF pp. 134–136 (archival folios `133–135`, sheets `[II]`, `III.`, and `4.`), Sergeant-Major (*plutonowy*) Macielewski recorded on 20 June 1921 an incoming Berlin-to-Moscow Soviet diplomatic radiogram:

- **Clear heading (PDF p. 134):** `Berlin nr. 222 w 236  20/6.  Tschitscherin Moskau- / funkspruch numer 541 vom 18. juni 1921 / tribzuttri -`
- **Clear closing and receiver's docket (PDF p. 136):** `totschka nomer. 53 ot 18. junja 1921. / lutowinow a` (`odebrał Macielewski plut.`)

The Polish interception cut off mid-word after `lutowinow a` (`Lutovinov a[nd ...]`). Decipherment of the cipher body restores the complete dual signature at the foot of the square: **`Лутовинов [..] Стомо[н]яков.`** (*Yuri Khrisanfovich Lutovinov* and *Boris Spiridonovich Stomonyakov*).

Historically, Radiogram Nr 541 (internal no. 53 of 18 June 1921) is the direct sequel to the two NARA M316 roll 43 radiograms deciphered by Harumi-Matsuba in [`targets/krassin1921/`](../krassin1921/NOTES.md):
1. **Nr 451 (30 May 1921, repeated 14 June):** Foreign Trade Commissar Leonid Krasin warned Chicherin that the auditing commission in Berlin (Lutovinov and Stomonyakov) had uncovered damaging material on the earlier administration of the Berlin representation and urged Moscow to make no decisions before their report.
2. **Nr 523 (14 June 1921):** Lutovinov protested to Chicherin and Litvinov against Narkomindel's decision to appoint Viktor Kopp as Soviet plenipotentiary representative (*polpred*) in Berlin before the audit concluded.
3. **Nr 541 (18 June 1921, this document):** Answering Moscow's reply of mid-June, Lutovinov and Stomonyakov jointly declare Kopp's appointment as *polpred* in Berlin prior to the completion of the audit unacceptable in principle and harmful to the prestige of the RSFSR, argue that any expected benefit from Kopp's Berlin connections will be outweighed by the breakdown of coordination under current personal relations, and demand to be relieved of representational duties—remaining solely as members of the auditing commission until the audit finishes—if Moscow insists on appointing Kopp.

## 2. Cryptosystem, Framing of the 33 × 33 Square, and Key Confirmations

1. **Indicator `tribzuttri` (`33 × 33 = 1,089` digits):** On PDF p. 134 line 3, immediately before the five-digit cipher groups, the Polish operator wrote `tribzuttri -`—a Polish phonetic rendering of Russian `тридцать три` (*tridtsat' tri* = **33**), matching `SOROK` (`40 × 40 = 1,600`) on Nr 451 and `DWADZAT TCHETYRE` (`24 × 24 = 576`) on Nr 523.
2. **Framing of the 220 manuscript groups (`1,101` inked digits → `218` five-digit groups = `1,090` digits = `1,089` + `1` pad):**
   - **Duplicated leading digit at `L03.G1` (`175806` → `75806`, `-1` digit):** Every group on the three pages has 5 digits except `L03.G1` (`175806`, 6 digits), written at the left margin of p. 134 line 5 immediately after `L02.G6` (`17583`). Dropping the operator's duplicated leading `1` restores `75806`, aligning columns 1–2 (`назначениэ`, `Берлин[е]`, `согласования`, `необходимо`, `вмест[о]`, `ли[ц]`, `етом`, `оставить`, `ревизионои`, `ревизии`) across every row.
   - **Verbatim repeated burst at `L15.G7–L16.G1` (`57395 - / 84900 - .`, `-10` digits):** After static garbled `L15.G6` (`99999` for `90939`), the two groups `57395 - / 84900 - .` before Macielewski's period `.` on p. 135 lines 8–9 are immediately repeated verbatim at `L16.G2–L16.G3` (`57395 - 84900 -`). Dropping the first copy leaves `218 × 5 = 1,090` digits; Note that `L20` on p. 135 has 5 groups (`25` digits) simply as a short manuscript line with zero missing ciphertext.
   - **Trailing zero pad at `L33.G6` (`92900`):** Digits `1..1,089` fill the `33 × 33` square completely (ending with three `00` square fillers after `Лутовинов [..] Стомо[н]яков.`), while digit `1,090` (`0`) pads the 218th five-digit group.
3. **Orientation and independent key confirmations:** Like Lutovinov's Nr 523 of four days earlier, Nr 541 uses the **Nr 523 mirror orientation**: dinomes from Harumi-Matsuba's `5 × 6` table (`targets/krassin1921/key.tsv`) are written row by row left to right with each digit pair reversed (low digit first, high digit second) and transmitted column by column top to bottom across columns `0..32` without column permutation.
   - **Held-out confirmation of `91 = ц`, `77 = раб`, and `28 = комисс`:** Without altering a single entry of `targets/krassin1921/key.tsv`, cell `(9,1) = 91 = ц` (seen only once in Nr 451) decodes **four** words cleanly (`принципиально`, `целэсобразная`, `кординация`, `лиц`), `77 = раб` decodes `[77]оты` (*работы*) twice (plus `[27]оты` once with a `7→2` wireless slip), and `28 = комисс` decodes `ревизионои [28]ии` (*ревизионной комиссии*).
   - **New stem code `50 = член` (not added to `key.tsv` to avoid circularity):** In sentence 5, `оставить нас лишь [50]ами ревизионои комиссии` uniquely identifies **`50 = член`** (*членами*, "as members"), which also explains `[50]в` (*[член]ов*) in the 2 June 1921 Lutovinov–Stomonyakov fragment `m316-042-1267-02` in `targets/krassin1921/`.

## 3. Statistical Controls and Replay Verification

- **`docs/_replay.py lutovinov1921no541 --check`** (using a prefix-free 1-to-1 reversible Latin encoding in `replay.py` per the `krassin1921` convention because `_replay.py` skips non-ASCII scripts): `66 / 88` words exact (`75.0%`), `22` marked, **`0` unmarked (`0.0%`)**, `510 / 524` valued units exact (`97.3%`), `reproduces (every difference marked)`. (Evaluated strictly over the 28-letter `5 × 6` core block alone—treating `91`, `77`, `28`, and `50` as open—`58 / 88` words = `65.9%` and `514 / 541 = 95.0%` of non-filler digit pairs are exact.)
- **`targets/lutovinov1921no541/control.py`** (scored with a Laplace-smoothed Cyrillic 3-gram model built from `3,142` Russian words / `18,800` Cyrillic letters across disjoint repository targets excluding `lutovinov1921no541`, `krassin1921`, `stomoniakov1921`, and `kopp1921`, testing only the 28 core single-letter dinomes):
  1. **5,000 random permutations of the 28-letter core table:** real `-3.2031` vs null `-4.4357 ± 0.0917` (max `-4.0854`), **`z = 13.44`**, **`0 / 5,000` exceedances**.
  2. **5,000 random permutations of the 33 square columns:** **`0 / 5,000` exceedances** (`z > 13`).

## Transcription doubts

- `175806` (`L03.G1`, PDF p. 134 line 5 group 1) - read: `175806` (6 digits on manuscript); checked: image, decode, transcription; the Polish operator carried over a leading `1` from `L02.G6` (`17583`) before writing `75806`, kept verbatim in `transcription.txt` and trimmed via `key.json`. PR review of #3089 (AI agent, scan of p. 134): the sheet reads `75806`; the "1" is the first stroke of this writer's 7, as in `78360` and `79244` on the same page. The decode is the same.
- `05797` (`L04.G3`, PDF p. 134) - read: `05797`; the PR review reads `05737` on the scan; checked: image, decode; the decode does not settle it.
- `99999` and `57395 - / 84900 - . 57395 - 84900 -` (`L15.G6–L16.G3`, PDF p. 135 lines 8–9) - read: `99999 57395` and `84900 57395 84900`; checked: image, decode, transcription; `99999` stands at slot 95 (garbled `90939`, supplying three exact `9`s and two bracketed slips in `[врэд]`, `[произоидет]`, `несогласовано[с]ти`, `[создавшихся]`, `[отношэниях]`), while `57395 - 84900 - .` before the period is repeated verbatim after the period and dropped via `key.json`.
- `73758`, `60139`, `00839`, `57304`, `47574`, `08995`, `99608`, `37394`, `94950` (`L01.G2`, `L03.G3`, `L05.G3`, `L12.G6`, `L13.G7`, `L14.G6–G7`, `L21.G3`, `L27.G4`) - read: as listed; checked: image, decode, transcription; verified at full 3,290-px scan resolution (Macielewski consistently writes `7` with a horizontal crossbar `7̵`, `3` with an open upper-left hook, and `9` with a closed top oval).
- `12291` (`L17.G5`, PDF p. 135 line 10 group 5) and `62677` (`L22.G2`, PDF p. 135 line 15 group 2) - read: `12291` and `62677`; checked: image, decode, transcription; genuine wireless/reception garbles on the sheet (giving `[окончания]`, `[необходимым]`, `[полпредом]`, `[Берлине]`), preserved verbatim and bracketed in `reading.md`.

## Remaining gaps

- Off-table numeric/reference pairs `[58][41] р [23][49]` (telegram/radiogram number in sentence 1) and `[76][78]` (day of June in sentence 1; compare `[76][53][18]` in `krassin1921` Nr 523) - blocker: open-codes; numeric encoding conventions in the `krassin1921` table occur only once per date/serial without a clear duplicate.
- Off-table pair `[29]` between `Лутовинов` and `Стомо[н]яков` (probably a reception slip for `33 = ,` or an unrecorded conjunction code) and single-digit wireless slips across 20 words - blocker: illegible; single-witness Polish radio-intercept log.
- Context-identified stem code `50 = член` (`лишь [член]ами ревизионои комиссии`) - blocker: too-short; attested once here and once in `krassin1921` `1267_02` (`[50]в`), kept out of `key.tsv` until a third witness or archival key sheet confirms the exact stem boundary.

## Escalation

- [x] siblings: compared against all Berlin–Moscow May–July 1921 figure intercepts in CAW-WBH `I.301.8.660/1` and NARA M316 rolls 41–43 (`krassin1921`, `kopp1921`, `swet1921`); neighboring Berlin `SWET` wires (`#11194`, `#11203`, `#11236`, `#11237`, `#11244`, `#11245`, `#11248`) use the `swet1921` digit-transposition table, whereas Nr 541 carries the spelled-out square-size indicator `tribzuttri` (`33`) of the `krassin1921` system
- [x] clear-pages: checked adjacent sheets of CAW-WBH `I.301.8.660/1` (pp. 130–140); no Polish Cipher Bureau worksheet or translation accompanies Nr 541
- [x] known-keys: matched directly to Harumi-Matsuba's `targets/krassin1921/key.tsv` in the Nr 523 mirror orientation (`33 × 33 = 1,089` digits)
- [x] print: checked repository targets, issues, PRs, and *Dokumenty vneshnei politiki SSSR* vol. IV references noted in `krassin1921`; no published decipherment of Nr 541 (internal no. 53 of 18 June 1921) is recorded in the repository
- [x] key-rebuild: unchanged `krassin1921` table confirms `91 = ц` (`4×`), `77 = раб` (`2×` + `1×` garbled `27`), and `28 = комисс` (`1×`), and identifies `50 = член` (`1×`)
- [x] retry: audited all 220 handwritten groups at full `3,290`-px scan resolution across `I_301_8_660_1.pdf` pp. 134–136, preserving every genuine manuscript wireless slip and marking all differences in `reading.md`
- [x] controls: ran 5,000-trial 28-letter table-permutation (`z = 13.44`, `0/5000` exceedances) and 5,000-trial 33-column transposition controls (`0/5000` exceedances) on a strictly disjoint `18,800`-letter Russian corpus (`control.py`)
- [ ] physical: Polish military archive scan (CAW-WBH `I.301.8.660/1`, pp. 134–136) is legible online via Wayback Machine; no reading-room visit needed unless a second intercept witness of Nr 541 is located in another station log.
