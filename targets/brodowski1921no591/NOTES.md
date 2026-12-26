# brodowski1921no591: Stefan Brodowski (relaying Mikhalsky Nr 114) to Georgy Chicherin, Berlin to Moscow, 1 July 1921: SWET Radiogram Nr 591 on Edvard Benes's personal letter to Konstanty Skirmunt and Polish-Czechoslovak rapprochement disputes (CAW-WBH I.301.8.660/3 p. 58, catalogue 9044)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Before 25 Dec 2026: read in part (strict cipher-word share `63 / 106 = 59.43%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and 22-column SWET Order `091`; `429 / 488 = 87.9%` exact scored digit pairs).

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 3, PDF p. 58` (`I_301_8_660_3.pdf`, PDF pp. `58`; witness crops: `archive scans (not redistributed): page_058_dispatch.jpg`):

- **Clear heading / docket:** `poz do msp godz 1955 dnia 2/7.- | 19 berlin 224 2 1745 s.- Tschitscherin moscou funkspruch nummer 591 vom 1/7 1921.swet (top-right notes: '337 III', 'L 74'; signature at bottom: 'brodow ski')`
- **Dual SWET decimal indicators:** early `7788147718`, late `2007883031` (`998` payload digits = `499` digit pairs, terminal zero fill `2`).

Relayed by Stefan Brodowski in Berlin (SWET Radiogram Nr 591 of 1 July 1921; intelligence report Nr 114 from Mikhalsky): reports a confidential personal letter from Czechoslovak Foreign Minister Edvard Benes delivered by Envoy Prokop Maxa to Polish Foreign Minister Konstanty Skirmunt offering Silesian diplomatic backing if Warsaw yields Vilna to Kaunas Lithuania, and details the split between Skirmunt, Prime Minister Wincenty Witos, and Jan Dabski versus Jozef Pilsudski and Generals Kazimierz Sosnkowski, Jozef Michaelis, and Kazimierz Raszewski.

### Deciphered Text (`reading.md`)

> [От] Михальского но[мер] один о[д]ин четыре. Из обычного конфи[д]енциального источн[ика] во вр[у]ченно[м] С[ки]рмунту чешским [по]с[ло]м М[а]ксом [в] личном письме Бенеша зпт Бенеш обе[щ]ает акти[в]ную по[д]держку [по]льских прит[я]зании на Силезию зпт но в дружеском тоне советует [п]редоставить Виль[ну] ковенскои Лит[ве] зпт чт[о] о[б]лег[чи]ло бы и Англии по[д]д[е]рж[к]у силезских притязании Польши. Скир[му]н[т] решительныи сторонник сближения с [Че]хиеи зпт [Р]умыниеи зпт [Ю]го тире [С]лавиеи [и] зпт Италие[и]. Витос и Домбскии енергично [по]ддер[ж]и[ва]ют идею [по]льско тире чешского сближения. Но Пилсуд[ски]и и вообще [во]енные круги Сосн[к]овскии зпт Михаелис зпт [Р]а[шев]скии выступают решите[ль]но про[ти]в ето[и] политики о[п]асаясь [у]силени[я] Чехии не же[ла]я отка[за]ться от [ч]еш[ско]и [по]ддержки в интересах Ве[н]грии сло[вац]кои ирре[де]нты. Прод сл

### English Translation (`translation.md`)

> From Mikhalsky, No. 114. From the usual confidential source: in a personal letter from Benes handed to Skirmunt by the Czech envoy Maxa, Benes promises active support for Polish claims to Silesia, while advising in a friendly tone to cede Vilna to Kovno Lithuania, which would also make it easier for England to support Poland's Silesian claims. Skirmunt is a resolute supporter of rapprochement with Czechia, Romania, Yugo-Slavia, and Italy. Witos and Dabski energetically support the idea of Polish-Czech rapprochement. However, Pilsudski and military circles in general — Sosnkowski, Michaelis, Raszewski — firmly oppose this policy, fearing the strengthening of Czechia and unwilling to renounce Slovak irredentism in Hungary's interests. Continuation follows.

## 2. Cryptographic Parameters and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `22`-column SWET Order `091` permutation `[4, 10, 14, 2, 11, 1, 18, 16, 3, 0, 7, 9, 17, 8, 13, 15, 21, 5, 6, 12, 20, 19]`.
- **5,000-trial statistical controls (`control.py`):**
  1. Table permutation / redeal control (5,000 trials): `z = 5.52`, `0 / 5000` exceedances.
  2. `22`-column transposition permutation control (5,000 trials): `z = 10.24`, `0 / 5000` exceedances.
  3. `998`-digit payload stream permutation control (5,000 trials): `z = 10.67`, `0 / 5000` exceedances.

## Transcription doubts

- Counter `00075` at raw index 81 was typed on the purple carbon sheet as `00751`, while raw index 188 (`00017`) immediately after `00175` is an authentic ciphertext group inside the 25-group block `00175..00200` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.
- Wireless reception repeats and line-margin fragments in Block 0 (`45573` repeated at 20; `.....` and `02621` repeated at 24–25), Block 1 (stray margin `3` at 37), Block 5 (1 dropped group between `00125` and `00150`), and Block 6 (`51... 12425` repeat at 164–165 and partial `008..` repeat at 182) are aligned cleanly by the 25-group counter grid to recover exact indicator length `998` (`499` pairs) — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 43 bracketed word(s) affected by single-digit wireless reception slips or dropped groups in single-witness Polish intercept sheet - blocker: illegible; Single-witness Polish radio-intercept copy in I_301_8_660_3.pdf pp. 58 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all 115 dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–59 across `CAW-WBH I.301.8.660` parts 3–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_3.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `58`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `22`-column Order `091` permutation `[4, 10, 14, 2, 11, 1, 18, 16, 3, 0, 7, 9, 17, 8, 13, 15, 21, 5, 6, 12, 20, 19]` and framing indices are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
