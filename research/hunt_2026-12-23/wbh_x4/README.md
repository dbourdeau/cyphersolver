# Lane wbh_x4: second reader of wbh_x2 and wbh_x3, remaining CAW-WBH I.301.8 pages, radio-service code test (23 Dec 2026)

Claude Opus 5.6 (swarm lane wbh_x4). No network request. PDFs on disk in the coordinator's `wbh2/` scratch folder.

## Part B: files paged (PDF pages)

| File | Pages | Result |
|---|---|---|
| 632/7 | 1-130 | Typed Polish translations of read Soviet messages ('Ściśle tajne!' forms of NDWP Division II, 'Treść'), February 1921. No ciphertext. Seen on contact sheets (300 px for 1-48, 130 px for 49-130). |
| 653/6 | 1-131 | Moscow/Sevastopol to Aralov at Angora (REBUS) and the Copenhagen (ROSSIA) traffic of 1920. 82 pages are cited by the catalogue. Every uncited cipher page whose heading and opening groups were read (pp. 1, 8, 9, 13, 14, 16, 18, 21-23, 27, 36-38, 42, 47-50, 56, 59-63, 68, 120-122) is another copy of a catalogued message: 6232 (806), 6526, 6599, 9517/9510 (radio 112/122), 6524, 9567, 9566, 10636 (radios 120/131), 6237, 6592 (1071), 6593 (1066), 9511 (radio 48), 9571, 9568, 9509 (radio 119), 6349 (radio 121, as the 13 Dec febrebus sweep said), 6604 (pp. 120-122, rossia1920). p. 45 is a Warsaw University circular of 1923, p. 78 an Italian clear radiogram, p. 82 sheet III of the cited radiogram 4083. pp. 10 (heading read: radio 121 of 2/2 = 6349), 11-12, 57-58 and 130-131 seen on contact sheets only, tops of pp. 30 and 32 seen,, not checked group by group. Nothing new. |
| 665/4 | 1-70 | Kaspij system (targets/kaspij1920; the catalogue enters its messages singly). pp. 2-6 further copies of no. 1287 → attach 9550. pp. 9-11 new message asa→bak nr 34 of 31 Jan 1921 → attach 9549; p. 16 ruz→uor nr 91 of 11 Nov 1920 → attach 9552; p. 49 aza/asa nr 132 of 7 Dec 1920 → attach 9551 (the Kaspij key was not tried on these three). pp. 15, 62-65 radios 101 and 86 glossed → held; pp. 12-14 Baku no. 1930 of 8 July 1921, translation and working → held. p. 68 is 8534, p. 43 belongs to 8539, pp. 18-20 are lead 9548 (baku1921no3). pp. 7, 17, 40, 44, 48, 54, 59, 60, 67, 70 covers, blanks, forms. Contact sheet plus crops. |

## Part B: listed single pages

| Pages | Result |
|---|---|
| 654/1 pp. 27-28 | ATH radiogram of 25-27 January 1920, ~200 five-figure groups, no padding, flat digits, no gloss → **ready** (kept apart from wbh_x1's padded ATH record). |
| 654/1 p. 30 | Sixth Army relay 1619 of 14 February (year 1920 or 1921, not settled), 57 four-figure groups, clear signature of the Nikolaev osobotdel → **ready**. Kod St I matches 17 of 57, chance. Not compared with the glossed four-figure 'Kod' sheets of the same volume. |
| 664/1 pp. 104-107 | SER nr 286 to Moscow, 28 November (1920), six-figure code mixed with clear Russian → **ready**. |
| 665/2 pp. 65-66 | Sevastopol no. 118/12/ch of 3 January 1921, 27 six-figure groups in clear Russian → **ready**; not Karabin (no 000 endings, no shared group). |
| 665/1 p. 72 | Kawalerja-system reception of 26 December, 127 groups → **held** (the held additive 015243 gives Russian fragments). |
| 664/5 pp. 103-107 | Obdorsk-Omsk radiograms of March 1921; pp. 94-95 are the bureau's Polish translation of no. 26 → **held**. |
| 664/3 p. 110 | Second Army relay 1496 of 20 November 1921, 6 NG to RAK, 93 groups → **attach 6982** (same pair, previous day); not the system of no. 8302. |
| 664/3 p. 142 | Does not exist: the PDF has 141 pages. p. 141 (Lwów reception 1348 of 24 November 16:40, 5 sn ... vr de rak, 'brak kilku grup', nr 607; not cited by any entry, p. 140 is cited in targets/kwadrat1921) is heavily worked by the bureau (circled repeats, slash marks) and was not assessed further. |

## Part C: radio-service code values on catalogue 6983, 6987, 6988, 6992

None can be read to the bar with the values in the wbh_rest README. 6983 (671/1 p. 7, all 20 groups seen): about 6-7 groups get a value (ска, рад, арм, е and numbers). 6988 (671/2 p. 9, all ~37 groups seen): about 16 get a value, giving fragments ('... 8 час 1 / 8 ... рад ... nr 7 ... арм ... арм ... и комиссар и ...'); the most promising, still well under the bar. 6987: about 9 of the ~21 groups quoted in the catalogue (рад, ска, numbers); the full 71 groups were not transcribed. 6992: about 4 of ~22 quoted groups (т(а), о, рад); not transcribed in full. More code values are needed. catalogue.json was not changed.

## What is left

- The Kaspij key (targets/kaspij1920) was not tried on the three new Kaspij messages attached to 9549, 9551, 9552.
- 654/1 p. 30 against the glossed four-figure 'Kod' of 654/1 pp. 33-60; its year.
- 664/1 pp. 104-107 and 665/2 pp. 65-66: full transcription of the clear text, codebook attack from it.
- 665/1 p. 72: collate with the read Kawalerja telegram; it may be a second message.
- 664/3 p. 141 not assessed; 653/6 pp. 11-12, 57-58, 130-131 contact sheet only.

## Second reader, 23 Dec 2026

All 4 ready records and the 5 attachments checked against the local PDFs (`verified.json`). Scripts and transcriptions in the scratch folder `v4/`.

- **ATH 654/1 pp. 27-28 vs wbh_x1's ATH (654/4 pp. 36, 63): not the same system.** 201 clean five-figure groups: digits flat (chi-square 8.1, 9 df), digit-pair IC 1.03 / 1.01 (x100) at the two phases, the same as a random control (1.00 / 1.01). The 654/4 runs (`wbh_x1/tests/ath.py`) give chi-square 37.8 and IC 1.55 at phase 0, above shuffles (1.20-1.26) and a random control of their length (1.14). No shared group; four-digit substring overlap 46 against about 48 by chance. Kept ready, corrected (handwritten, ~225 groups, two group misreadings, dates).
- **Relay 1619 (654/1 p. 30):** none of the 47 radio-service code values (wbh_rest README) occurs; no shared group with the glossed September 1920 'Kod' sheets of pp. 33-60 as legible on a contact sheet (not a full comparison). Kept ready, corrected.
- **SER nr 286 (664/1 pp. 104-107) and Sevastopol 118/12/ch (665/2 pp. 65-66): read, moved to held.** Neither Kwadrat, Kawalerja, Karabin, Kuzniec nor Kubaniec reads them. Both subtract 128732 / 237821 alternately (six-place, from the first group of each code run) and use a keyword route table of 29 cells: МОРЕ for SER nr 286 (read almost entirely: the munitions and explosives in the Sevastopol depots), СНАРЯД for 118/12/ch (read in large part: transport of pyroxylin). The key words were found by a free keyword search against a Russian 4-gram model. Neither is a copy of a catalogued message. Catalogue 9565 (665/1 p. 114) looks like the same family (outside this lane, unchanged).
- **Kaspij 665/4 pp. 9-11, 16, 49:** the held Kaspij table (`targets/kaspij1920/key.tsv`) reads all three (93%, 89% and 80% of pairs valued): moved from attach to held with the readings. `targets/kaspij1921` does not fit them.
