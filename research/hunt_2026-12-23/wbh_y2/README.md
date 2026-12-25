# Lane wbh_y2: CAW-WBH I.301.8, ten files found by number (23 Dec 2026)

Files 647, 626, 639, 644, 633, 642 in full; 635, 634, 636, 637 with a quicker look. All read from PDFs on disk. No network request was made.

## Second reader, 23 Dec 2026

This section overrides the text below; details are in `verified.json`. `ready.json` now has 1 record (Chicherin to Kun) and `held.json` 6.
Tasker to Klopstock is rejected: Bentley's code, already held in `hunt_2026-12-22/wbh_d`. Catalogue 6955 and 6964 are read in large part
(84% and 74% of signs in sense, both far above shuffled controls). All ten file 639 translations match their messages.

## Result

| File | Records |
|---|---|
| `ready.json` | 2: Tasker to Klopstock, Warsaw 1920 (647/1 pp. 109-110); Chicherin to Béla Kun, May 1919 (635/5 pp. 53-54) |
| `attach.json` | 0 |
| `held.json` | 3: Kod St telegram 45945/II (a better copy of a known message, partly readable); key "Klucz Proletarij"; Polish army "Ch" cipher with its worked example |
| `cribs.json` | 13: 10 translations of project messages, 1 related question (7077), 2 partial decipherments made here (6955, 6964) |

`chicherin_kun_1919.txt` holds the transcription of the Kun telegrams. `build.py` writes the JSON files from `data.py` and `data2.py`.

## Cribs

File 639 is the Cipher Bureau's own set of translations, June to August 1920, filed backwards. Ten of them translate messages that `targets/natisk1920` and `targets/trud1920` hold in part.

**Not all of this is new.** The project already knew, from Google Books snippets, of Polish printings (Nowik 2004; *Bitwa o Ukrainę* 2020) for 6980, 6991, 6993, 7000, 7001, 6999, 6965 and 6986. For these the new thing is the full archive page. For 6979 and p020 the project had recorded no printing.

Control: Russian stems of names and number words were drawn from each Polish page and counted in the frozen-table decode of 14 messages.

| Message | Own hits | Best other message |
|---|---|---|
| 7001 | 5 of 10 | 1 |
| 7000 | 3 of 12 | 1 |
| 6980 | 4 of 13 | 1 |
| 6991 | 6 of 12 | 2 |
| 6965 | 3 of 11 | 1 |
| p020 | 6 of 10 | 1 |
| 6979 | 3 of 9 | 2 |
| 6993 | 1 of 14 | 2 |
| 7077 | 1 of 7 | 1 |

The count does not support 6993, and is weak for 6979; those two rest on content. 7077 is context only. 6986 and 6999 were not in the control. The stems were chosen by hand after seeing the pages. Length and repeats were not tested separately.

No translation was found for 6955, 6957, 6964, 6978, 6983-6985, 6987-6990, 6992, 6995, 7078, or p045, p094 and no. 39 of `targets/trud1920`. For the OREOL messages, 644/2 p. 110 (22 May, five hand trolleys to Połock) is only a possible relative of `oreol1920/A103b`: it is longer and has another date.

## Keys and tests

- File 647 holds no table of a solved Soviet cipher. Pages 3-6 of part 1 are the Polish army's own cipher.
- Klucz Proletarij (626/1 p. 20) on 6994: 43% and 31% of pairs covered at the two phases, no reading.
- Kod St on the new copy: score 101.7, best of six shuffles -85.9; 71 of 82 groups in the framework.
- 6955: homophonic solver, -2.308 against -2.933 for one shuffled control. A second control was run, its result was not kept.
- 6964: the TRUD table at shift 99 covers 88-100% of pairs and gives broken Russian. No control was run.
- Chicherin to Kun: no key tested. In the readable groups up to 410, the first three digits are odd in 64 of 66 (no. 696) and 187 of 200 (no. 687).

## Pages viewed

- Sheets of 24 pages: 647/1 1-130, 647/2 1-130, 647/3 1-46; 626/1 1-100, 626/2 1-100, 626/3 1-112; 639/1 1-150.
- Sheets of 48 pages, a departure from the 24 asked for: 639/2 1-150, 639/3 1-100, 639/4 1-100, 639/5 1-53; 644/1 1-130, 644/2 1-130; 633/1 1-134, 633/2 1-133; 642/1-4 1-130 each, 642/5 1-61. Background OCR of all these files was used to find text; suspects were read at full size.
- Quick look, sheets of 48, no full reading: 635/1-4 1-150 each, 635/5 1-89; 634/1-3 1-150 each, 634/4 1-160; 636/1-3 1-150 each; 637/1-3 1-150 each, 637/4 1-130. All press radio, communiqués and clear texts except 635/5 pp. 53-54. A short cipher inside a clear page could have been missed.

**Damaged scans.** These pages cannot be read, or only in part, from the PDFs on disk. Blank, a 1 x 1 pixel image: 637/2 pp. 4, 5, 31-33, 35, 36, 40, 43, 53, 61, 66, 74, 76, 86, 88, 90, 92, 126, 128, 130, 132. Cut off: 637/1 pp. 133, 148, 149; 637/2 pp. 73, 75, 85, 87, 89, 91, 125, 127, 129, 131. All black: 637/1 p. 142. Not known whether the archive's own file has the fault.

## Not checked

DECODE live, Tomokiyo, Lasry, editions and literature, for both ready records. Commercial code books for the Klopstock telegrams. German dictionaries for the Kun telegrams. Whether nos. 687 and 696 share one key.

## Process

One background OCR process of this lane, PID 19184, was stopped when no longer needed, during 635/3; an earlier OCR process of the lane was stopped too. No other process, repository file, catalogue entry or target was changed. No breach of the brief other than the sheet size above.
