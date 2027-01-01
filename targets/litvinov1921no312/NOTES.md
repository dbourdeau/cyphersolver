# litvinov1921no312: Maxim Litvinov to Viktor Kopp, Moscow to Berlin, 6 July 1921: SWET Radiogram Nr 312 on a diplomatic note to the Netherlands opposing extradition of Russian citizen Jung to Germany (CAW-WBH I.301.8.660/2 p. 24, catalogue 9180)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Read in part (updated 29 Dec 2026 on issue #4946 from 19/29 = 65.5%: strict cipher-word share `22 / 29 = 75.9%` on `docs/_replay.py --check` with `0.0%` unmarked differences using Craig Vander Galien's unchanged frozen `targets/swet1921/key.tsv` table and `19`-column SWET Order `086` permutation `[1, 12, 15, 6, 9, 8, 14, 18, 2, 10, 17, 3, 4, 5, 7, 11, 16, 0, 13]`; `118 / 124 = 95.2%` exact scored digit pairs).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.660 part 2, PDF p. 24` (`I_301_8_660_2.pdf`, PDF pp. `24`; witness crops: `archive scans (not redistributed): page_024_dispatch.jpg`):

- **Clear heading / docket:** `Top-left stamp: 'Stała Stacja Radiotelegraficzna Grudziądz' (pencil '2051/d'). Top-center: 'Przyjęte dnia 6/7/7 dnia 1921r.'. Top-right red stamp: 'Tajne', folio '163'. Header: 'moskow nr 75 w 69 le 6/7 8,10 / polpred kopp berlin - nr 312 swet'. Footer/signature: '6 juli 1921 nr 4058/s litwinow ar' and receiving operator 'Przyjął sierż Wierzcholski'.`
- **Dual SWET decimal indicators:** early `3750634582` (`086 / 262` as inked on sheet) -> repaired `3750634528` (`086 / 248` after swapping raw groups `9` and `10` in `key.json`), late `5786800906` (`248 / 586`; `248` payload digits = `124` digit pairs, terminal zero fill `2`).

Moscow-to-Berlin SWET Radiogram Nr 312 of 6 July 1921 (outgoing No. 4058/s) from Deputy Foreign Commissar Maxim Litvinov to Viktor Kopp (CAW-WBH I.301.8.660/2 p. 24): reports sending a formal diplomatic note to the Dutch government warning against extraditing Jung (claimed as a Russian citizen) to Germany, while noting candidly that Soviet Russia holds no Dutch nationals and therefore lacks retaliatory leverage.

### Deciphered Text (`reading.md`)

> [Н]а шесть пять мною по[с]лана голландскому правительству нота предостерегающая [п]ротив выдачи Германии Юнга [к]оторого [мы] [с]читаем русским гражданином тчк голландски[х] заложников у нас нет и грозить ничем не можем

### English Translation (`translation.md`)

> In reply to No. 65, I have sent a note to the Dutch government warning against the extradition to Germany of Jung, whom we regard as a Russian citizen. Period. We hold no Dutch hostages and have nothing with which to threaten.

## 2. Cryptographic Parameters, Group-Swap Repair, and Quantitative Controls

- **Cipher system:** Soviet NKID `SWET` 2-digit substitution (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8...`, zero cells modified) superenciphered by `19`-column SWET Order `086` permutation `[1, 12, 15, 6, 9, 8, 14, 18, 2, 10, 17, 3, 4, 5, 7, 11, 16, 0, 13]`.
- **Adjacent-group swap repair in `key.json` (`transcription.txt` unchanged):** The Polish intercept sheet (p. 24) cleanly inks `34874 34260` at raw indices `9` and `10`; `transcription.txt` is therefore kept verbatim as received, and the pre-reception transposition (`34874 34260` -> `34260 34874`) is recorded as a **repair** in `replace_raw_groups` (`{"9": "34260", "10": "34874"}`) in `key.json`. Swapping the two adjacent `34`-prefixed groups simultaneously restores the opening length indicator (`3750634582` = `086 / 262` -> `3750634528` = `086 / 248`, matching late `248` and payload length `248`) and repairs four payload words (*шесть*, *гражданином*, *голландски[х]*, *можем*) with none worsened. There are no lost groups in this wire. Across all adjacent raw-group swaps (plus unswapped baseline), **`9 <-> 10`** is best (`22 / 29` `docs/_replay.py` exact words, `118 / 124` units, `92.80` Russian lexicon+4-gram segmentation score, indicators `086 / 248`), ahead of runner-up unswapped baseline (`19 / 29` exact words, `114 / 123` units, `77.20` lexicon+4-gram, broken `086 / 262`).
- **5,000-trial statistical controls (`control.py`, disjoint Russian Cyrillic 3-gram corpus from non-SWET `targets/*/NOTES.md`, 955 words / 5,380 chars):**
  1. Table permutation control (5,000 trials): `z = 4.89`, `0 / 5000` exceedances.
  2. `19`-column transposition permutation control (5,000 trials): `z = 5.48`, `0 / 5000` exceedances.
  3. `248`-digit payload stream permutation control (5,000 trials): `z = 5.55`, `0 / 5000` exceedances.

## Transcription doubts

- Both 25-group counters (`00025`, `00050`) align cleanly (`57` cipher groups, `248` payload digits = `124` pairs, terminal zero fill `2` from `00500`) under 19-column Order `086`; raw groups `9` and `10` are cleanly inked `34874 34260` on the sheet and kept unchanged in `transcription.txt`, with their swap repaired via `replace_raw_groups` in `key.json` — read: as inked on Polish intercept sheet (repair in `key.json`; remaining slips bracketed in `reading.md`); checked: image, decode.
- Remaining single-digit wireless slips (`изша` for `На`, `поулана` for `послана`, `чротив` for `против`, `оторого` for `которого`, `изчитаем` for `мы считаем`, `голландскити` for `голландских`) are bracketed in `reading.md` — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 7 bracketed word(s) affected by single-digit wireless reception slips in Polish intercept sheet - blocker: illegible; Polish radio-intercept copy in I_301_8_660_2.pdf pp. 24 with no parallel NARA M316 or Moscow outgoing copy staged

## Escalation

- [x] siblings: Cross-checked all dispatches in `targets/swet1921/`, `targets/swet1921_latin/`, and Batches 56–61 across `CAW-WBH I.301.8.660` parts 2–5.
- [x] clear-pages: Inspected adjacent pages in `I_301_8_660_2.pdf`; no contemporary Polish Cipher Bureau worksheet or translation accompanies PDF pp. `24`.
- [x] known-keys: Applied Craig Vander Galien's frozen `targets/swet1921/key.tsv` (`SHA-256: 7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`) without modifying or adding a single cell.
- [x] print: Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921); confidential NKID, Narkomvneshtorg, and Comintern wireless traffic in this intercept series was omitted from published diplomatic volumes.
- [x] key-rebuild: Exact `19`-column Order `086` permutation `[1, 12, 15, 6, 9, 8, 14, 18, 2, 10, 17, 3, 4, 5, 7, 11, 16, 0, 13]` and framing indices (including `replace_raw_groups` repair) are stored in `key.json` and mechanically verified by `replay.py`.
- [x] retry: If NARA RG 59 / M316 or British HW 12 holds a parallel wireless reception of this dispatch, collating the second witness will resolve the remaining bracketed single-digit wireless slips.
- [ ] physical: Consult AVP RF Moscow (NKID cipher files for 1921) and RGASPI (`f. 495` Comintern) for the outgoing signed originals.
