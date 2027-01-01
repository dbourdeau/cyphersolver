# litvinov1921no273: SWET Radiogram Nr 273 (Moscow Nr 3598/s) from Maxim Litvinov to Polpred Yuri Lutovinov, Moscow to Berlin, 17 June 1921 (CAW-WBH I.301.8.660/5, pp. 58–59; catalogue #9031)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `48 / 61 = 78.69%` on `docs/_replay.py --check` with `0.0%` unmarked differences using the unchanged frozen `targets/swet1921/key.tsv` table and 22-column SWET Order `091`; `228 / 241 = 94.61%` exact digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

In Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), file `I.301.8.660` part 5, PDF pp. 58–59 (archival folios `617–618`), Senior Private (*st. szereg.*) Kowalski recorded on 17 June 1921 at `20:20` an outbound Moscow-to-Berlin Soviet diplomatic radiogram sent via the Moscow–Poznań radio link (`„msp - poz” nr 266 w 119`):

- **Clear heading (PDF p. 58, fol. 617):** `„msp - poz” nr 266 w 119 le 17/6 h 20 m 20 / berlin polpred lutovinovu - nr 273 swet`
- **Clear closing and Polish receiver's docket (PDF p. 59, fol. 618):** `17 juni 1921 nr 3598 - s litwinov / przyjął st. szereg. kowalski`

Dispatched by Deputy People's Commissar for Foreign Affairs **Maxim Maximovich Litvinov** (`litwinov`, secret reference `nr 3598-s`) to acting Soviet Plenipotentiary Representative in Berlin **Yuri Khrisanfovich Lutovinov** (`polpred lutovinovu` — the very day before Lutovinov and Stomonyakov dispatched their protest Nr 541 of 18 June 1921 against Viktor Kopp's return), the deciphered text comprises three distinct paragraphs separated by the literal spelled divider `абзац`:

1. **NKID monthly remittance to Leipzig (`Нр один четыре девять семь` = Nr 1497):** Instructs Berlin to remit monthly from extraordinary expenses `[д]ве тысячи пять[со]т` (`2,500`) German marks to **Simon Yakubovich** (`Симон Якубович`) at Leipzig, `Ранштеттер Хеинвег три три` (*Ranstädter Steinweg 33*, a street in Leipzig; the wire has `Хеинвег`).
2. **Comintern Balkans/Berlin funding and intelligence directive (`Нр два пять два` = Nr 252):** Addressed `Для Томаса от Коларова и Кобецкого` — for **Comrade Thomas** (*Jacob Reich*, head of the Comintern's West European Secretariat in Berlin) from Bulgarian Communist Party General Secretary **Vasil Kolarov** (`Коларова`, then in Moscow on the eve of the Third Congress of the Comintern, 22 June – 12 July 1921) and Comintern/NKID official **Mikhail Veniaminovich Kobetsky** (`Кобецкого`). It directs Thomas to inform **Alkalai** (`Алкалаю`) to hand over `5,000` marks to **Lyuba Dimitrova** (`Любе Димитровои`, *Lyubov / Ljubica Ivošević-Dimitrova*, wife of Bulgarian Communist leader Georgi Dimitrov) and `"immediately report to Moscow"` (`"ч[то]бы немедленно сообщ[и]л бы в [Мо]скву"`) what is known to him regarding events in Bulgaria (`о событи[я]х Болгарии`).
3. **Internal relay instruction:** `Наш од[ин] девять два пере[д]аите Орлову` — instructs Berlin to pass Soviet message `192` to **Orlov** (`Орлову`).


## 2. Framing, Indicators, and Columnar Transposition Recovery

The manuscript contains `107` five-digit groups (`535` digits):
- **Opener (`L01.G1`):** `24680` (`1` group).
- **Periodic 25-group counters:** `00025` (`L05.G2`, physical position 26), `00050` (`L09.G4`, position 52), `00075` (`L14.G1`, position 79 before de-duplication), and `00100` (`L18.G3`, position 105 before de-duplication).
- **Line-break duplicate (`L11.G6` and `L12.G1`):** Between `00050` and `00075` stand `26` written groups instead of `25` because Kowalski repeated `09598` at the end of `L11` and start of `L12`. Dropping the second `09598` (`index 66`) restores exact 25-group spacing across all four counters and yields `101` true body groups (`505` digits).
- **Dual SWET decimal indicators:**
  - Digit 3 of the first 10 body groups (`L01.G2`–`L02.G5`) gives `19081 02162` (`19-08-1` = Order `091`, width `22`; `02-16-2` = `482` payload digits).
  - The two body groups immediately preceding the final group `11000` (`L18.G2 = 57471` and `L18.G4 = 62452`) independently confirm Order `091` and payload length `482`.
  - Removing those `10 + 10 = 20` indicator digits leaves `485` digits; stripping the `3` terminal fill zeros of `11000` leaves the exact `482`-digit payload (`241` pairs).
- **22-column Order `091`:** Writing the `482` transmitted payload digits down a 22-column grid (20 columns of height 22 and 2 rightmost columns of height 21) according to `wire_block_to_grid_col_zero_based = [4, 10, 14, 2, 11, 1, 18, 16, 3, 0, 7, 9, 17, 8, 13, 15, 21, 5, 6, 12, 20, 19]` and reading across rows left to right in 2-digit pairs decodes directly under Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`).

## Transcription doubts

- `L06.G5` (`22911`, PDF p. 58, row 6, group 5) - read: `22911`; checked: image, decode; faint pencil under the right edge of the WBH circular stamp (at 200 DPI the leading digit could resemble `4`, giving `43 = бе`, but 300-DPI inspection confirms the looped `2` matching `23772` directly above it, giving literal `23-03 = нр` before `два пять два`).
- `L11.G6` / `L12.G1` (`09598` / `09598`, PDF p. 58, rows 11–12) - read: `09598` (repeated across line break); checked: image, decode; both copies are retained verbatim in `transcription.txt`, and `key.json` drops index `66` as confirmed by the `00050 -> 00075` 25-group counter interval.
- Twelve single-digit wireless Morse reception slips (`[д]ве`, `пять[со]т`, `[Сообщите]`, `п[я]ть`, `тыся[ч]`, `ч[то]бы`, `сообщ[и]л`, `[Мо]скву`, `ч[то]`, `из[ве]стно`, `событи[я]х`, `од[ин]`, `пере[д]аите`) - read: as inked on Kowalski's sheet (marked `[...]` in `reading.md`); checked: image, decode:
  1. `94` (`ли`) for `91` (`д`) in `[д]ве` (`L11.G3 = 70194` / `L10.G5 = 02314`)
  2. `37` (`же`) for `31` (`со`) in `пять[со]т` (`L01.G2 = 20123[4]` + `L14.G5 = 57811[1]`)
  3. `14` (`т`) for `13` (`об`) in `[Сообщите]` (`L16.G3 = 13118[3]` + `L12.G4 = 14474[4]`)
  4. `92` (`ч`) for `82` (`я`) in `п[я]ть` (`L08.G5 = 00990[2]` + `L05.G5 = 23772[4]`)
  5. `96` (`ве`) for `92` (`ч`) in `тыся[ч]` (`L02.G5 = 96218[0]` + `L04.G6 = 70642[2]`)
  6. `91` (`д`) for `97` (`то`) in `ч[то]бы` (`L08.G5 = 00990[3]` + `L05.G6 = 17721[0]`)
  7. `07` (`л`) for `01` (`и`) in `сообщ[и]л` (`L08.G5 = 00990[4]` + `L05.G6 = 17721[1]`)
  8. `56` (`си`) for `57` (`мо`) in `[Мо]скву` (`L11.G6 = 09598[2]` + `L10.G3 = 14167[3]`)
  9. `87` (`се`) for `97` (`то`) in `ч[то]` (`L08.G6 = 89947[0]` + `L05.G6 = 17721[2]`)
  10. `97` (`то`) for `96` (`ве`) in `из[ве]стно` (`L11.G6 = 09598[3]` + `L10.G3 = 14167[4]`)
  11. `92` (`ч`) for `82` (`я`) in `событи[я]х` (`L08.G6 = 89947[1]` + `L05.G6 = 17721[3]`)
  12. `52` (`мы`) for `32` (`ин`) in `од[ин]` (`L12.G2 = 55029[1]` + `L10.G4 = 39265[2]`) and `83` (`га`) for `99` (`да`) in `пере[д]аите` (`L02.G1 = 48008[1]` + `L15.G2 = 28363[4]`).

## Remaining gaps

- Thirteen single-digit wireless Morse reception slips across 13 words (`[д]ве`, `пять[со]т`, `[Сообщите]`, `п[я]ть`, `тыся[ч]`, `ч[то]бы`, `сообщ[и]л`, `[Мо]скву`, `ч[то]`, `из[ве]стно`, `событи[я]х`, `од[ин]`, `пере[д]аите`) - blocker: illegible; single-witness handwritten Polish radio-intercept log.

## Escalation

- [x] siblings: Checked all SWET dispatches in `I.301.8.660` part 5 (`#9029`, `#11228`, `#6535`, `#9109`); Order `091` permutation `[4,10,14,2,11,1,18,16,3,0,7,9,17,8,13,15,21,5,6,12,20,19]` is archived in `key.json` for direct transfer testing on other Order `091` witnesses.
- [x] clear-pages: Checked adjacent folios `616–619` (`PDF pp. 57–60` of `I_301_8_660_5.pdf`); no Polish Cipher Bureau decipherment sheet is attached.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868...`) unchanged across all 241 pairs (`0` open codes `00`/`61` encountered in Nr 273).
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921) references; covert Comintern/NKID remittance wires (`Nr 3598-s`) were excluded from published diplomatic volumes.
- [x] key-rebuild: Complete 22-column permutation and indicator parameters are archived in `key.json` and reproduced mechanically by `replay.py`.
- [x] retry: Audited `L06.G5 = 22911` at 300 DPI and verified three 5,000-trial random permutation controls (`z = 5.00 / 7.01 / 6.87`, `0/5000` exceedances).
- [ ] physical: Inspect Leipzig 1921 *Adreßbuch* (Ranstädter Steinweg 33) and RGASPI Comintern Fonds (`f. 495` / `f. 499`) or NARA M316 for a second reception witness to resolve the wireless slips.
