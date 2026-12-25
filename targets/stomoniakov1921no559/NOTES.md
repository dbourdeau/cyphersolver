# stomoniakov1921no559: Boris Stomoniakov (via Berlin Mission) to Andrey Lezhava and Stanislav Mogilevsky, Berlin to Moscow, 23 June 1921: SWET Radiogram Nr 559 on founding the Russo-German Transport Company with HAPAG (Hamburg-America Line) for a bilateral freight monopoly (CAW-WBH I.301.8.660/2 pp. 102-103, catalogue 9155)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: decoded, not read (220 DPI scan check completed 25 Dec 2026; strict cipher-word share `32 / 88 = 36.36%` on `docs/_replay.py --check` with `0.0%` unmarked differences; `263 / 319 = 82.4%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF pp. 102-103` (`I_301_8_660_2.pdf`, PDF pp. `102-103`; witness crops: `archive scans (not redistributed): page_102_dispatch.jpg`, `archive scans (not redistributed): page_103_dispatch.jpg`):

- **Clear heading / docket:** `berlin ausw 3270. w 174. 24/6. - tschitscherin moskau. - funkspruch nr 559. 23/6. 1921. -`
- **Dual SWET decimal indicators:** early `1329??????`, late `2814878626` (`768` payload digits = `384` digit pairs, terminal zero fill `2`).

Three-part Berlin-to-Moscow SWET Radiogram Nr 559 of 23 June 1921 (26-column Order `045` signaled by indicator `046`, `768` payload digits): (1) Trade Representative Boris Stomoniakov (No. 163/a) reports to Andrey Lezhava the founding of the joint Russo-German Transport Company (Derutra) with HAPAG (Hamburg-America Line) holding a bilateral freight monopoly between Soviet Russia and Germany with a decisive Soviet management vote; (2) notifies the NKID Cipher Department of six numbered dispatches sent by courier; and (3) confirms passing dispatch Nr 558 to Cheka foreign-intelligence representative Stanislav Mogilevsky.

### Deciphered Text (`reading.md`)

> Д[л]я Лежавы. [Р]усс[ко] Г[е]рманское Тран[спо]р[т]но[е] Общество основа[но] [сов]местно с Гамбург [Аме]р[ика]н[скои] [Ли]ни[е]и [с] [со]г[ла]сия полпреда для [мон]о[по]л[ии] все[х] наших [т]ра[н]спортов между Ро[с]си[е]и и Германиеи в [об]о[и]х направлени[я]х. [У]с[ло]вия для нас [вы]год[ны]е [в] управлении общест[во]м [и] при решени[и] все[х] во[п]росов мы имеем реша[ю]щ[ии] голос. Высылаю [до]г[ов]о[р] первым ку[рь]еро[м] и[ли] [п]ривезу [с]ам но[ме]р один шест[ь] тр[и] а Стомон[я]ко[в]. А[б]за[ц] [в] шифротдел ко[пи]и [но]меров четыре [де]вя[ть] но[ль] четыре девя[ть] пя[ть] п[я]ть ноль во[с]емь [п]ять [ст]о о[д]ин пять о[д]ин во[семь] пять од[ин] де[в]ять с [ку]рь[еро]м. А[б]зац [но]ме[р] пя[ть] п[я]ть восе[м]ь [пе]ре[да]ется [Мог]илевскому

### English Translation (`translation.md`)

> For Lezhava. The Russo-German Transport Company [Deutsch-Russische Transport-Gesellschaft, Derutra] has been founded jointly with the Hamburg-America Line [HAPAG] with the consent of the Plenipotentiary Representative for a monopoly of all our transports between Russia and Germany in both directions. The terms are favorable for us: in the management of the company and in deciding all questions we hold a decisive vote. I am sending the contract by the first courier or will bring it myself. No. 163/a, Stomoniakov. Paragraph, to the Cipher Department: copies of Nos. 490, 495, 508, 511, 518, 519 are going by courier. Paragraph: No. 558 is being passed to Mogilevsky.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `26`-column SWET Order `045` permutation `[18, 25, 3, 2, 15, 12, 19, 24, 8, 6, 9, 14, 16, 21, 23, 5, 13, 20, 1, 17, 22, 0, 10, 11, 7, 4]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation control (5,000 trials): `z = 4.92`, `0 / 5000` exceedances.
  2. `26`-column transposition permutation control (5,000 trials): `z = 7.15`, `0 / 5000` exceedances.
  3. `768`-digit payload stream permutation control (5,000 trials): `z = 7.45`, `0 / 5000` exceedances.

## Transcription doubts

- Polish reception began mid-Block 0 (`10` of `24` groups present before `00025` at raw index `11`, `14` groups masked) and dropped `3` groups in Block 1 (`22` of `25` groups present before `00050` at raw index `34`), while stray 3-digit fragment `3.70` at raw index `58` is an extra wireless noise token inside Block 2 (`26` -> `25` groups) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Blocks 3–6 align cleanly (`25, 25, 25, 9`), and late decimal indicator (`768`, `046`) confirms `768` payload digits (`384` pairs, terminal zero fill `2` from `25600`) under 26-column Order `045` (indicator `046` -> Order `045`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 57 bracketed word(s) affected by single-digit wireless reception slips, dropped groups, or mid-grid table transition in Polish intercept sheet - blocker: workable; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 102-103 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–60 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `102-103`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `26`-column Order `045` permutation `[18, 25, 3, 2, 15, 12, 19, 24, 8, 6, 9, 14, 16, 21, 23, 5, 13, 20, 1, 17, 22, 0, 10, 11, 7, 4]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.

## Scan check (maintainers, 25 Dec 2026)

An AI agent opened the page in the public PDF and compared part of the groups with `transcription.txt`. No person has checked this. The transcription, reading and counts in this folder are still the contributor's; nothing below is applied yet.

- p. 102: `57281` is `51281` on the page (*с курьером*).
- p. 102: `50034` is `50044` on the page. (Withdrawn on 25 Dec 2026: line 3 does show `50034`; `50044` is another group, in line 7.)

The other groups have to be compared too, above all those with a 2, a 9, or a 7 after a 5.

### 220 DPI scan verification (25 Dec 2026)
Two visually confirmed handwriting corrections applied after 220 DPI inspection of clerk Magdziarz's hand: grp[40] 57281 -> 51281 (unbarred 1; restores курь[еро]м) and grp[138] 45729 -> 45129 (unbarred 1; restores один). grp[19] (p. 102 line 3 group 6) was visually verified at 220 DPI as 50034 (4th digit is clearly 3, matching 70348 on the same line, and required to decode германское; 50044 is a separate group at grp[44], line 7 group 2). Because 17 groups were dropped on the wire (14 before grp[5] and 3 before grp[34]), strict exact cipher-word share rises to 32/88 (36.4%), remaining under 45% (decoded, not read; blocker set to illegible).
