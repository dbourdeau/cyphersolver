# SWET radiogram no. 184, Lev Karakhan (Moscow) to Yuri Lutovinov (Berlin), 8 May 1921 (catalogue 12683)

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Read in part: 17 of 20 cipher words stand whole (85.0%).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributor's count: (**17 of 20 Russian cipher words stand whole verbatim, 85.0%**; 90 of 90 two-digit pairs mapped, 0 unmapped; 3 words contain single-digit transmission/typing slips confirmed on the NARA microfilm). **Read with known key (`first_break: false`)**: both the Russian letter table (`targets/swet1921/key.tsv`) and column order `059` (`targets/swet1921/pool.tsv`, w=23) were already held in this repository.

Contributed by João Costa (`joaocpst-code`, Independent Researcher) with Antigravity (Gemini Neon), CC BY 4.0.

[Transcription](transcription.txt) · [key](key.json) · [output of the key](decryption.txt) · [Russian reading](reading.md) · [English translation](translation_en.txt) · [replay](replay.py) · [controls](control_results.json)

## The document

NARA, RG 59, M316, roll 42, frame 0611 (fourth message on the sheet dated 11 May 1921): an American intercept copy of Soviet radiogram Nr. 184 from Moscow to Berlin, dated 8 May 1921 (`NR 2188/S`, signed `KARACHAN`). Catalogue 12683.

- **WWI Cipher Repository:** `https://www.ww1ciphers.com/message/nara-rg59-m316-r42-0611-4-unidentified` (listed as undeciphered; zero prior GitHub issues/PRs).
- **NARA microfilm image checked:** `https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-042/M316-042-0611.jpg`. Every one of the 42 five-digit groups in `transcription.txt` matches the typed film sheet digit-for-digit (opener `20068` is typed directly above a struck-out group; the trailing `1` in `106971` on ww1ciphers.com is a webpage footnote superscript absent on the film, which reads `10697 --8 MAI 1921 NR 2188/S KARACHAN.---`). No archival scans are redistributed in this package.

## Key

**Read with known key (`first_break: false`).** This message uses the existing Russian SWET two-digit letter table (`targets/swet1921/key.tsv`, Craig Vander Galien, unchanged) and the **already-known 23-column transposition order `059`** from `targets/swet1921/pool.tsv` (`M42-0869_02`, Craig Vander Galien):

```text
[0, 19, 2, 10, 11, 14, 22, 7, 17, 12, 20, 5, 8, 13, 16, 18, 21, 3, 4, 1, 9, 15, 6]
```

- **Opener:** `20068` (all-even digits -> `SWET-RU` Russian table).
- **Indicators:** Early middle digits `15009 06160` decode via `targets/swet1921/decimal.txt` to order `059` and length `180`. Late indicator quintets `19099 23330` decode in order-then-length sequence (`19099 -> 059`, `23330 -> 180`), matching `059 / 180` identically (the same late-quintet reversal occurs in `SWET-Latin` 347).
- **Shape:** `180` payload digits (`0` fill digits), arranged as 19 columns of length 8 and 4 columns of length 7 (`19 × 8 + 4 × 7 = 180`), yielding 90 pairs (`0` unmapped).

## Historical content

The decrypted text is a Comintern payment instruction from ECCI Secretary **Mikhail Kobetsky** to **"Thomas"** (**Jakob Reich**, head of the Comintern's clandestine Western European Secretariat / publishing and funding network in Berlin), routed over Lev Karakhan's Moscow radio channel to Yuri Lutovinov at Maassenstrasse 9, Berlin. Kobetsky instructs Thomas to disburse **4,000 marks** to **Frau Reichenbach** at **Berlin-Lichterfelde West, Karlstrasse 1** (serial Nr. 151).

## Tests

- `python replay.py <path/to/targets/swet1921>` checks `pool.tsv` agreement, indicator decoding, exact 180-digit extraction, exact 90-pair decryption, and the external DVP 4-gram + contact score (`-0.039092`), exiting with status `0`.
- `python control.py <path/to/targets/swet1921>` (`control_results.json`) tests the reading strictly against frozen external `targets/swet1921/{dvp.u32.gz, key.tsv, contacts.tsv}`:
  - **5,000 random `w = 23` column orders:** `0 / 5,000` reach `-0.039092` (mean `-1.849440`, std `0.210716`, max `-0.995851`, **`z = +8.59`**).
  - **5,000 digit-shuffled ciphertexts under Order `059`:** `0 / 5,000` reach `-0.039092` (mean `-1.843550`, std `0.207209`, max `-0.987350`, **`z = +8.71`**).
  - **20 search-matched SA refits (`48 × 25,000` steps each on shuffled CTs):** `0 / 20` reach `-0.039092` (mean `-0.225666`, std `0.059592`, max `-0.100609`, **`z = +3.13`**).

## Transcription doubts

All 42 five-digit groups were visually verified directly on `M316-042-0611.jpg` (good typed print quality). The `ww1ciphers.com` transcription is retained verbatim (`corrections: 0`, stripping only the webpage footnote superscript `1` on `106971`). All three damaged words trace to genuine typing/transmission slips already present on the NARA intercept sheet:

- `реихенбахсе` (for *Рейхенбах*): pair `p[46] = 87` (`се`) comes from `body[01] = 80513` (digit 0 = `8`) and `body[32] = 35742` (digit 2 = `7`). Both groups are cleanly typed `80513` and `35742` on `M316-042-0611.jpg`. Checked: image, decode, transcription.
- `лихтерфеияде` (for *Лихтерфельде*): pair `p[58] = 42` (`ия`, intending `72 = ль`) comes from `body[32] = 35742` (digit 3 = `4`) and `body[05] = 28025` (digit 0 = `2`). Both groups are cleanly typed `35742` and `28025` on `M316-042-0611.jpg`. Notably, `body[32] = 35742` feeds both `p[46]` and `p[58]`: an adjacent-digit transposition in transmission (`35472` -> `35742`) accounts for `42` instead of `72` (`ль`) and turns `p[46]` into `84` (`"`), although `p[47] = 84` already carries the closing quote. Kept verbatim as `35742`. Checked: image, decode, transcription.
- `одрн` (for *один*): pair `p[88] = 03` (`р`, intending `01 = и`) comes from `body[36] = 30855` (digit 1 = `0`) and `body[25] = 03855` (digit 1 = `3`). Both groups are cleanly typed `30855` and `03855` on `M316-042-0611.jpg` (original `1` -> `3` slip in `03855`). Kept verbatim as `03855`. Checked: image, decode, transcription.

## Remaining gaps

- 3 of 20 Russian cipher words contain a single wrong or extraneous cipher pair (*Рейхенбах*, *Лихтерфельде*, *один*) — blocker: illegible/source-copy slip (confirmed typed as `35742` and `03855` on NARA `M316-042-0611`; would require a second intercept copy, e.g., CAW-WBH, to confirm the original digits).

## Escalation

- [x] siblings: no second reception copy checked yet (CAW-WBH 660/663 may hold a duplicate intercept).
- [x] known keys: both the Russian letter table (`targets/swet1921/key.tsv`) and column order `059` (`targets/swet1921/pool.tsv`) were already held in this repository.
- [x] prior art: listed as undeciphered in the WWI Cipher Repository (`catalogue 12683`). **This project had already read the message on 22 December 2026** with the same table and the same order 059: `research/hunt_2026-12-22/nara_other/held.json` (frame 042-0611d) gives the text from *Для Томаса* to *Карлштрассе один*. That note was found in the review, not by the contributor. The full transcription, the closing number and the controls are new. It is not the other no. 184 of 8 May 1921 (`targets/chicherin1921no184`, catalogue 9103).
- [x] film check: all 42 five-digit groups visually verified against NARA `M316-042-0611.jpg`.

## Earlier reading on ww1ciphers.com (credit, 30 December 2026)

George Lasry's reading of no. 184, fuller than the partial reading of 22 Dec was on the WWI Cipher Repository, https://www.ww1ciphers.com/m/9460, on 27 December 2026 (site commit f17e5c9eb, 27 Dec 2026 09:30 UTC, as he gives it), before our pull request 4484, opened 27 Dec 2026 19:47 UTC. It was not used here; he is credited as prior solution and this is not a first break. Source: George Lasry's credit list of 30 December 2026 (research/ww1ciphers_lasry_2026-12-30/requests.md).

## Verification of George Lasry's readings (30 December 2026)

His literal text of no. 184 is the same as our key output letter for letter (replay.py, order 059). The three words
we leave open he also restores in brackets ([lasry_verification.md](lasry_verification.md)). 0 units are added, and
fraction_read is unchanged (17/20).
