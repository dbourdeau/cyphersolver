# Lane wbh_y1: CAW-WBH I.301.8, newly found parts (23 Dec 2026)

Local PDFs only (`scratchpad/wbh2/`), no network host. Contact sheets of 24 pages (pymupdf), suspects at full size,
page headers of translation files cropped and read 8 to an image.

## Units and exact page ranges seen

| Unit | Pages seen | Content |
|---|---|---|
| 641/1 | 1-130 (all) | clear press radio; p. 92 clear Moscow 4267 to Kopp, 14 Sep 1920 |
| 641/2 | 1-130 (all) | clear; **p. 27 two Hilger wires 25 Feb 1921 -> attach 12099** |
| 641/3, 641/4 | 1-130 each (all) | clear |
| 641/5 | 1-86 (all) | clear |
| 638/1, 638/2, 638/3 | 1-150, 1-150, 1-146 (all) | Polish army Hughes telegrams and orders, June 1920, clear |
| 648/4 | 1-70 (all) | NATISK, glossed -> held |
| 628/2 | 1-100 (all) | clear Riga bulletins Jan 1920; pp. 76-78 Myszkowski no. 174 with plaintext draft -> held (628/1 was paged by wbh_rest) |
| 630/1 | 1-110 (all) | office files; KODST drafts already used by targets/kodst1920; **p. 67 Kowno 18 Feb 1920 transposition, deciphered here -> held** |
| 630/2 | 1-142 (all) | 1919 files, Aug 1920 Polish decrypts; pp. 35-36 NATISK -> held; **p. 37 six-figure pair, 16 Aug 1920 -> ready** (translation fragment p. 40) |
| 627/1, 627/2, 627/3 | 1-110, 1-110, 1-121 (all) | clear press and agents' reports 1919; weather figures p. 101 of 627/1 (clear code, skipped) |
| 632/1 | 1-130 (all) | Polish translations of Soviet 12th Army cipher traffic, May-July 1920; no ciphertext; no open catalogue entry matched |
| 632/4 | 1-130 (all) | translations and summaries, 12th Army / 44th div. / Dnieper flotilla 1920; no ciphertext; no crib |
| 632/8 | 1-130 (all, every header read) | translations of Soviet naval/communications radiograms Nov 1920-Feb 1921; **cribs 9564 (p. 53), 9549 (p. 70)** |
| 632/9 | 1-177 (all on sheets; headers of 1-72 read) | translations Dec 1920-Jan 1921 (Nikolaev, Sevastopol, Odessa, Astrakhan, Baku, Nizhny Novgorod; 'Gromoboj' labels), pp. 97-105 lists, pp. 106-176 1920 cipher translations; **cribs 9547 (p. 13), 9580 (p. 20), 8533 (p. 33, probable)** |

## Results

- ready.json: 1 (630/2 p. 37). messages.json: its two wires.
- attach.json: 1 (641/2 p. 27 to 12099).
- held.json: 4 (Kowno 1920 read here, Myszkowski 1920, NATISK x2).
- cribs.json: 5 (9564, 9549, 9547, 9580; 8533 probable).
- Kowno 630/1 p. 67: 10-column columnar transposition, Polish, deciphered with lang/ `pl-modern` (scratch `h3_wbh_y1/ct.py`, `kowno.txt`). Not in the catalogue: a new solve, worth a target folder.

## Left

- 632/9 headers of pp. 73-177 were not read one by one (sheets only); the 1920 translations on pp. 106-176 may hold more cribs for mid-1920 Soviet entries.
- 632/8 p. 54 (Nizhny -> Baku 22 Jan 1921, Nr. 16/op) and p. 46 (1 Dec 1920 cipher list: TRALSZCZYK, AWANGARD, KATIER, GRANATA, KASPIJ, ŻEMCZUG, 'Klucz Morski Nr. 123') matched no catalogue entry; 632/9 p. 38 lists Black Sea staff ciphers (naval '109' to table 'Andrej', TRALSZCZYK, ŻEMCZUG).
- Prior art outside the project (DECODE, Tomokiyo, Lasry) not checked: no network.
- No blocks; no breaches.

## Second reader (23 Dec 2026)

- 630/2 p. 37: kept, corrected (preambles, counts, the variant 436402 removed). The p. 40 slip is not tied to these wires; p. 38 holds a faint
  typed partial translation (show-through, unread) that may be theirs; p. 39 translates another 4th Army message. Held six-figure systems
  (Sevastopol additive + keyword tables, Kaspij, Sixteenth Army) tested and excluded: `verify/t1.py`, `verify/t2.py`.
- Kowno 630/1 p. 67: retranscribed and re-deciphered (`verify/kd.py`, `kct.txt`), shuffle control, about 97% Polish sense.
- Cribs: 8533 confirmed by the held decode; 9547 transcribed from 665/2 p. 90 and read with the Kaspij table (`verify/d47.py`), matching the
  Polish; both carry contemporary decipherments. 9547 summary corrected. 9549 crib was already pointed to in the catalogue (issue #2243).
- 632/9 pp. 73-177 headers read one by one (list in `verified.json`): all Polish translations of 1919-1920 Soviet traffic; no further match
  with an open catalogue entry. The "Left" item for 632/9 is closed.
