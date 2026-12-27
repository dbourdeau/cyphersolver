# lutovinov1921no564: Yuri Lutovinov to Georgy Chicherin, Berlin to Moscow, 24 June 1921: SWET Radiogram Nr 564 (continuing Nr 563) on German Foreign Minister Rosen's Neue Freie Presse interview and Franco-Polish strains over loans, oil treaties, Silesia, and Vilna (CAW-WBH I.301.8.660/3 pp. 79-81, catalogue 9055)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `81 / 119 = 68.07%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 26-column SWET Order `011`; `432 / 480 = 90.0%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF pp. 79-81` (`I_301_8_660_3.pdf`, PDF pp. `79-81`; witness crops: `archive scans (not redistributed): page_079_dispatch.jpg`, `archive scans (not redistributed): page_080_dispatch.jpg`, `archive scans (not redistributed): page_081_dispatch.jpg`):

- **Clear heading / docket:** `Berlin nr 280 w 216 - Tschitscherin Moskau - funkspruch nummer 564 vom 24/6. 1921 swet - ... Lutowinow + odebrał Mscislewski`
- **Dual SWET decimal indicators:** early `1506103021`, late `0814219231` (`962` payload digits = `481` digit pairs, terminal zero fill `3`).

Berlin-to-Moscow SWET radiogram Nr 564 of 24 June 1921 from Yuri Lutovinov to Georgy Chicherin (continuing Nr 563): reports German Foreign Minister Friedrich Rosen's Vienna interview in Neue Freie Presse, Warsaw's alarm over French Premier Aristide Briand's conciliatory line toward Germany, France's refusal of a major Polish loan (triggering Finance Minister Jan Kanty Steczkowski's resignation) and delay on the Franco-Polish oil convention, and the Polish Cabinet's decision to follow French guidance toward a peaceful line on Upper Silesia and Vilna.

### Deciphered Text (`reading.md`)

> Прод [пять] шес[ть] [т]р[и]. Новыи минин[дел] [Розен] явно склоняется в ту же сторону [и] [п]роезд[о]м [в] Вене дал Не[и]е Фре[и]е Прессе германофильскии интервью. П[о]льпра краине запу[г]ано примирите[ль]нои [п]олитикои Бриа[на] по отношению к Гер[ма]нии у[ч]итывает что ета политика меняет все п[о]ложение разочаровано упорным отка[з]ом Франции дать [По]льше крупныи заем что и послужило однои из причин отставки Стеч[ко]вскаго. Высоко показательно что Франц[п]ра нео[ж]иданно стало [от]тягивать п[о]дписание уже за[клю]ченных договоров с Польшеи в том чи[с]ле [не]фт[я]ного которыи [по]ляки сами согласились [по]дписать только под давлением [си]лезских событии после долгих колебании. Все же на одном из заседании Со[ве]та Министров было [ре]шено в точности подч[ин]иться указаниям Франции зпт в [ча]стно[сти] и в [силез]ском и виленском вопросе. В обоих вопросах победило [по]ка мирное те[ч]е[ние]. [Про]д след.

### English Translation (`translation.md`)

> Continuation of No. 563. The new Foreign Minister [Friedrich] Rosen clearly leans in the same direction and, while passing through Vienna, gave a Germanophile interview to the Neue Freie Presse. The Polish Government is extremely alarmed by Briand's conciliatory policy toward Germany, recognizes that this policy changes the entire situation, and is disappointed by France's stubborn refusal to grant Poland a large loan — which served as one of the reasons for Steczkowski's resignation. It is highly indicative that the French Government has unexpectedly begun delaying the signing of treaties already concluded with Poland, including the oil agreement, which the Poles themselves agreed to sign only under the pressure of the Silesian events after long hesitation. Nevertheless, at one of the meetings of the Council of Ministers it was decided to submit strictly to France's instructions, specifically on both the Silesian and Vilna questions. On both questions the peaceful current has prevailed for now. Continuation follows.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `26`-column SWET Order `011` permutation `[4, 12, 19, 23, 25, 10, 0, 14, 21, 1, 15, 7, 18, 24, 3, 11, 8, 9, 22, 6, 17, 16, 2, 5, 13, 20]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 7.18`, `0 / 5000` exceedances.
  2. `26`-column transposition permutation control (5,000 trials): `z = 11.89`, `0 / 5000` exceedances.
  3. `962`-digit payload stream permutation control (5,000 trials): `z = 12.13`, `0 / 5000` exceedances.

## Transcription doubts

- Block 3 (`00075..00100`, indices `78..103`) contains `26` groups instead of `25`; removing the extra group at raw index `80` restores exact dual-indicator length `962` (`481` pairs, 26-column Order `011`, terminal zero fill `3` from `26000`) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- WBH archival watermarks overlap several groups on PDF p. 80 (`27621`, `17116`, `73209`), producing minor single-digit differences marked in square brackets — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 38 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 79-81 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `79-81`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `26`-column Order `011` permutation `[4, 12, 19, 23, 25, 10, 0, 14, 21, 1, 15, 7, 18, 24, 3, 11, 8, 9, 22, 6, 17, 16, 2, 5, 13, 20]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
