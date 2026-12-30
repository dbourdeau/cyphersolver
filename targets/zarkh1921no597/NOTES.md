# zarkh1921no597: Zarkh (via Viktor Kopp) to Andrey Lezhava, Berlin to Moscow, 4 July 1921: SWET Radiogram Nr 597 urgently requesting 80 million German marks for impending industrial and agricultural machinery order payments (CAW-WBH I.301.8.660/2 pp. 36-37, catalogue 9000)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (250 DPI follow-up scan check completed 29 Dec 2026; strict cipher-word share `51 / 105 = 48.57%` on `docs/_replay.py --check` with `0.0%` unmarked differences; `345 / 431 = 80.0%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF pp. 36-37` (`I_301_8_660_2.pdf`, PDF pp. `36-37`; witness crops: `archive scans (not redistributed): page_036_dispatch.jpg`, `archive scans (not redistributed): page_037_dispatch.jpg`):

- **Clear heading / docket:** `rpt nr 33 Berlin w 208 - Tschitscherin Moskau - Funkspruch nummer 597 vom 4 juli 1921 swet`
- **Dual SWET decimal indicators:** early `2771720074`, late `4991465677` (`924` payload digits = `462` digit pairs, terminal zero fill `1`).

Berlin-to-Moscow SWET Radiogram Nr 597 of 4 July 1921 (internal Berlin Vneshtorg Nr 182/a of 2 July, signed Zarkh and relayed via Kopp; 25-column Order `097`, `924` payload digits): urgently requests an immediate transfer of 80 million German marks to cover scheduled payments across fourteen numbered Vneshtorg procurement orders and agricultural-machinery contracts, warning that delay will halt cargo shipments and incur heavy port and chartered-steamer demurrage losses.

### Deciphered Text (`reading.md`)

> [Для] Лежавы. Ввид[у] [п]редстоящих сро[чны]х крупных плате[же]и [по] нарядам пятьдеся[т] [четыре] зпт шестьде[сят] [дев]ять зпт семьде[сят] [чет]ыре зпт девяно[ст]о семь зпт восемь[десят] зпт двадцать восе[м]ь черта девяносто [шесть] черта ш[е]сть зпт ст[о] девять зпт сто [ч]е[ты]ре [з]пт сто тринад[ц]а[ть] зпт сто четырна[дца]ть зпт сто два[дц]а[ть] т[р]и зпт сто д[вадца]ть дев[я]ть зпт ст[о] [пя]тьдесят один зп[т] [сто] [т]ридцать один [тире] двадцать [ш]есть [запя]тая также по стар[ы]м [нар]я[да]м на се[ль]ско[хоз]яиствен[н]ые маши[ны] просим дать распо[ряже]ние о срочном пе[рев]о[де] нам восьмидесяти ми[ллио]нов маро[к]. [С] перево[д]ом [не]обходимо поспешить [ин]аче приостано[ви]т[ся] отпра[в]ка товаров [и] [вы]растут крупны[е] по[ртов]ые зпт заф[рахто]ванные п[аро]ход[ы] [принес]ут убытки. Те[лег]рафируите. Два [и]юл[я]. Номер один восе[м]ь два а. Зарх.

### English Translation (`translation.md`)

> For Lezhava. In view of impending urgent large payments on orders 54, 69, 74, 97, 80, 28/96/6, 109, 104, 113, 114, 123, 129, 151, 131-26, as well as on old orders for agricultural machinery, we request instructions for an urgent transfer to us of eighty million marks. It is necessary to hurry with the transfer, otherwise the shipment of goods will be halted, large port charges will mount, and chartered steamers will incur losses. Telegraph. 2 July. No. 182/a. Zarkh.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `25`-column SWET Order `097` permutation `[1, 10, 16, 21, 2, 12, 4, 23, 11, 15, 24, 18, 3, 0, 5, 6, 13, 22, 7, 14, 17, 20, 8, 9, 19]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 4.84`, `0 / 5000` exceedances.
  2. `25`-column transposition permutation control (5,000 trials): `z = 8.70`, `0 / 5000` exceedances.
  3. `924`-digit payload stream permutation control (5,000 trials): `z = 8.72`, `0 / 5000` exceedances.

## Transcription doubts

- Block 0 contains an inline correction pair `55806 54806` (`24–25`, dropping `24`), Block 2 contains an exact duplicate `38146 38146` (`73–74`, dropping `73`), and between `00025` (`26`) and `00075` (`71`) the Polish scribe recorded `44` groups with counter `00050` and `6` cipher groups omitted during wireless reception (`50` body groups expected) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Inserting `6` masked groups at raw index `50` aligns both early (`097`, `924`) and late (`924`, `097`) decimal indicators (`924` payload digits = `462` pairs, terminal zero fill `1` from `80390`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Group `68356` is kept verbatim in `transcription.txt` because the archival Polish intercept sheet shows those digits — read: as inked on Polish intercept sheet; checked: image.

## Remaining gaps

- 54 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 36-37 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–60 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `36-37`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `25`-column Order `097` permutation `[1, 10, 16, 21, 2, 12, 4, 23, 11, 15, 24, 18, 3, 0, 5, 6, 13, 22, 7, 14, 17, 20, 8, 9, 19]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.

## Scan check (maintainers, 25 Dec 2026)

An AI agent opened the page in the public PDF and compared part of the groups with `transcription.txt`. No person has checked this. The transcription, reading and counts in this folder are still the contributor's; nothing below is applied yet.

- p. 36: `57273` is `51273` on the page (the т of *зпт*).
- p. 36: `17088` is `51088` on the page (the ф of *зафрахтованные*).
- p. 36: `57799` is `51799` on the page (*телеграфируите*).
- p. 36: `24957` is `24951` on the page (*четырнадцать*).
- p. 36: `92141` is `97141` on the page.

The other groups have to be compared too, above all those with a 2, a 9, or a 7 after a 5.

### 220/250 DPI scan verification (25 & 29 Dec 2026)
- Follow-up 250 DPI scan check (29 Dec 2026, #3850): inspected all 9 flagged groups on pp. 36–37 at 250 DPI and confirmed all 9 against clerk Kocinski's hand:
  - p. 36: `51294 -> 57294` (unmistakable crossed `7`, reverting earlier `57294 -> 51294`), `35302 -> 25302` (closed-loop `2`), `41851 -> 41821` (closed-loop `2`; restores `ны` in `заф[рахто]ванные`), `46612 -> 16612` (pointed-apex `1`, whereas every `4` on p. 36 is open-top), `48549 -> 48249` (closed-loop `2`, no `5` top bar).
  - p. 37: `42248 -> 42848` (closed figure-`8`; restores `ять` -> `[дев]ять`, correcting order `68` to `69`), `10750 -> 10730` (smooth `3`; restores exact `зпт` between `восемь[десят]` and `двадцать`), `59086 -> 59016` (overwritten dark `1` with no figure-8 loops; restores exact `двадцать`), `57298 -> 54298` (open-top `4` matching `57451` directly below).
  - Strict exact cipher-word share rises from `49/104` (`47.12%`) to **`51/105` (`48.57%`)** (`345/431 = 80.0%` exact scored pairs, `0.0%` unmarked differences); 5,000-trial controls pass with `z = 6.12` (table), `z = 9.96` (transposition), `z = 10.15` (stream), all `0/5,000`.

Earlier 25 Dec 2026 220 DPI corrections retained: grp[50] `57799 -> 51799`, grp[54] `57273 -> 51273`, grp[57] `17088 -> 51088`, grp[68] `46579 -> 46519`, grp[70] `59888 -> 59828`, grp[90] `92141 -> 97141`, grp[100] `24957 -> 24951`, grp[143] `98080 -> 98020`, grp[145] `57457 -> 57451`, and grp[147] `57382 -> 51382`. Remaining 54 marked words stem from 6 wire-dropped groups and ink-confirmed reception slips (blocker: illegible).
