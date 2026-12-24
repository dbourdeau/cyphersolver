# Lane wbh_x3: CAW-WBH I.301.8 parts 628/3-4, 631/3-5, 632/3, 632/5-6, 654/5-6, 655/5, 671/2, 672/2-3 (23 December 2026)

Claude Opus 5.6, one agent, no network host. PDFs read from the local copies in the session scratchpad
(`wbh2/I_301_8_<file>_<part>.pdf`), paged whole on contact sheets (18 pages a sheet, 300 px a page) and opened at
900-2,000 px where cipher showed. The eight assigned parts, and the six parts in the range 620-655 or 671 and up
that finished downloading during the run and were in no other README (631/5, 632/5, 632/6, 654/5, 654/6, 655/5),
were paged whole. Before paging, every catalogue entry, lead and target file that cites a page of these parts was
indexed (catalogue ids by part and page).

## Pages

| Part | Pages | Content and result |
|---|---|---|
| 628/3 | 1-100 | Clear Latvian, Lithuanian and Soviet press radio, 1919-1920. The one cipher sheet, p. 77, is catalogue 7066. Nothing new. |
| 628/4 | 1-95 | Clear Latvian, Lithuanian and Soviet radio, 1919-1920. Cipher only on pp. 84-87 (7067) and 91-92 (7068). Nothing new. |
| 671/2 | 1-103 | Tape strips of NATISK traffic, 7-19 July and 7-19 August 1920, glossed by the bureau on nearly every sheet (key held, targets/natisk1920). Unglossed sheets are later parts of glossed messages; pp. 1 and 27 tested with the NATISK table (70% and 88% of pairs, shift 0; shuffled 45% and 48%). The four-digit messages are entered (6988, 6989, 6990, 6992). Nothing new. |
| 672/2 | 1-140 | NATISK traffic of 30 July to 18 August 1920, glossed in whole or part on nearly every sheet (key held). P. 11 upper is 6995. Pp. 12 lower and 13 are a four-digit message (attached). P. 57 upper is a six-figure fragment of 14 groups (held). |
| 672/3 | 1-49 | NATISK, July-August 1920, glossed (key held); pp. 42, 46, 47 are the bureau's translations. P. 39 is a six-figure copy, glossed. 6999, 7000 and 7001 are entered. Nothing new. |
| 631/3 | 1-100 | The bureau's key books nos. 35(?)-38: tables by indicator. No open message. |
| 631/4 | 1-100 | The bureau's key books nos. 39-42 and 44: tables by indicator. No open message. |
| 632/3 | 1-130 | Typed Polish translations of read Soviet telegrams of 1919-1920, except pp. 54-73: twenty sheets of Polish General Staff cipher telegrams to the military attachés (two records). |
| 631/5 | 1-84 | The bureau's key book no. 44 of 1919-1920, tables nos. 4-86, many with date, solver and stations. No open message. |
| 632/5 | 1-130 | Typed Polish extracts from read Soviet messages, 1919-1921. No ciphertext. |
| 654/5 | 1-141 | "Kod 8" and "kod 4" radio-service codes of 1920, glossed by the bureau in whole or part (pp. 1-4, 9-141; pp. 16-31 duplicate relays of the same October messages); April 1920 five-figure message pp. 5-8, read between the lines on p. 5; p. 14 is catalogue 6958. Nothing new. |
| 655/5 | 1-94 | p. 78: another reception of catalogue 9540 (attached). The rest is glossed (Zywezik, Zatwor, Zarnitsa, Zapros) or entered (Zaria 1920 pp. 41-67, 7071-7074, 7080, 9590). Zarnitsa no. 9 (p. 23) is typed with the reading between the lines. |
| 632/6 | 1-130 | Typed Polish translations of read Soviet messages, February-April 1921. No ciphertext. |
| 654/6 | 1-120 | pp. 1-29 the glossed "kod 4"; pp. 30-97, 99-116, 118-120 six-figure traffic of January-February 1922, nearly all glossed (Series G sheets 71-74, 81-82, 106-110, 120 are targets/seriesg1922); p. 98 is catalogue 6961, which reads with the key of p. 117 (see below); p. 117 is Sevastopol no. 503, glossed (held). |

## Records

- **ready.json, 1:** Polish General Staff (Department II, cipher office "Ref. S") telegrams to the military attachés
  at Moscow, Bucharest, Tokyo, Belgrade, Paris, Helsinki and Berlin, 632/3 pp. 54-72: 18 telegrams, 566 groups,
  every group five different digits from 1-9. One record; the telegrams and the worksheet p. 57 are in
  `messages.json`, the full transcription in `sztgen_transcription.txt`. The year is not on the sheets ("192 r."
  form); 1921 is entered as a lower bound from the posts and the register numbers. Kod St I (targets/kodst1920)
  does not fit (`kodst_test.py`).
- **ready.json, 2:** telegram no. 376 of the same office to Bucharest (632/3 p. 73), 22 groups with zeros and
  repeated digits: a different group shape, so a separate record; Kod St I fit fails here too (short text).
- **attach.json:** 672/2 pp. 12-13 to 12177 (shared four-digit groups); 655/5 p. 78 to 9540 (the pencil reception
  of the same "chifr zana" Narkomindel dispatch no. 6974, whose Hughes copy is 653/4 pp. 35-36).
- **held.json:** 654/6 p. 117 (glossed by the bureau), 672/2 p. 57 (14 groups), 654/5 p. 5 (read between the lines).

## Catalogue 6961 reads (for the coordinator)

Catalogue 6961 (654/6 p. 98, Sevastopol no. 173, 7 February 1922) is in the catalogue as open. The bureau's
interlinear on 654/6 p. 117 (Sevastopol no. 503 of 17 February 1922) gives a table of two-digit values; with it
p. 117 reads to the end (a fleet report: the Greek steamer Mariyetta, the Italian launch Yupiter, Ochakov,
Vilkovo). Applied to p. 98 with a five-column shift inside each parity class of the pairs (found by hill-climbing
on Russian 4-grams; shifts 0, -1, 1, 2, 4), the body reads in large part: "... задание выполнил тчк ... февраля ...
благополучно доставил ... машина требует срочной переборки и ремонта тчк". Seven pair values were supplied from
the text, and about ten pairs stay unread. The table, the rule and both decrypts are in `sevastopol1922_pairs.txt`.
This was not replayed independently or checked by a second reader. 6961 should leave the open count (or go to a
target) once checked. I did not edit the catalogue.

## Cross-references from the key books (not tested)

631/3 and 631/4 are the bureau's tables by indicator. Names on them that match catalogue entries: Kaspij (631/3
p. 51); Burja (631/4 pp. 5, 32, 59); tables 13130 and 21845 (631/3 pp. 52-53; 631/4 pp. 85-86) against 12057
(Odessa-Moscow five-figure code); Mars (631/3 p. 17; 631/4 pp. 20, 46, 76; "MARS 47110" pp. 90, 99) against 12064
MARS NOVYI; Niemiedlenno (631/3 p. 2; 631/4 pp. 6, 33, 60-61) against 11170; PTG-Murmansk (631/4 p. 84); Delegat
(631/4 pp. 92, 100). None of these tables was applied to those entries.

## Breach

My own slip, outside the lane: a `sed -i` command emptied the predecessor's scratch file
`scratchpad/h3_wbh_rest/cs.py`. I restored it from text printed earlier in the session (it compiles; line endings
may differ) and deleted its stale `.pyc`. No other file outside this folder and my scratch folder was written. No
network host was contacted.

## Left open

- 665/4 (70 pp.): contact sheets made and viewed, outside the stated range, not vetted. Kaspij forms, most glossed;
  some sheets (e.g. pp. 1, 3, 5, 15, 37-39, 50-51, 55-57, 62-64) not assessed.
- In no README yet and outside this lane's range: 660/1-8, 664/5.
- 632/3: the year of the Ref. S telegrams, and their drafts or code book. Not found in the part.
- 6961: an independent check of the reading above.
- The key-book cross-references listed above.

## Second reader, 23 Dec 2026 (lane wbh_x4)

Both ready records and both attachments checked (`verified.json`). p. 73 is a separate system (16 of 22 groups with 0 or a repeated digit,
none of 566 in the others). The year 1921 is an inference from the Moscow post, not on the sheets; the register-number argument is weak and
is marked so. targets/kodst1920 holds no draft, plaintext or group run of these telegrams. The 6961 decipherment was replayed with a shuffled
control (best score -3.03 against -3.49 to -3.53) and reads about 85% as Russian sense; one stretch of about 25 letters is unclear.
