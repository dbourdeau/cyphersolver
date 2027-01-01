# Prior Art Search — Kharkov Military District Operational Summary (Catalogue 9594) and Companions (Polish CAW-WBH and US NARA M316 Receptions)

Both telegrams (`9594` and `9593`) were read before us from the American `NARA M316` roll 47 intercepts and the full 29-row sliding-strip key was published by **George Lasry** in December 2026 (`ww1ciphers.com/m/9896`, `/m/9897`, `/m/9900`), with a partial reading of frame `0185` published by **Mark Vladimir Prizmic** on 28 December 2026 (`doi:10.5281/zenodo.25707517`); what this folder adds is the Polish (`CAW-WBH I.301.8.657/1`) reception of `9594` and `9593`, a fuller collated text of `9594`, and the two Polish-only companions (`657_1_p117` and `10644`).

**Documents covered:**
- Catalogue `9594` (two receptions of the same telegram): Polish Witness A in `CAW-WBH I.301.8.657, part 1`, [PDF pp. 47–50](https://web.archive.org/web/20200703150458id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_657_1.pdf#page=47) (`316` groups); American Witness B in `NARA RG 59, M316 roll 47`, [NAID 604709981](https://catalog.archives.gov/id/604709981), frames `0185–0190` (catalogue `12703` and `12704`, `598` groups).
- Catalogue `9593` (two receptions of the same telegram): Polish Witness A in `CAW-WBH I.301.8.657, part 1`, [PDF pp. 46–47](https://web.archive.org/web/20200703150458id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_657_1.pdf#page=46) (`71` groups); American Witness B in `NARA RG 59, M316 roll 47`, [NAID 604709981](https://catalog.archives.gov/id/604709981), frame `0191` (carbons `0192–0193`, `101` groups).
- Companion `657_1_p117` (`RAK no. 774/795`, attached to `9594`): `CAW-WBH I.301.8.657, part 1`, [PDF pp. 117–118](https://web.archive.org/web/20200703150458id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_657_1.pdf#page=117) (`219` groups, witness on [pp. 119–120](https://web.archive.org/web/20200703150458id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_657_1.pdf#page=119)).
- Catalogue `10644`: `CAW-WBH I.301.8.657, part 1`, [PDF pp. 43–44](https://web.archive.org/web/20200703150458id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_657_1.pdf#page=43) (`91` groups).

**Date checked:** 29–30 December 2026.

## 1. Prior Online Solutions (Found After Our Initial Polish Reading)

| Source | Scope | Finding |
|---|---|---|
| **George Lasry** (`ww1ciphers.com/m/9896`, `/m/9897`, `/m/9900`, December 2026) | Full 29-row key and readings of NARA M316 roll 47 frames `0185` (with `0186–0189`) and `0191` | **Prior solution.** Published the full 29-row key and readings of both `9594` (American reception `0185–0189`) and `9593` (American reception `0191`) before our reading. Our independently recovered 29-row table agrees in all 29 rows and 29 letters. We found these pages after our Polish reading was finished; the American figures here were transcribed from the NARA scans, not from these pages. The signature division of `9593` and the names `Наштаорво` and `Пет[р]енко` in `9594` were taken over from them afterwards. |
| **Mark Vladimir Prizmic** (`doi:10.5281/zenodo.25707517`, 28 December 2026) | Partial reading of NARA M316 roll 47 frame `0185` | **Prior partial solution** of frame `0185` (the American reception of `9594`), published 28 December 2026. |
| **Tarruck Wheeler** ([CypherSolver issue #4516](https://github.com/dbourdeau/cyphersolver/issues/4516), 27 December 2026, `targets/rak1921no98`) | December 1921 catalogue `12236` (`CAW I.301.8.664/3` pp. 114–115) | **Base key used.** Discovered the sliding-strip system, 29-number strip, 26 alphabet values, and the first 10 row markers (`52, 93, 55, 21, 08, 47, 38, 28, 83, 58`), with Claude (Anthropic). |

## 2. Exhaustive Search of NARA M316 Rolls 46–47 for American Copies of `657/1 pp. 117–118` and `10644`

An earlier local inventory had misclassified M316 roll 47 frames `0185` and `0188` as non-six-figure items, missing the American reception of `9594`. To avoid repeating that error, we audited **every frame** of NARA M316 roll 46 (`NAID 604708415`, `1,565` frames) and roll 47 (`NAID 604709981`, `1,315` frames) — plus rolls 45 (`604707113`) and 48 (`604711297`) — normalizing OCR digit confusions (`I/l->1`, `O->0`, `S->5`, `B->8`), ignoring prior kind labels, confirming zero failed-OCR pages, and matching against both 6-figure bodies and `p. 117`'s 4-figure address header:

- **Positive controls detected cleanly:** `9594` matched frames `047-0185` through `047-0190`; `9593` matched frames `047-0191` through `047-0193` (`0192` and `0193` are carbon impressions of `0191`).
- **Roll 46 (`1,565` frames):** `0` six-figure radiograms; `0` matches to `657_1_p117` or `10644`.
- **Roll 47 (`1,315` frames):** Outside `0185–0193`, only **two** frames contain six-figure radiograms: `047-0405` (26 November 1921, 132 groups) and `047-0408` (29 November 1921, 108 groups). Both JPEG scans were fetched from NARA and inspected directly by eye: `047-0408` states explicitly that it is the opening of `047-0405` (Nikolaev to Tiflis/Frunze/Naval Forces, `Nr 1036/SHF`, the American counterpart of `CAW 8525` / `NARA 12069`, in a different naval six-figure cipher with 26% `rak1921` strip membership and `0` group matches to `657_1_p117` or `10644`).
- **Result:** **Zero American copies** of `657/1 pp. 117–118` or `10644` survive in M316 rolls 46–47 (or 45/48). Both remain Polish-only witnesses: `657_1_p117` is read in part with its two sheets (56 of 96), `10644` is decoded, not read (10 of 38).

## 3. Polish Archive (`CAW-WBH`), Catalogues, and Printed Literature

| Source checked | Query / scope | Result |
|---|---|---|
| Cyphersolver catalogue (`catalogue-data.js`), ledger, issues, PRs | IDs `9594`, `9593`, `10644`, `12703`, `12704`, shelfmark `I.301.8.657`, `M316` roll 47 | `9594`, `9593`, `10644`, `12703` (`M316 r47 f0185`), and `12704` (`M316 r47 f0188`) are listed open in the catalogue (`12703`/`12704` are the American reception of `9594`). |
| `CAW-WBH I.301.8.657, part 1` (`pp. 41–52`, `115–122`, `138–140`), `12,352` indexed CAW pages, `4,094` Bureau dossier rows, `I.301.8.631/1–5` (251+ solved keys) | 12-digit consecutive group fingerprints; trilingual PL/RU/DE proper-name queries (`Alferowo`, `Nowolubówka`, `Pogorełow`, `Fiodorow`, `Bubnówka`, `Ładyżyn`, `1649/op`, `1676/op`) | Zero Polish Cipher Bureau decipherments of the six-figure bodies (only the 4-figure address header on `p. 119` was glossed in pencil) and zero other Polish receptions of `9594`, `9593`, or `10644`. |
| *Dokumenty vneshnei politiki SSSR*, `docs.historyrussia.org`, Nowik (*Zanim złamano Enigmę*), Pepłoński, *Bitwa o Ukrainę* | Phrase and proper-name searches in Russian and Polish | Zero printed editions of these four dispatches; historical literature independently attests Ivanov ("Tishanin"), Pogorelov, the Separate Zavolzhskaya Red Hussar Brigade, Fedorov, and the 24th Rifle Division in November 1921. |

## 4. Unchecked Repositories

Undigitized physical records in the Russian State Military Archive (`RGVA`, Moscow: Fond `25880` [Staff of Kharkov Military District] and Fond `1309` [24th Rifle Division]) and British SIGINT files at The National Archives (`TNA HW 12`, Kew) could not be checked remotely.
